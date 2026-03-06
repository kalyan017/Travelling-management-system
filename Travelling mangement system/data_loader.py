from db_config import get_connection
from utils import print_header

def insert_sample_data():
    conn = get_connection()
    cur = conn.cursor()

    # Hotels
    hotels_data = [
        ("Taj Krishna", "Hyderabad", 4500, 4.6, "wifi,pool,breakfast"),
        ("Lemon Tree", "Hyderabad", 2800, 4.2, "wifi,breakfast"),
        ("OYO Budget Stay", "Hyderabad", 1200, 3.8, "wifi"),
        ("Novotel", "Bangalore", 5000, 4.5, "wifi,pool,gym"),
        ("Treebo Trend", "Bangalore", 2000, 4.0, "wifi,breakfast"),
        ("FabHotel", "Bangalore", 1800, 3.9, "wifi")
    ]

    cur.executemany("""
        INSERT INTO hotels (hotel_name, city, price_per_night, rating, amenities)
        VALUES (%s, %s, %s, %s, %s)
    """, hotels_data)

    # Restaurants
    restaurants_data = [
        ("Paradise Biryani", "Hyderabad", 500, 4.5, "Biryani"),
        ("Chutneys", "Hyderabad", 300, 4.3, "South Indian"),
        ("Mehfil", "Hyderabad", 400, 4.2, "Biryani"),
        ("Nagarjuna", "Bangalore", 450, 4.4, "Andhra Meals"),
        ("CTR", "Bangalore", 250, 4.5, "South Indian"),
        ("Empire Restaurant", "Bangalore", 400, 4.2, "Biryani")
    ]

    cur.executemany("""
        INSERT INTO restaurants (rest_name, city, avg_cost, rating, cuisine_type)
        VALUES (%s, %s, %s, %s, %s)
    """, restaurants_data)

    # Attractions
    attractions_data = [
        ("Charminar", "Hyderabad", 50, 4.4, "Historical"),
        ("Golconda Fort", "Hyderabad", 100, 4.5, "Historical"),
        ("Ramoji Film City", "Hyderabad", 1200, 4.6, "Entertainment"),
        ("Hussain Sagar", "Hyderabad", 0, 4.2, "Lake"),
        ("Lalbagh Botanical Garden", "Bangalore", 20, 4.5, "Nature"),
        ("Bangalore Palace", "Bangalore", 230, 4.3, "Historical"),
        ("Cubbon Park", "Bangalore", 0, 4.4, "Nature"),
        ("ISKCON Temple", "Bangalore", 0, 4.6, "Temple")
    ]

    cur.executemany("""
        INSERT INTO attractions (place_name, city, entry_fee, rating, category)
        VALUES (%s, %s, %s, %s, %s)
    """, attractions_data)

    conn.commit()
    conn.close()

    print_header("✅ Sample Data Inserted Successfully!")

if __name__ == "__main__":
    insert_sample_data()
