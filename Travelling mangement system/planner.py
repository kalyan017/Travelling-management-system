def create_daywise_plan(attractions, days, places_per_day=3):
    """
    Creates a simple plan:
    Day 1 -> first 3 attractions
    Day 2 -> next 3 attractions
    ...
    """
    plan = {}
    idx = 0

    for d in range(1, days + 1):
        plan[f"Day {d}"] = attractions[idx: idx + places_per_day]
        idx += places_per_day

    return plan
