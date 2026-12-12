ROUTES = {
    ("New Delhi", "Mumbai"): 1460,
    ("New Delhi", "Kolkata"): 1525,
    ("New Delhi", "Chennai"): 2200,
    ("New Delhi", "Hyderabad"): 1670,
    ("Mumbai", "Kolkata"): 1970,
    ("Mumbai", "Chennai"): 1300,
    ("Mumbai", "Hyderabad"): 711,
    ("Kolkata", "Chennai"): 1200,
    ("Kolkata", "Hyderabad"): 1600,
    ("Chennai", "Hyderabad"): 633,
}

CITIES = ["New Delhi", "Mumbai", "Kolkata", "Chennai", "Hyderabad"]


def get_distance(start, end):
    if (start, end) in ROUTES:
        return ROUTES[(start, end)]
    if (end, start) in ROUTES:
        return ROUTES[(end, start)]
    return None
