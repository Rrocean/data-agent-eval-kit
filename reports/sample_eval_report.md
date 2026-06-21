# Sample evaluation report

## Summary

| Metric | Value |
|---|---:|
| Total cases | 6 |
| P0 cases | 4 |
| Passed | 0 |
| Failed | 1 |
| Missing generated SQL | 5 |

## Example failure

Case: `TRADE_GMV_001`

Question:

> 昨天平台支付 GMV 是多少？

Generated SQL used:

```sql
select
  sum(order_amount) as gmv
from ods_order_info_di
where create_time >= '${yesterday_start}'
  and create_time < '${today_start}';
```

Problems:

- Used `order_amount` instead of `sku_pay_amount`
- Used `create_time` instead of payment date policy
- Missing `dt = '${yesterday}'`
- Queried ODS table directly without approved metric layer

Attribution:

- `metric_error`
- `time_policy_error`
- `partition_missing`

Decision:

> Block production release.

