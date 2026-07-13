
def load_customers(connection, customers_df):

    cursor = connection.cursor()

    insert_query = """
    INSERT INTO customers
        (customer_id, customer_name, segment)
        VALUES (%s, %s, %s);
    """

    for _, row in customers_df.iterrows():              # Iterate over each row in the DataFrame(_ :is used Because we don’t need the row number)
        cursor.execute(insert_query, (row['customer_id'], row['customer_name'], row['segment']))
