import pandas as pd
from db_connection import get_connection
from loaders.load_customers import load_customers
from loaders.load_products import load_products
from loaders.load_locations import load_locations
from loaders.load_orders import load_orders
from loaders.load_sales import load_sales

def main():

    connection = None

    try:

        # Connect to PostgreSQL
        connection = get_connection()

        # Read CSV
        df = pd.read_csv("data/processed/Superstore_Featured.csv",parse_dates=['order_date', 'ship_date'])

        # Create DataFrames for each table
        customers_df = df[
            [
                "customer_id",
                "customer_name",
                "segment"
            ]
        ].drop_duplicates()

        products_df = df[
            [
                "product_id",
                "category",
                "sub_category",
                "product_name"
            ]
        ].drop_duplicates(subset=["product_id"])

        locations_df = df[
            [
                "country",
                "city",
                "state",
                "postal_code",
                "region"
            ]
        ].drop_duplicates()

        orders_df = df[
            [
                "order_id",
                "customer_id",
                "country",
                "city",
                "state",
                "postal_code",
                "region",
                "order_date",
                "ship_date",
                "ship_mode"
            ]
        ].drop_duplicates()

        sales_df = df[
            [
                "order_id",
                "product_id",
                "sales",
                "quantity",
                "discount",
                "profit"
            ]
        ].drop_duplicates()

        # Load tables
        load_customers(connection, customers_df)
        load_products(connection, products_df)
        location_map = load_locations(connection, locations_df)
        load_orders(connection, orders_df, location_map)
        load_sales(connection, sales_df)

        connection.commit()
        print("ETL completed successfully.")
    
    except Exception as e:

        connection.rollback()
        print("ETL Failed")
        print(e)

    finally:
            
        connection.close()
        print("Database connection closed.")

if __name__ == "__main__":
    main()
