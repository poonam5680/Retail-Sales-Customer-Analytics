
def load_sales(connection, sales_df):
    cursor = connection.cursor()

    insert_query = """
    INSERT INTO sales
    (
        order_id,
        product_id,
        sales,
        quantity,
        discount,
        profit
    )
    VALUES
    (%s, %s, %s, %s, %s, %s);
    """

    for _, row in sales_df.iterrows():
        cursor.execute(insert_query, (
            row["order_id"],
            row["product_id"],
            row["sales"],
            row["quantity"],
            row["discount"],
            row["profit"]
        ))

    
