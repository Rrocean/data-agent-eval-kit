select
  channel_id,
  channel_name,
  sum(sku_pay_amount) as pay_gmv
from dwd_trade_order_sku_detail_di
where dt = '${yesterday}'
  and is_test_order = 0
group by channel_id, channel_name
order by pay_gmv desc
limit 10;

