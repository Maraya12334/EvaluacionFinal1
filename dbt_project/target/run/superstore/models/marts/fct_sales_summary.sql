
  
    
    

    create  table
      "superstore"."analytics"."fct_sales_summary__dbt_tmp"
  
    as (
      SELECT
    DATE_TRUNC('month', order_date) AS month,
    region,
    category,
    SUM(sales)                    AS total_sales,
    SUM(profit)                   AS total_profit,
    AVG(profit)                   AS avg_profit,
    COUNT(DISTINCT order_id)      AS order_count,
    SUM(quantity)                 AS total_units

FROM "superstore"."analytics"."stg_orders"

GROUP BY 1, 2, 3
ORDER BY 1, 2, 3
    );
  
  