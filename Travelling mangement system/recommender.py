from db_config import get_connection

def get_hotels(city, hotel_budget):
    conn = get_connection()
    cur = conn.cursor()

    query = """
    SELECT hotel_name, price_per_night, rating, amenities
    FROM hotels
    WHERE city=%s AND price_per_night <= %s
    ORDER BY rating DESC, price_per_night ASC
    """
    cur.execute(query, (city, hotel_budget))
    result = cur.fetchall()

    conn.close()
    return result


def get_restaurants(city, food_budget):
    conn = get_connection()
    cur = conn.cursor()

    query = """
    SELECT rest_name, avg_cost, rating, cuisine_type
    FROM restaurants
    WHERE city=%s AND avg_cost <= %s
    ORDER BY rating DESC, avg_cost ASC
    """
    cur.execute(query, (city, food_budget))
    result = cur.fetchall()

    conn.close()
    return result


def get_attractions(city, attraction_budget):
    conn = get_connection()
    cur = conn.cursor()

    query = """
    SELECT place_name, entry_fee, rating, category
    FROM attractions
    WHERE city=%s AND entry_fee <= %s
    ORDER BY rating DESC, entry_fee ASC
    """
    cur.execute(query, (city, attraction_budget))
    result = cur.fetchall()

    conn.close()
    return result
