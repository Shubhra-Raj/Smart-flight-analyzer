import sys
from datetime import datetime

sys.stdout.reconfigure(encoding="utf-8")

# Each flight: airline, number, price, taxes, minutes, stops, free baggage (kg), extra Rs per kg
FLIGHTS = [
    ("IndiGo", "6E 532", 5842, 600, 130, 0, 15, 400),
    ("Air India", "AI 643", 6530, 600, 155, 0, 20, 500),
    ("Vistara", "UK 991", 7240, 700, 170, 1, 15, 450),
    ("SpiceJet", "SG 812", 5990, 800, 200, 1, 15, 350),
    ("Go First", "G8 178", 6120, 960, 165, 1, 15, 400),
]

# Weights: price, baggage, speed, stops
PREFERENCES = {
    "Lowest Price": (0.55, 0.15, 0.15, 0.15),
    "More Baggage": (0.25, 0.45, 0.15, 0.15),
    "Shortest Journey": (0.15, 0.15, 0.55, 0.15),
    "Best Overall Value": (0.40, 0.25, 0.20, 0.15),
}

def line():
    print("=" * 78)

def heading(text):
    print()
    print(text)

def hours_minutes(minutes):
    return f"{minutes // 60}h {minutes % 60}m"

def ask_number(prompt, number_type, low, high):
    while True:
        try:
            value = number_type(input(prompt).strip())
            if low <= value <= high:
                return value
            print(f"  Enter a value between {low} and {high}.")
        except ValueError:
            print("  Invalid input, try again.")

def ask_date(prompt):
    while True:
        try:
            return datetime.strptime(input(prompt).strip(), "%Y-%m-%d").date()
        except ValueError:
            print("  Use the format YYYY-MM-DD.")

def show_table(headers, rows, widths):
    print("  ".join(f"{h:<{w}}" for h, w in zip(headers, widths)))
    for row in rows:
        print("  ".join(f"{str(c):<{w}}" for c, w in zip(row, widths)))

def total_cost(flight, passengers, bag_kg):
    extra_kg = max(0, bag_kg - flight[6])
    return (flight[2] + flight[3]) * passengers + extra_kg * flight[7] * passengers

def rank_flights(passengers, bag_kg, weights):
    costs = [total_cost(f, passengers, bag_kg) for f in FLIGHTS]
    times = [f[4] for f in FLIGHTS]
    best_bag = max(f[6] for f in FLIGHTS)
    results = []
    for flight, cost in zip(FLIGHTS, costs):
        price_score = 1 - (cost - min(costs)) / (max(costs) - min(costs))
        bag_score = flight[6] / best_bag
        time_score = 1 - (flight[4] - min(times)) / (max(times) - min(times))
        stops_score = 1 - flight[5] * 0.5
        scores = (price_score, bag_score, time_score, stops_score)
        total = sum(s * w for s, w in zip(scores, weights)) * 100
        results.append((total, cost, flight))
    results.sort(key=lambda item: -item[0])
    return results

def main():
    line()
    print(f"{'SMART FLIGHT ANALYZER':^78}")
    print(f"{'Flight Comparison • Budget Optimization • Baggage Analysis':^78}")
    print(f"{'Personalized Booking Recommendation System':^78}")
    line()
    heading("FLIGHT SEARCH & COMPARISON")
    source = input("Enter source city: ").title()
    destination = input("Enter destination city: ").title()
    travel_date = ask_date("Enter travel date (YYYY-MM-DD): ")
    passengers = ask_number("Enter number of passengers: ", int, 1, 9)
    if not source or not destination or source == destination:
        print("Enter two different cities.")
        return
    print(f"✓ Found {len(FLIGHTS)} flights from {source} to {destination} on {travel_date}\n")
    rows = []
    for number, f in enumerate(FLIGHTS, 1):
        rows.append((number, f[0], f[1], f"₹{f[2]:,}", hours_minutes(f[4]), f[5], f"{f[6]} kg"))
    show_table(["#", "Airline", "Flight No.", "Price (INR)", "Duration", "Stops", "Baggage"],
               rows, [3, 10, 10, 12, 9, 6, 8])
    line()
    heading("BAGGAGE ANALYSIS")
    picked = FLIGHTS[ask_number("Select flight number (1-5): ", int, 1, 5) - 1]
    bag_kg = ask_number("Check-in baggage weight per person in kg: ", float, 0, 50)
    extra_kg = max(0, bag_kg - picked[6])
    if extra_kg == 0:
        extra_text = "No extra cost"
    else:
        extra_text = f"₹{extra_kg * picked[7] * passengers:,.0f} extra"
    print(f"\nSelected Flight: {picked[0]} ({picked[1]}) - ₹{picked[2]:,}\n")
    print("Cabin Baggage    : 7 kg (Included)")
    print(f"Check-in Baggage : {picked[6]} kg (Included)")
    print(f"Excess Baggage   : {extra_kg:g} kg ({extra_text})")
    print(f"Total Trip Cost  : ₹{total_cost(picked, passengers, bag_kg):,.0f}")
    if extra_kg == 0:
        print("✓ Good to go! Your baggage is within the limit.")
    else:
        print("! Excess baggage fee applies.")
    input("\nPress Enter to continue: ")
    line()
    heading("PERSONALIZED RECOMMENDATION")
    budget = ask_number("Your budget in ₹: ", float, 1, 10_000_000)
    names = list(PREFERENCES)
    for number, name in enumerate(names, 1):
        print(f"  {number}. {name}")
    focus = names[ask_number("Primary focus (1-4): ", int, 1, 4) - 1]
    ranked = [r for r in rank_flights(passengers, bag_kg, PREFERENCES[focus]) if r[1] <= budget]
    if not ranked:
        print(f"No flight fits your budget of ₹{budget:,.0f}.")
        return
    print(f"\nPrimary Focus : {focus}")
    print(f"Budget        : ₹{budget:,.0f}")
    print(f"Travellers    : {passengers} Adult(s)")
    print(f"Route         : {source} → {destination}")
    print(f"Date          : {travel_date:%d %b %Y}")
    heading("Top Recommended Flights")
    rows = []
    for position, (score, cost, f) in enumerate(ranked, 1):
        star = "★ " if position == 1 else "  "
        rows.append((star + str(position), f[0], f[1], f"₹{f[2]:,}", hours_minutes(f[4]),
                     f[5], f"₹{cost:,.0f}", f"{score:.1f}"))
    show_table(["Rank", "Airline", "Flight No.", "Price (INR)", "Duration", "Stops", "Total Trip Cost", "Score"],
               rows, [6, 10, 10, 12, 9, 6, 16, 6])
    best_score, best_cost, best = ranked[0]
    heading("WHY THIS FLIGHT?")
    print(f"✓ Fits your budget (₹{best_cost:,.0f} <= ₹{budget:,.0f})")
    if best[5] == 0:
        print("✓ Non-stop flight (less travel time & less hassle)")
    else:
        print(f"✓ {best[5]} stop only")
    print(f"✓ {best[6]} kg baggage allowance included")
    print(f"✓ Best score for '{focus}' ({best_score:.1f})")
    print(f"\nRecommended: {best[0]} ({best[1]}) - ₹{best_cost:,.0f}")

main()
