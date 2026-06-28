
  
  create view "superstore"."analytics"."stg_orders__dbt_tmp" as (
    SELECT
    row_id,
    order_id,
    "Order Date" AS order_date,
    "Ship Date" AS ship_date,
    "Customer ID" AS customer_id,
    "Customer Name" AS customer_name,
    Segment AS segment,
    Region AS region,
    Category AS category,
    "Sub-Category" AS sub_category,
    "Product Name" AS product_name,
    CAST(Sales AS DOUBLE) AS sales,
    CAST(Quantity AS INTEGER) AS quantity,
    CAST(Discount AS DOUBLE) AS discount,
    CAST(Profit AS DOUBLE) AS profit

FROM read_parquet('/workspace/data/raw/superstore_clean.parquet')

WHERE Sales > 0
  );
