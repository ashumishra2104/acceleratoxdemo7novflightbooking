import streamlit as st
from datetime import datetime, timedelta

def render_passenger_form(session):
    st.markdown("### 👤 Passenger Details")
    
    with st.form("passenger_form"):
        passengers = session.search_params["passengers"]
        passenger_data = []
        
        # Contact Info
        st.markdown("#### Contact Information")
        c1, c2 = st.columns(2)
        with c1:
            email = st.text_input("Email Address", placeholder="john@example.com")
        with c2:
            phone = st.text_input("Phone Number", placeholder="+91 9876543210")
            
        st.markdown("---")
        
        # Adults
        for i in range(passengers["Adults"]):
            st.markdown(f"**Adult {i+1}**")
            c1, c2, c3 = st.columns([3, 1, 2])
            with c1:
                name = st.text_input(f"Full Name", key=f"adult_name_{i}")
            with c2:
                gender = st.selectbox("Gender", ["Male", "Female", "Other"], key=f"adult_gender_{i}")
            with c3:
                # Adult must be 12+
                max_dob = datetime.now().date() - timedelta(days=365*12)
                dob = st.date_input("Date of Birth", max_value=max_dob, value=max_dob, key=f"adult_dob_{i}")
            
            passenger_data.append({
                "type": "Adult",
                "index": i,
                "name": name,
                "gender": gender,
                "dob": dob
            })
            st.markdown("")
            
        # Children
        for i in range(passengers["Children"]):
            st.markdown(f"**Child {i+1}**")
            c1, c2, c3 = st.columns([3, 1, 2])
            with c1:
                name = st.text_input(f"Full Name", key=f"child_name_{i}")
            with c2:
                gender = st.selectbox("Gender", ["Male", "Female", "Other"], key=f"child_gender_{i}")
            with c3:
                # Child 2-11
                max_dob = datetime.now().date() - timedelta(days=365*2)
                min_dob = datetime.now().date() - timedelta(days=365*12)
                dob = st.date_input("Date of Birth", min_value=min_dob, max_value=max_dob, value=max_dob, key=f"child_dob_{i}")
                
            passenger_data.append({
                "type": "Child",
                "index": i,
                "name": name,
                "gender": gender,
                "dob": dob
            })
            st.markdown("")
            
        # Infants
        for i in range(passengers["Infants"]):
            st.markdown(f"**Infant {i+1}**")
            c1, c2, c3 = st.columns([3, 1, 2])
            with c1:
                name = st.text_input(f"Full Name", key=f"infant_name_{i}")
            with c2:
                gender = st.selectbox("Gender", ["Male", "Female", "Other"], key=f"infant_gender_{i}")
            with c3:
                # Infant < 2
                max_dob = datetime.now().date()
                min_dob = datetime.now().date() - timedelta(days=365*2)
                dob = st.date_input("Date of Birth", min_value=min_dob, max_value=max_dob, value=max_dob, key=f"infant_dob_{i}")
                
            passenger_data.append({
                "type": "Infant",
                "index": i,
                "name": name,
                "gender": gender,
                "dob": dob
            })
            st.markdown("")
            
        submitted = st.form_submit_button("Continue to Seats", type="primary")
        
        if submitted:
            # Basic Validation
            if not email or not phone:
                st.error("Please fill in contact information.")
            elif any(not p["name"] for p in passenger_data):
                st.error("Please fill in all passenger names.")
            else:
                session.update_contact_info({"email": email, "phone": phone})
                session.update_passenger_details(passenger_data)
                session.next_step()
                st.rerun()
