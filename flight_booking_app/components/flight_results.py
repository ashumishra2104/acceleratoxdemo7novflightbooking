import streamlit as st
from utils.flight_data import generate_flights
from utils.pricing_engine import calculate_price

def render_flight_card(flight, is_selected, on_select):
    """Helper to render a single flight card."""
    card_style = "border: 2px solid #0052cc;" if is_selected else ""
    btn_label = "Selected" if is_selected else "Select"
    btn_type = "primary" if is_selected else "secondary"
    
    st.markdown(f"""
    <div class="flight-card" style="{card_style}">
        <div class="flex-between">
            <div style="display: flex; align-items: center; gap: 10px;">
                <div style="font-size: 24px;">{flight['logo']}</div>
                <div>
                    <div class="text-bold">{flight['airline']}</div>
                    <div style="font-size: 12px; color: #666;">{flight['flight_number']}</div>
                </div>
            </div>
            <div style="text-align: center;">
                <div class="text-bold" style="font-size: 18px;">{flight['departure_time'].strftime('%H:%M')}</div>
                <div style="font-size: 12px; color: #666;">{flight['departure_city']}</div>
            </div>
            <div style="text-align: center; color: #666; font-size: 12px;">
                <div>{flight['duration']}</div>
                <div>{'⎯'*10}</div>
                <div>{flight['stops']} stop(s)</div>
            </div>
            <div style="text-align: center;">
                <div class="text-bold" style="font-size: 18px;">{flight['arrival_time'].strftime('%H:%M')}</div>
                <div style="font-size: 12px; color: #666;">{flight['arrival_city']}</div>
            </div>
            <div style="text-align: right;">
                <div class="text-bold" style="font-size: 20px; color: #0052cc;">₹{flight['base_price']:,}</div>
                <div style="font-size: 12px; color: #666;">per adult</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Streamlit button needs to be outside the HTML block to work
    if st.button(btn_label, key=f"btn_{flight['id']}", type=btn_type, use_container_width=True):
        on_select(flight)

def render_flight_results(session):
    st.markdown("### ✈️ Select Flights")
    
    # Generate flights if not already done (or simple caching)
    if "available_outbound" not in st.session_state:
        st.session_state.available_outbound = generate_flights(
            session.search_params["from"], 
            session.search_params["to"], 
            session.search_params["dept_date"]
        )
        st.session_state.available_return = generate_flights(
            session.search_params["to"], 
            session.search_params["from"], 
            session.search_params["ret_date"]
        )
    
    outbound_flights = st.session_state.available_outbound
    return_flights = st.session_state.available_return
    
    tab1, tab2 = st.tabs(["Outbound: HYD → GOA", "Return: GOA → HYD"])
    
    # Outbound Tab
    with tab1:
        st.caption(f"Date: {session.search_params['dept_date'].strftime('%d %b %Y')}")
        for flight in outbound_flights:
            is_selected = session.selected_outbound and session.selected_outbound['id'] == flight['id']
            render_flight_card(flight, is_selected, lambda f: session.select_flight(f, "outbound"))
            
    # Return Tab
    with tab2:
        st.caption(f"Date: {session.search_params['ret_date'].strftime('%d %b %Y')}")
        for flight in return_flights:
            is_selected = session.selected_return and session.selected_return['id'] == flight['id']
            render_flight_card(flight, is_selected, lambda f: session.select_flight(f, "return"))
            
    st.markdown("---")
    
    # Summary & Continue
    c1, c2 = st.columns([3, 1])
    with c1:
        if session.selected_outbound and session.selected_return:
            total_base = session.selected_outbound['base_price'] + session.selected_return['base_price']
            st.success(f"Selected: {session.selected_outbound['flight_number']} + {session.selected_return['flight_number']}")
        else:
            st.warning("Please select both outbound and return flights.")
            
    with c2:
        if st.button("Continue to Passengers", disabled=not(session.selected_outbound and session.selected_return), type="primary"):
            # Calculate initial pricing context
            # (Real pricing happens at payment, but good to have context)
            session.next_step()
            st.rerun()
