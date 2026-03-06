def budget_split(budget_per_day: int):
    """
    Splits daily budget into:
    60% hotel, 25% food, 15% attractions
    """
    hotel_budget = int(budget_per_day * 0.60)
    food_budget = int(budget_per_day * 0.25)
    attraction_budget = int(budget_per_day * 0.15)
    return hotel_budget, food_budget, attraction_budget


def print_header(title):
    print("\n" + "=" * 50)
    print(title)
    print("=" * 50)


def safe_int_input(msg):
    while True:
        try:
            return int(input(msg))
        except ValueError:
            print("❌ Please enter a valid number.")
