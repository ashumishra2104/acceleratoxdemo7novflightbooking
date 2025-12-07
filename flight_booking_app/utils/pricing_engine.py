from datetime import datetime

def calculate_price(base_price, departure_date, departure_time, travel_class, passengers):
    """
    Calculates the final price based on various dynamic factors.
    """
    
    # 1. Advance Booking Discount/Surcharge
    # Ensure departure_date is a date object
    if isinstance(departure_date, datetime):
        check_date = departure_date.date()
    else:
        check_date = departure_date
        
    days_to_flight = (check_date - datetime.now().date()).days
    advance_multiplier = 1.0
    
    if days_to_flight >= 30:
        advance_multiplier = 0.8  # -20%
    elif 15 <= days_to_flight < 30:
        advance_multiplier = 0.9  # -10%
    elif 7 <= days_to_flight < 15:
        advance_multiplier = 1.0  # 0%
    else:
        advance_multiplier = 1.25 # +25%
        
    # 2. Day of Week Surcharge (Weekend = Sat, Sun)
    weekend_multiplier = 1.0
    if departure_date.weekday() >= 5: # 5=Sat, 6=Sun
        weekend_multiplier = 1.2 # +20%
        
    # 3. Time of Day Surcharge
    hour = departure_time.hour
    time_multiplier = 1.0
    if 6 <= hour < 8: # Early Morning
        time_multiplier = 1.15
    elif 8 <= hour < 12: # Morning
        time_multiplier = 1.10
    elif 16 <= hour < 20: # Evening
        time_multiplier = 1.15
    elif 20 <= hour or hour < 6: # Night
        time_multiplier = 0.90
        
    # 4. Class Multiplier
    class_multipliers = {
        "Economy": 1.0,
        "Premium Economy": 1.5,
        "Business": 2.5
    }
    class_multiplier = class_multipliers.get(travel_class, 1.0)
    
    # Calculate Adjusted Base Fare per person
    adjusted_base_fare = base_price * advance_multiplier * weekend_multiplier * time_multiplier * class_multiplier
    
    # 5. Additional Charges (Per Ticket/Passenger)
    # GST 5%
    gst = adjusted_base_fare * 0.05
    
    # Fixed fees
    convenience_fee = 200
    passenger_service_fee = 150
    fuel_surcharge = 500
    
    total_per_passenger = adjusted_base_fare + gst + convenience_fee + passenger_service_fee + fuel_surcharge
    
    # Total for all passengers
    total_passengers = passengers["Adults"] + passengers["Children"] # Infants usually flat fee or %
    # Simplified: Infants charged 10% of base fare, no extra seat fees
    infant_fee = (base_price * 0.10) * passengers["Infants"]
    
    grand_total = (total_per_passenger * total_passengers) + infant_fee
    
    return {
        "base_fare": base_price,
        "adjusted_fare": round(adjusted_base_fare),
        "gst": round(gst),
        "fees": convenience_fee + passenger_service_fee + fuel_surcharge,
        "total_per_adult": round(total_per_passenger),
        "infant_fee": round(infant_fee),
        "grand_total": round(grand_total),
        "breakdown": {
            "advance_factor": advance_multiplier,
            "weekend_factor": weekend_multiplier,
            "time_factor": time_multiplier,
            "class_factor": class_multiplier
        }
    }
