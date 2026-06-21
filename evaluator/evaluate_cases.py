import argparse
import json
import re
from pathlib import Path

import yaml


def load_yaml(path: Path):
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def normalize_sql(sql: str) -> str:
    return re.sub(r"\s+", " ", sql.lower()).strip()


def contains_any(sql: str, patterns):
    sql_norm = normalize_sql(sql)
    return [p for p in patterns if p.lower() in sql_norm]


def regex_any(sql: str, patterns):
    sql_norm = normalize_sql(sql)
    hits = []
    for pattern in patterns:
        if re.search(pattern, sql_norm, flags=re.IGNORECASE):
            hits.append(pattern)
    return hits


def check_case(case, generated_sql):
    failures = []

    for required in case.get("must_use") or []:
        if required.lower() not in normalize_sql(generated_sql):
            failures.append(
                {
                    "type": "must_use_missing",
                    "fragment": required,
                    "message": f"Required fragment missing: {required}",
                }
            )

    for forbidden in case.get("must_not_use") or []:
        if forbidden.lower() in normalize_sql(generated_sql):
            failures.append(
                {
                    "type": "must_not_use_hit",
                    "fragment": forbidden,
                    "message": f"Forbidden fragment found: {forbidden}",
                }
            )

    return failures


def check_rules(rules, generated_sql):
    failures = []
    for rule in rules:
        condition = rule.get("condition")
        patterns = rule.get("patterns") or []
        hits = []

        if condition == "contains":
            hits = contains_any(generated_sql, patterns)
        elif condition == "regex":
            hits = regex_any(generated_sql, patterns)
        elif condition == "warehouse_table_without_partition":
            sql_norm = normalize_sql(generated_sql)
            table_hits = [p for p in rule.get("table_patterns") or [] if p in sql_norm]
            required_patterns = rule.get("required_patterns") or []
            has_partition = any(p.lower() in sql_norm for p in required_patterns)
            if table_hits and not has_partition:
                hits = table_hits

        if hits:
            failures.append(
                {
                    "rule_id": rule.get("id"),
                    "level": rule.get("level"),
                    "category": rule.get("category"),
                    "hits": hits,
                    "message": rule.get("message"),
                }
            )

    return failures


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", required=True)
    parser.add_argument("--sql-dir", required=True)
    parser.add_argument("--rules", required=True)
    parser.add_argument("--output", default="eval_report.json")
    args = parser.parse_args()

    cases_doc = load_yaml(Path(args.cases))
    rules_doc = load_yaml(Path(args.rules))
    sql_dir = Path(args.sql_dir)

    results = []
    for case in cases_doc.get("cases", []):
        case_id = case["case_id"]
        sql_path = sql_dir / f"{case_id}.sql"
        if not sql_path.exists():
            results.append(
                {
                    "case_id": case_id,
                    "priority": case.get("priority"),
                    "status": "missing_generated_sql",
                    "failures": [{"type": "missing_file", "message": str(sql_path)}],
                }
            )
            continue

        generated_sql = sql_path.read_text(encoding="utf-8")
        case_failures = check_case(case, generated_sql)
        rule_failures = check_rules(rules_doc.get("rules") or [], generated_sql)
        failures = case_failures + rule_failures
        status = "pass" if not failures else "fail"

        results.append(
            {
                "case_id": case_id,
                "priority": case.get("priority"),
                "question": case.get("question"),
                "status": status,
                "failures": failures,
            }
        )

    summary = {
        "total": len(results),
        "passed": sum(1 for r in results if r["status"] == "pass"),
        "failed": sum(1 for r in results if r["status"] == "fail"),
        "missing_generated_sql": sum(1 for r in results if r["status"] == "missing_generated_sql"),
    }

    report = {"summary": summary, "results": results}
    Path(args.output).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

