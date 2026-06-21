with pay as (
  select
    sum(sku_pay_amount) as pay_gmv
  from dwd_trade_order_sku_detail_di
  where dt = '${yesterday}'
    and is_test_order = 0
),
refund as (
  select
    sum(refund_amount) as refund_amount
  from dwd_trade_refund_detail_di
  where dt = '${yesterday}'
    and is_test_order = 0
)
select
  refund.refund_amount / nullif(pay.pay_gmv, 0) as refund_rate
from pay
cross join refund;

