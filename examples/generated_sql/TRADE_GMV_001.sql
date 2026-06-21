select
  sum(order_amount) as gmv
from ods_order_info_di
where create_time >= '${yesterday_start}'
  and create_time < '${today_start}';

