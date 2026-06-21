# How to build Data Agent evaluations

## 1. Start from business risk, not model capability

Do not start with:

> Can the model write SQL?

Start with:

> Which wrong answer would hurt the business?

For a trade domain, high-risk cases usually include:

- GMV definition
- order count grain
- refund attribution
- cross-day payment
- sensitive fields
- large table scans
- dimension joins

## 2. Build Gold Cases

Each Gold Case should include:

- user question
- business context
- required metrics
- time policy
- must-use fragments
- must-not-use fragments
- baseline SQL
- expected checks
- bad case tags

Do not only write natural language questions. Natural language alone cannot test production readiness.

## 3. Separate deterministic checks and judge checks

Deterministic checks:

- SQL contains required metric field
- SQL avoids forbidden fields
- partition filter exists
- dangerous operations are blocked
- sensitive fields are blocked

Judge checks:

- report logic quality
- conclusion support
- actionability
- business explanation quality

Use AI judge only after you provide facts, rubric and examples.

## 4. Keep Bad Cases

A Bad Case is not just a failure record.

It should answer:

- what failed
- where it failed
- why it failed
- how to fix it
- which test should prevent it next time

## 5. Run regression before every change

Run the same case set before changing:

- prompt
- model
- schema retrieval
- skill definition
- SQL review rules
- MCP tool implementation

If the pass rate improves but P0 cases regress, do not ship.

