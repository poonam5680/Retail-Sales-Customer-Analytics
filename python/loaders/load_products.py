
def load_products(connection, product_df):
    cursor = connection.cursor()

    insert_query = """
    INSERT INTO products
    (
        product_id,
        category,
        sub_category,
        product_name
    )
    VALUES (%s,%s,%s,%s)
    ON CONFLICT (product_id)
    DO NOTHING;
    """

    for _, row in product_df.iterrows():
        cursor.execute(insert_query, (
            row["product_id"],
            row["category"],
            row["sub_category"],
            row["product_name"]
        ))

