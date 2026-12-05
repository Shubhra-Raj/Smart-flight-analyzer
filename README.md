# Smart Flight Analyzer

A beginner-friendly Python command-line program that compares flights, analyses baggage costs and recommends the best flight based on your budget and preferences.

## Features

- Flight comparison table (airline, price, duration, stops, baggage)
- Baggage analysis with excess baggage fee calculation
- Personalized recommendation based on your budget and primary focus:
  - Lowest Price
  - More Baggage
  - Shortest Journey
  - Best Overall Value
- Input validation for dates, numbers and cities

## Requirements

- Python 3.7 or newer
- No external libraries needed (uses only the standard library)

## How to Run

```bash
python smart_flight_analyzer.py
```

## How It Works

1. Enter source city, destination city, travel date (YYYY-MM-DD) and number of passengers.
2. Pick a flight and enter your check-in baggage weight to see the total trip cost.
3. Enter your budget and primary focus to get ranked flight recommendations.

Each flight gets a score from 0 to 100 based on price, baggage allowance, duration and number of stops, weighted by your chosen focus.

## Sample Input

```
Enter source city: delhi
Enter destination city: mumbai
Enter travel date (YYYY-MM-DD): 2026-12-25
Enter number of passengers: 2
Select flight number (1-5): 1
Check-in baggage weight per person in kg: 20
Your budget in ₹: 30000
Primary focus (1-4): 1
```

## Customising

- Edit the `FLIGHTS` list to add or change flights.
- Edit `PREFERENCES` to change how much price, baggage, speed and stops matter.

## Note

Flight data is sample data stored in the code. This project does not connect to any real airline service.
