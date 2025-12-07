import streamlit as st
from utils.pricing_engine import calculate_price
import time

def render_payment(session):
    st.markdown("### 💳 Payment & Confirmation")
    
    # Calculate Final Price
    # We need to re-calculate based on all selections
    
    # 1. Base Flight Price
    outbound_price = calculate_price(
        session.selected_outbound['base_price'],
        session.selected_outbound['departure_time'],
        session.selected_outbound['departure_time'], # Using dept time for time-of-day logic
        session.search_params['class'],
        session.search_params['passengers']
    )
    
    return_price = calculate_price(
        session.selected_return['base_price'],
        session.selected_return['departure_time'],
        session.selected_return['departure_time'],
        session.search_params['class'],
        session.search_params['passengers']
    )
    
    flight_total = outbound_price['grand_total'] + return_price['grand_total']
    
    # 2. Seat Selection Costs
    seat_total = 0
    for leg in ['outbound', 'return']:
        for pid, sel in session.seat_selection.get(leg, {}).items():
            seat_total += sel['price']
            
    # 3. Add-ons
    addon_total = 0
    if session.addons.get('baggage'): addon_total += 1000
    if session.addons.get('meal'): addon_total += 350
    
    grand_total = flight_total + seat_total + addon_total
    
    c1, c2 = st.columns([2, 1])
    
    with c1:
        st.markdown("#### Payment Method")
        method = st.radio("Select Payment Method", ["Credit/Debit Card", "UPI", "Net Banking"])
        
        if method == "Credit/Debit Card":
            c_cc1, c_cc2 = st.columns(2)
            with c_cc1:
                st.text_input("Card Number", placeholder="0000 0000 0000 0000")
            with c_cc2:
                st.text_input("Name on Card")
            c_cc3, c_cc4 = st.columns(2)
            with c_cc3:
                st.text_input("Expiry", placeholder="MM/YY")
            with c_cc4:
                st.text_input("CVV", type="password")
                
        elif method == "UPI":
            st.text_input("UPI ID", placeholder="user@upi")
            
        st.info("This is a mock payment gateway. No real money will be deducted.")
        
    with c2:
        st.markdown("#### Price Breakdown")
        st.markdown(f"""
        <div style="background-color: white; padding: 15px; border-radius: 8px; border: 1px solid #ddd;">
            <div class="flex-between"><span>Flight Fare</span> <span>₹{flight_total:,}</span></div>
            <div class="flex-between"><span>Seat Charges</span> <span>₹{seat_total:,}</span></div>
            <div class="flex-between"><span>Add-ons</span> <span>₹{addon_total:,}</span></div>
            <hr>
            <div class="flex-between text-bold" style="font-size: 18px;"><span>Total</span> <span>₹{grand_total:,}</span></div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        if st.button(f"Pay ₹{grand_total:,}", type="primary", use_container_width=True):
            with st.spinner("Processing Payment..."):
                time.sleep(2) # Simulate delay
                
            st.balloons()
            st.success("Booking Confirmed!")
            st.markdown(f"""
            <div style="text-align: center; padding: 20px; background-color: #e3fcef; border-radius: 10px; border: 2px solid #36b37e;">
                <h2>✅ Booking Successful</h2>
                <p>Your PNR is: <strong>{session.booking_id}</strong></p>
                <p>A confirmation email has been sent to <strong>{session.contact_info.get('email')}</strong></p>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button("Book Another Flight"):
                session.reset()
                st.rerun()
