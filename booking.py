from fare import CLASSES, TRAINS, get_discount, get_fare, get_travel_time, is_valid_weight
from routes import CITIES, ROUTES, get_distance


def get_number(prompt, minimum, maximum=None):
    while True:
        try:
            value = int(input(prompt))
            if value < minimum or (maximum is not None and value > maximum):
                print("That number is out of range. Try again.")
            else:
                return value
        except ValueError:
            print("Enter a whole number.")
        except (EOFError, KeyboardInterrupt):
            print("\nBooking cancelled.")
            return None


def get_weight(prompt):
    while True:
        try:
            weight = float(input(prompt))
            if is_valid_weight(weight):
                return weight
            print("Weight must be a number above zero.")
        except ValueError:
            print("Enter a valid weight.")
        except (EOFError, KeyboardInterrupt):
            print("\nBooking cancelled.")
            return None


def choose(title, choices):
    print("\n" + title)
    for i, choice in enumerate(choices, 1):
        print(f"{i}. {choice}")
    number = get_number("Choose a number: ", 1, len(choices))
    if number is None:
        return None
    return choices[number - 1]


def run():
    print("Railway Ticket Booking")
    print("\nRoutes:")
    for (start, end), distance in ROUTES.items():
        print(f"{start} to {end}: {distance} km")

    start = choose("Starting city", CITIES)
    if start is None:
        return

    destinations = [city for city in CITIES if get_distance(start, city) is not None]
    end = choose("Destination", destinations)
    if end is None:
        return
    distance = get_distance(start, end)

    train = choose("Train type", list(TRAINS))
    if train is None:
        return
    travel_class = choose("Travel class", list(CLASSES))
    if travel_class is None:
        return

    count = get_number("Number of passengers (1 to 20): ", 1, 20)
    if count is None:
        return

    passengers = []
    for i in range(count):
        print(f"\nPassenger {i + 1}")
        while True:
            try:
                name = input("Name: " ).strip()
            except (EOFError, KeyboardInterrupt):
                print("\nBooking cancelled.")
                return
            if name:
                break
            print("Name cannot be empty.")

        age = get_number("Age: ", 0, 120)
        if age is None:
            return
        baggage = get_weight("Baggage weight in kg: ")
        if baggage is None:
            return
        passengers.append((name, age, baggage, get_fare(distance, age, train, travel_class, baggage)))

    subtotal = round(sum(person[3] for person in passengers), 2)
    try:
        code = input("Promo code (press Enter to skip): " )
    except (EOFError, KeyboardInterrupt):
        print("\nBooking cancelled.")
        return

    discount, total, message = get_discount(subtotal, code)
    if message:
        print(message)

    time = get_travel_time(distance, train)
    hours = int(time)
    minutes = round((time - hours) * 60)
    if minutes == 60:
        hours += 1
        minutes = 0

    print("\nBooking Summary")
    print(f"Route: {start} to {end} ({distance} km)")
    print(f"Train: {train}, Class: {travel_class}")
    print(f"Travel time: about {hours} hours {minutes} minutes")
    for name, age, baggage, fare in passengers:
        print(f"{name}, age {age}, baggage {baggage} kg: INR {fare:.2f}")
    print(f"Subtotal: INR {subtotal:.2f}")
    print(f"Discount: INR {discount:.2f}")
    print(f"Total: INR {total:.2f}")
