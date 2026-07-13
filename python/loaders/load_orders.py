
def load_orders(connetion, order_df,location_map):

    cursor = connetion.cursor()

    insert_query = """
    INSERT INTO orders (order_id, customer_id, location_id, order_date, ship_date, ship_mode)
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    for _, row in order_df.iterrows():

        location_key = (
            row["country"], 
            row["city"],
            row["state"],
            row["postal_code"],
            row["region"]
        )
        location_id = location_map[location_key]

        cursor.execute(insert_query, (
                row["order_id"],
                row["customer_id"],
                location_id,
                row["order_date"],
                row["ship_date"],
                row["ship_mode"]
            )
        )
