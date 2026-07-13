import os
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

from db_connection import get_connection


BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

IMAGE_DIR = os.path.join(
    BASE_DIR,
    "images"
)

os.makedirs(
    IMAGE_DIR,
    exist_ok=True
)

# Execute SQL Query

def execute_query(connection, query):
    try:
        df = pd.read_sql(query, connection)
        return df
    except Exception as e:
        print(f"Error executing query: {e}")
        return pd.DataFrame()
    
    
#  Sales By Category

def sales_by_category(connection):
    query = """
    SELECT p.category, SUM(s.sales) as total_sales
    FROM products p JOIN sales s 
    ON p.product_id = s.product_id
    GROUP BY p.category
    ORDER BY total_sales DESC
    """
    df = execute_query(connection, query)

    # Visualize Sales By Category

    plt.figure(figsize=(8,5))

    plt.bar(df['category'], df['total_sales'], color='skyblue')
    plt.title("Sales by Category")
    plt.xlabel("Category")
    plt.ylabel("Sales")
    plt.tight_layout()
    plt.savefig(os.path.join(IMAGE_DIR, 'sales_by_category.png'), dpi=300)
    plt.close()
    print("Sales by Category chart completed")


#  Monthly Revenue Trend

def monthly_revenue_trend(connection):
    query = """
    SELECT DATE_TRUNC('month',o.order_date) AS month, SUM(s.sales) AS revenue
    FROM sales s JOIN orders o 
    ON s.order_id = o.order_id
    GROUP BY month
    ORDER BY month
    """
    df = execute_query(connection,query)

    # Visualize Monthly Revenue Trend

    plt.figure(figsize=(10,5))

    plt.plot(df['month'], df['revenue'] ,marker='o')
    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(IMAGE_DIR,'monthly_revenue_trend.png'), dpi=300)
    plt.close()
    print("Monthly Revenue Trend chart completed")

#  Monthly Profit Trend

def monthly_profit_trend(connection):
    query = """
    SELECT DATE_TRUNC('month',o.order_date) AS month, SUM(s.profit) AS profit
    FROM sales s JOIN orders o
    ON s.order_id = o.order_id
    GROUP BY month
    ORDER BY month
    """

    df= execute_query(connection, query)

    # Visualize Monthly Profit Trend
    plt.figure(figsize=(10,5))
    plt.plot(df['month'],df['profit'],marker='o')
    plt.title("Monthly Profit Trend")
    plt.xlabel("Month")
    plt.ylabel("Profit")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(IMAGE_DIR,'monthly_profit_trend.png'), dpi=300)
    plt.close()
    print("Monthly Profit Trend chart completed")

# Top Products

def top_products(connection):
    query = """
    SELECT p.product_name, SUM(s.sales) as revenue
    FROM products p JOIN sales s
    ON p.product_id = s.product_id
    GROUP BY p.product_name
    ORDER BY revenue DESC
    LIMIT 10
    """
    df = execute_query(connection, query)

    # Visualize Top Products
    plt.figure(figsize=(10,6))
    plt.barh(df["product_name"], df["revenue"], color="lightgreen")
    plt.title("Top 10 Products by Revenue")
    plt.xlabel("Revenue")
    plt.tight_layout()
    plt.savefig(os.path.join(IMAGE_DIR, 'top_products.png'), dpi=300)
    plt.close()
    print("Top Products chart completed")

# Sales By Region

def sales_by_region(connection):
    query = """
    SELECT l.region, SUM(s.sales) as total_sales
    FROM sales s JOIN orders o
    ON s.order_id = o.order_id
    JOIN locations l
    ON o.location_id = l.location_id
    GROUP BY l.region
    """
    df = execute_query(connection, query)

    # Visualize Sales By Region
    plt.figure(figsize=(7,7))
    plt.pie(df['total_sales'], labels=df['region'], autopct='%1.1f%%')
    plt.title("Sales by Region")
    plt.tight_layout()
    plt.savefig(os.path.join(IMAGE_DIR, 'sales_by_region.png'), dpi=300)
    plt.close()
    print("Sales by Region chart completed")

# Customer Segment Analysis

def customer_segment(connection):
    query = """
    SELECT c.segment, SUM(s.sales) as revenue
    FROM sales s JOIN orders o
    ON s.order_id = o.order_id
    JOIN customers c
    ON o.customer_id = c.customer_id
    GROUP BY c.segment
    """
    df = execute_query(connection, query)

    # Visualize Customer Segment Analysis
    plt.figure(figsize=(8,5))
    plt.bar(df['segment'], df['revenue'])
    plt.title("Sales by Customer Segment")
    plt.xlabel("Segment")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(os.path.join(IMAGE_DIR, 'customer_segment.png'), dpi=300)
    plt.close()
    print("Customer Segment Analysis chart completed")


# Discount vs Profit Analysis

def discount_analysis(connection):

    query = """

    SELECT discount, profit FROM sales;

    """

    df = execute_query(connection, query)

    # Visualize Discount vs Profit

    plt.figure(figsize=(8,5))
    plt.scatter(df["discount"], df["profit"])
    plt.title("Discount vs Profit")
    plt.xlabel("Discount")
    plt.ylabel("Profit")
    plt.tight_layout()
    plt.savefig(os.path.join(IMAGE_DIR, "discount_analysis.png"), dpi=300)
    plt.close()
    print("Discount analysis completed")


# Correlation Matrix

def correlation_analysis(connection):

    query = """

    SELECT sales, profit, quantity, discount FROM sales;

    """

    df = execute_query(connection, query)

    correlation = df.corr()
    print("\nCorrelation Matrix")

    print(correlation)


# Plotly Interactive Chart

def interactive_sales_chart(connection):

    query = """

    SELECT p.category, SUM(s.sales) AS sales 
    FROM sales s JOIN products p
    ON s.product_id = p.product_id
    GROUP BY p.category;
    """

    df = execute_query(connection, query)

    fig = px.bar(df, x="category", y="sales", title="Interactive Sales By Category")

    fig.show()


# MAIN FUNCTION

def main():

    connection = None

    try:

        connection = get_connection()

        print("Database connected")

        sales_by_category(connection)

        monthly_revenue_trend(connection)

        monthly_profit_trend(connection)

        top_products(connection)

        sales_by_region(connection)

        customer_segment(connection)

        discount_analysis(connection)

        correlation_analysis(connection)

        interactive_sales_chart(connection)


        print("\nKPI Analysis completed successfully")


    except Exception as e:

        print("Error:", e)

    finally:

        if connection:

            connection.close()

            print("Database connection closed")


if __name__ == "__main__":

    main()