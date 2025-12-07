import streamlit as st
from datetime import datetime, timedelta

def render_search(session):
    st.markdown("### 🔍 Search Flights")
    
    with st.container():
        st.markdown('<div class="flight-card">', unsafe_allow_html=True)
        
        # Route (Fixed as per requirements)
        c1, c2 = st.columns(2)
        with c1:
            st.text_input("From", value="Hyderabad (HYD)", disabled=True)
        with c2:
            st.text_input("To", value="Goa (GOI)", disabled=True)
            
        # Dates
        c3, c4 = st.columns(2)
        today = datetime.now().date()
        with c3:
            dept_date = st.date_input("Departure", min_value=today, value=today + timedelta(days=1))
        with c4:
            ret_date = st.date_input("Return", min_value=dept_date, value=dept_date + timedelta(days=2))
            
        # Passengers & Class
        c5, c6, c7, c8 = st.columns(4)
        with c5:
            adults = st.number_input("Adults (12+)", min_value=1, max_value=9, value=1)
        with c6:
            children = st.number_input("Children (2-11)", min_value=0, max_value=9, value=0)
        with c7:
            infants = st.number_input("Infants (<2)", min_value=0, max_value=9, value=0)
        with c8:
            travel_class = st.selectbox("Class", ["Economy", "Premium Economy", "Business"])
            
        st.markdown("<br>", unsafe_allow_html=True)
        
        if st.button("Search Flights", use_container_width=True):
            # Save search params to session
            params = {
                "from": "HYD",
                "to": "GOI",
                "dept_date": dept_date,
                "ret_date": ret_date,
                "passengers": {
                    "Adults": adults,
                    "Children": children,
                    "Infants": infants
                },
                "class": travel_class
            }
            session.set_search_params(params)
            session.next_step()
            st.rerun()
            
        st.markdown('</div>', unsafe_allow_html=True)
