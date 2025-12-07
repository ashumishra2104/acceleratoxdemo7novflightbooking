from datetime import datetime
import sys
import os

# Add project root to path
sys.path.append(os.getcwd())

from flight_booking_app.utils.pricing_engine import calculate_price

def test_pricing():
    print("Testing calculate_price with datetime object as date...")
    
    # Mock data
    base_price = 3500
    dept_time = datetime.now() # datetime object
    dept_date = dept_time # passing datetime as date (simulating the bug condition)
    travel_class = "Economy"
    passengers = {"Adults": 1, "Children": 0, "Infants": 0}

    try:
        price = calculate_price(base_price, dept_date, dept_time, travel_class, passengers)
        print("✅ Success! Price calculated:", price['grand_total'])
    except Exception as e:
        print("❌ Error:", e)
        raise e

if __name__ == "__main__":
    test_pricing()
