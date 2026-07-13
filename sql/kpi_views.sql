-- Total Revenue

CREATE VIEW kpi_total_revenue AS
SELECT ROUND(SUM(sales), 2) AS total_revenue
FROM sales;

-- Total Profit

CREATE VIEW kpi_total_profit AS
SELECT ROUND(SUM(profit), 2) AS total_profit
FROM sales;

-- Profit Margin %

CREATE VIEW kpi_profit_margin AS
SELECT ROUND((SUM(profit) / SUM(sales)) * 100, 2) AS profit_margin
FROM sales;

-- Average Order Value

CREATE VIEW kpi_average_order_value AS
SELECT ROUND(SUM(s.sales) / COUNT(DISTINCT o.order_id),2) AS average_order_value
FROM sales s JOIN orders o 
ON s.order_id = o.order_id;

-- Total Orders

CREATE VIEW kpi_total_orders AS
SELECT COUNT(DISTINCT order_id) AS total_orders
FROM orders;

-- Total Customers

CREATE VIEW kpi_total_customers AS
SELECT COUNT(customer_id) AS total_customers
FROM customers;


-- Repeat Customers

CREATE VIEW kpi_repeat_customers AS
SELECT COUNT(*) AS repeat_customers
FROM (SELECT customer_id, COUNT(order_id) AS order_count
      FROM orders
      GROUP BY customer_id
      HAVING COUNT(order_id) > 1) AS repeat_customers;

-- Average Shipping Days

CREATE VIEW kpi_average_shipping_days AS
SELECT ROUND(AVG(ship_date - order_date), 2) AS average_shipping_days
FROM orders;

-- Average Discount Percentage

CREATE VIEW kpi_average_discount AS
SELECT ROUND(AVG(discount)*100, 2) AS average_discount_percentage
FROM sales;

-- Top Performing Category

CREATE VIEW kpi_top_category AS
SELECT p.category, ROUND(SUM(s.sales),2) AS revenue
FROM sales s JOIN products p
ON s.product_id = p.product_id
GROUP BY p.category
ORDER BY revenue DESC
LIMIT 1;


-- Top Region By Revenue

CREATE VIEW kpi_top_region AS
SELECT l.region, ROUND(SUM(s.sales),2) AS revenue
FROM sales s JOIN orders o
ON s.order_id = o.order_id
JOIN locations l
ON o.location_id = l.location_id
GROUP BY l.region
ORDER BY revenue DESC
LIMIT 1;


-- verify all the Views

SELECT table_name
FROM information_schema.views
WHERE table_name LIKE 'kpi%';


-- verify all the Views created

SELECT * FROM kpi_total_revenue;

SELECT * FROM kpi_total_profit;

SELECT * FROM kpi_profit_margin;

SELECT * FROM kpi_average_order_value;

SELECT * FROM kpi_total_orders;

SELECT * FROM kpi_total_customers;

SELECT * FROM kpi_repeat_customers;

SELECT * FROM kpi_average_shipping_days;

SELECT * FROM kpi_average_discount;

SELECT * FROM kpi_top_category;

SELECT * FROM kpi_top_region;