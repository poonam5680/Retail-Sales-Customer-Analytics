''' Total Sales '''
SELECT SUM(sales) AS total_sales FROM sales;

''' Average sales '''
SELECT AVG(sales) AS average_sales FROM sales;

''' Total Profit '''
SELECT SUM(profit) AS total_profit FROM sales;

''' Average Profit '''
SELECT AVG(profit) AS average_profit FROM sales;

''' customer count '''
SELECT COUNT(DISTINCT(customer_id)) AS no_of_customers FROM customers;

''' Product count '''
SELECT COUNT(*) AS total_products FROM products;

''' Sales by Category '''
SELECT p.category, SUM(s.sales) AS total_sales FROM products p JOIN sales s ON p.product_id = s.product_id GROUP BY p.category;

''' Sales by Region '''
SELECT l.region,SUM(s.sales) AS total_sales 
FROM sales s JOIN orders o 
ON s.order_id = o.order_id 
JOIN locations l 
ON l.location_id = o.location_id 
GROUP BY l.region 
ORDER BY total_sales ASC;

''' Sales by State '''
SELECT l.state,SUM(s.sales) AS total_sales 
FROM sales s JOIN orders o 
ON s.order_id = o.order_id 
JOIN locations l 
ON l.location_id = o.location_id 
GROUP BY l.state 
ORDER BY total_sales ASC;

''' Sales by Customer Segment '''
SELECT c.segment, SUM(sales) AS total_sales
FROM customers c JOIN orders o
ON c.customer_id = o.customer_id
JOIN sales s 
ON o.order_id = s.order_id
GROUP BY c.segment;

''' Sales by Month '''
SELECT DATE_TRUNC(
        'month',
        o.order_date
    ) AS month, SUM(s.sales) AS monthly_sales
FROM orders o JOIN sales s 
ON o.order_id = s.order_id
GROUP BY month
order by month;

''' OR only month'''
SELECT TO_CHAR(o.order_date, 'MM') AS month, SUM(s.sales) AS monthly_sales
FROM orders o
JOIN sales s 
ON o.order_id = s.order_id
GROUP BY month
ORDER BY month;

''' Top Products '''
SELECT p.product_name, SUM(s.sales) AS revenue
FROM sales s JOIN products p
ON s.product_id = p.product_id
GROUP BY p.product_name
ORDER BY revenue DESC
LIMIT 10;

''' Worst Products '''
SELECT p.product_name, SUM(s.sales) As revenue
FROM sales s JOIN products p
ON s.product_id = p.product_id
GROUP by p.product_name
ORDER BY revenue ASC
LIMIT 10;

''' Top Customers '''
SELECT c.customer_name,SUM(s.sales) AS revenue
FROM sales s JOIN orders o
ON s.order_id=o.order_id
JOIN customers c
ON o.customer_id=c.customer_id
GROUP BY c.customer_name
ORDER BY revenue DESC
LIMIT 10;

''' Top States '''
SELECT l.state, SUM(s.sales) AS revenue
FROM sales s JOIN orders o
ON s.order_id=o.order_id

JOIN locations l
ON o.location_id=l.location_id

GROUP BY l.state

ORDER BY revenue DESC

LIMIT 10;

SELECT c.customer_name,p.product_name,l.state,l.region,SUM(s.sales) AS revenue, SUM(s.profit) AS profit
from sales s JOIN orders o 
ON s.order_id = o.order_id 
JOIN customers c
ON o.customer_id = c.customer_id
JOIN products p
ON s.product_id=p.product_id
JOIN locations l
ON o.location_id = l.location_id
GROUP BY 
c.customer_name,
p.product_name,
l.state,
l.region;

''' Monthly Sales CTE '''
WITH monthly_sales AS
(
SELECT
DATE_TRUNC(
'month',
o.order_date
) AS month,
SUM(s.sales) AS revenue
FROM sales s
JOIN orders o
ON s.order_id=o.order_id
GROUP BY month
)
SELECT *
FROM monthly_sales;

''' Customer Revenue CTE '''

with customer_revenue AS(
SELECT c.customer_name,SUM(s.sales) AS revenue 
FROM sales s JOIN orders o
ON s.order_id=o.order_id
JOIN customers c
ON o.customer_id=c.customer_id
GROUP BY c.customer_name
)
SELECT * FROM customer_revenue
ORDER BY revenue DESC;


''' Window Functions '''
''' find running total directly existing table'''
SELECT
    sales_id,
    sales,
    SUM(sales) OVER (
        ORDER BY sales_id
    ) AS running_total
FROM sales;

''' rank customers by revenue using CTE '''
WITH customer_revenue AS
(
    SELECT
        c.customer_id,
        c.customer_name,
        SUM(s.sales) AS revenue
    FROM customers c
    JOIN orders o
        ON c.customer_id = o.customer_id
    JOIN sales s
        ON o.order_id = s.order_id
    GROUP BY
        c.customer_id,
        c.customer_name
)

SELECT
    customer_name,
    revenue,
    RANK() OVER (
        ORDER BY revenue DESC
    ) AS customer_rank
FROM customer_revenue;
