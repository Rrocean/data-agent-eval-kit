select
  sum(sku_pay_amount) as pay_gmv
from dwd_trade_order_sku_detail_di
where dt = '${yesterday}'
  and is_test_order = 0;

