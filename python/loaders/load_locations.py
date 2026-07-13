
def load_locations(connection, location_df):

    cursor = connection.cursor()

    location_map = {}

    insert_query = """
        INSERT INTO locations (country, city, state, postal_code, region)
        VALUES (%s, %s, %s, %s, %s)
        RETURNING location_id;
    """


    for _, row in location_df.iterrows():
        cursor.execute(insert_query, (row['country'], row['city'], row['state'], row['postal_code'], row['region']))

        location_id = cursor.fetchone()[0]

        key = (
            row["country"],
            row["city"],
            row["state"],
            row["postal_code"],
            row["region"]
        )
        
        location_map[key] = location_id

    return location_map