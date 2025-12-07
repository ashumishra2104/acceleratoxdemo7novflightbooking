import random
from datetime import datetime, timedelta

AIRLINES = [
    {"name": "IndiGo", "code": "6E", "logo": "✈️"},
    {"name": "Air India", "code": "AI", "logo": "🦅"},
    {"name": "SpiceJet", "code": "SG", "logo": "🌶️"},
    {"name": "Vistara", "code": "UK", "logo": "🟣"},
    {"name": "AirAsia", "code": "I5", "logo": "🔴"},
]

def generate_flights(from_city, to_city, date, num_flights=15):
    """Generates a list of mock flights for a given route and date."""
    flights = []
    base_price_economy = 3500
    
    for _ in range(num_flights):
        airline = random.choice(AIRLINES)
        flight_num = f"{airline['code']}-{random.randint(100, 999)}"
        
        # Random departure time between 5 AM and 10 PM
        hour = random.randint(5, 22)
        minute = random.choice([0, 15, 30, 45])
        departure_time = datetime.combine(date, datetime.min.time()) + timedelta(hours=hour, minutes=minute)
        
        # Duration between 1h 15m and 3h (if stops)
        stops = random.choices([0, 1, 2], weights=[0.7, 0.2, 0.1])[0]
        duration_minutes = 75 if stops == 0 else random.randint(120, 300)
        arrival_time = departure_time + timedelta(minutes=duration_minutes)
        
        # Base price variation
        price_variance = random.randint(-500, 1000)
        price = base_price_economy + price_variance + (stops * -300) # Cheaper if stops? usually not, but let's say direct is premium
        if stops == 0:
            price += 500
            
        flights.append({
            "id": flight_num,
            "airline": airline["name"],
            "logo": airline["logo"],
            "flight_number": flight_num,
            "departure_city": from_city,
            "arrival_city": to_city,
            "departure_time": departure_time,
            "arrival_time": arrival_time,
            "duration": f"{duration_minutes // 60}h {duration_minutes % 60}m",
            "stops": stops,
            "base_price": price
        })
        
    # Sort by departure time
    flights.sort(key=lambda x: x["departure_time"])
    return flights
