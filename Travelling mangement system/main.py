from recommender import get_hotels, get_restaurants, get_attractions
from planner import create_daywise_plan
from utils import budget_split, print_header, safe_int_input

def main():
    print_header("🌍 Travelling Management System (Console App)")

    city = input("Enter city (Hyderabad/Bangalore): ").strip()
    budget = safe_int_input("Enter budget per day (₹): ")
    days = safe_int_input("Enter number of days: ")

    hotel_budget, food_budget, attraction_budget = budget_split(budget)

    print_header("📌 Budget Split")
    print(f"Hotel Budget/day      : ₹{hotel_budget}")
    print(f"Food Budget/day       : ₹{food_budget}")
    print(f"Attraction Budget/day : ₹{attraction_budget}")

    # 🔥 Fetch from DB
    print("\nFetching recommendations from database...")

    try:
        hotels = get_hotels(city, hotel_budget)
        restaurants = get_restaurants(city, food_budget)
        attractions = get_attractions(city, attraction_budget)
    except Exception as e:
        print("❌ ERROR while fetching data from DB:", e)
        import traceback
        traceback.print_exc()
        return


    # Debug counts
    print("Hotels found:", len(hotels))
    print("Restaurants found:", len(restaurants))
    print("Attractions found:", len(attractions))

    # Display Hotels
    print_header("🏨 Recommended Hotels")
    if not hotels:
        print("❌ No hotels found under your budget.")
    else:
        for h in hotels[:5]:
            print(f"- {h[0]} | ₹{h[1]} | Rating {h[2]} | Amenities: {h[3]}")

    # Display Restaurants
    print_header("🍽️ Recommended Restaurants")
    if not restaurants:
        print("❌ No restaurants found under your budget.")
    else:
        for r in restaurants[:5]:
            print(f"- {r[0]} | ₹{r[1]} | Rating {r[2]} | Cuisine: {r[3]}")

    # Display Attractions
    print_header("📍 Recommended Attractions")
    if not attractions:
        print("❌ No attractions found under your budget.")
    else:
        for a in attractions[:10]:
            print(f"- {a[0]} | Entry ₹{a[1]} | Rating {a[2]} | Category: {a[3]}")

    # Day-wise Plan
    if attractions:
        plan = create_daywise_plan(attractions, days)

        print_header("🗓️ Day-wise Travel Plan")
        for day, places in plan.items():
            print(day + ":")
            if not places:
                print("  -> No more attractions available.")
            else:
                for p in places:
                    print("  ->", p[0])

    print_header("✅ Thank you for using Travelling Management System")

if __name__ == "__main__":
    main()
