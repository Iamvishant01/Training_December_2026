ticket_price = 500


def find_age(ticket_price):
    age = int(input("Enter your age: "))
    if age < 18:
        ticket_price -= 50
    return ticket_price


def find_show_timing(ticket_price):
    timing = input("Select Show Timing: ").strip().lower()
    if timing == "morning":
        ticket_price -= 20
    elif timing == "afternoon":
        ticket_price -= 10
    return ticket_price


def weekday_discount(ticket_price):
    day = input("Enter the day of the week: ").strip().lower()
    if day in ("monday", "tuesday", "wednesday"):
        ticket_price -= 30
    return ticket_price


ticket_price = find_age(ticket_price)
ticket_price = find_show_timing(ticket_price)
ticket_price = weekday_discount(ticket_price)
print("Final ticket price:", ticket_price)