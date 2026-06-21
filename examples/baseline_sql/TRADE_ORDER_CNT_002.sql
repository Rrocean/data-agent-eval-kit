select
  count(distinct order_id) as pay_order_cnt
from dwd_trade_order_sku_detail_di
where dt = '${yesterday}'
  and is_test_order = 0;

