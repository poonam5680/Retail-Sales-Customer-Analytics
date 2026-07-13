''' Monthly Sales View '''

CREATE VIEW monthly_sales AS
SELECT
DATE_TRUNC(
'month',
o.order_date
) AS month,

SUM(s.sales) AS revenue
FROM sales s
JOIN orders o
ON s.order_id=o.order_id
GROUP BY month;

SELECT * FROM monthly_sales;


''' Customer Summary View '''
CREATE VIEW customer_summary AS
SELECT
c.customer_id,c.customer_name,SUM(s.sales) AS revenue,SUM(s.profit) AS profit
FROM sales s JOIN orders o
ON s.order_id=o.order_id
JOIN customers c
ON o.customer_id=c.customer_id
GROUP BY
c.customer_id,
c.customer_name;

SELECT * FROM customer_summary;

''' Use RANK() window function '''
SELECT
    customer_name,
    revenue,
    RANK() OVER (ORDER BY revenue DESC)
FROM customer_summary;

''' Product Summary View '''
CREATE VIEW product_summary AS

SELECT p.product_id, p.product_name, SUM(s.sales) revenue, SUM(s.profit) profit
FROM sales s JOIN products p
ON s.product_id=p.product_id
GROUP BY
p.product_id,
p.product_name;

SELECT * FROM product_summary;