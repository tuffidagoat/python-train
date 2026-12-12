TRAINS = {
    "Superfast": {"speed": 120, "premium": 1.50, "extra": 100},
    "Express": {"speed": 110, "premium": 1.25, "extra": 50},
    "Fast Passenger": {"speed": 90, "premium": 1.00, "extra": 0},
}

CLASSES = {
    "Sleeper": {"fare": 1.0, "bag": 20},
    "AC 3-Tier": {"fare": 1.5, "bag": 30},
    "AC 2-Tier": {"fare": 2.0, "bag": 40},
}


def get_fare(distance, age, train, travel_class, baggage):
    fare = 100

    if distance > 300:
        fare += 100 + 200 * 0.8 + (distance - 300) * 0.6
    elif distance > 100:
        fare += 100 + (distance - 100) * 0.8
    else:
        fare += distance * 1.0

    if age > 60:
        fare *= 0.6

    fare *= TRAINS[train]["premium"]
    fare *= CLASSES[travel_class]["fare"]

    extra_bag = max(0, baggage - CLASSES[travel_class]["bag"])
    fare += extra_bag * 15
    fare += TRAINS[train]["extra"]
    return round(fare, 2)


def get_travel_time(distance, train):
    return distance / TRAINS[train]["speed"]


def get_discount(subtotal, code):
    code = code.strip().upper()
    if code == "ADG20":
        discount = subtotal * 0.20
        return round(discount, 2), round(subtotal - discount, 2), "ADG20 applied."
    if code == "WINTER500":
        discount = min(500, subtotal)
        return discount, round(subtotal - discount, 2), "WINTER500 applied."
    if code == "":
        return 0, round(subtotal, 2), ""
    return 0, round(subtotal, 2), "Invalid code. No discount applied."


def is_valid_weight(weight):
    return weight > 0 and weight != float("inf")
