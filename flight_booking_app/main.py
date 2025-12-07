import streamlit as st
import os
from utils.booking_manager import BookingSession

# Page Config
st.set_page_config(
    page_title="SkyConnect - Flight Booking",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Load CSS
def load_css():
    with open("flight_booking_app/styles/main.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# Initialize Session State
if "booking_session" not in st.session_state:
    st.session_state.booking_session = BookingSession()

session = st.session_state.booking_session

# Header
st.markdown("""
    <div style='text-align: center; padding: 20px 0;'>
        <h1 style='color: #0052cc;'>✈️ SkyConnect</h1>
        <p>Your premium gateway to the skies</p>
    </div>
""", unsafe_allow_html=True)

# Progress Bar
steps = ["Search", "Flights", "Passengers", "Seats", "Payment"]
current_step = session.step

col1, col2, col3, col4, col5 = st.columns(5)
cols = [col1, col2, col3, col4, col5]

for i, (col, step_name) in enumerate(zip(cols, steps)):
    step_num = i + 1
    status_class = "step-active" if step_num == current_step else "step-completed" if step_num < current_step else ""
    
    with col:
        st.markdown(f"""
            <div class='step-item {status_class}'>
                <div class='step-circle'>{step_num}</div>
                <div>{step_name}</div>
            </div>
        """, unsafe_allow_html=True)

st.markdown("---")

# Navigation Logic
if session.step == 1:
    from components.search import render_search
    render_search(session)

elif session.step == 2:
    from components.flight_results import render_flight_results
    render_flight_results(session)

elif session.step == 3:
    from components.passenger_form import render_passenger_form
    render_passenger_form(session)

elif session.step == 4:
    from components.seat_map import render_seat_map
    render_seat_map(session)

elif session.step == 5:
    from components.payment import render_payment
    render_payment(session)

# Debug Info (Optional, remove in prod)
# with st.expander("Debug Session State"):
#     st.write(session.__dict__)
