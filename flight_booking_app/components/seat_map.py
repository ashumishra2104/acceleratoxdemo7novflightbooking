import streamlit as st

def render_seat_grid(rows, cols, occupied_seats, selected_seat, on_select):
    """
    Renders a grid of seats.
    rows: int, number of rows
    cols: list of col labels, e.g. ['A', 'B', 'C', '', 'D', 'E', 'F'] (empty string for aisle)
    """
    
    st.markdown("""
    <style>
    .seat {
        width: 40px;
        height: 40px;
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 5px auto;
        cursor: pointer;
        font-size: 12px;
        font-weight: bold;
        transition: all 0.2s;
    }
    .seat-available { background-color: #e0e0e0; color: #333; border: 1px solid #ccc; }
    .seat-available:hover { background-color: #b3d4fc; }
    .seat-selected { background-color: #0052cc; color: white; border: 1px solid #0052cc; }
    .seat-occupied { background-color: #ff5630; color: white; opacity: 0.5; cursor: not-allowed; }
    .seat-aisle { width: 20px; }
    .seat-premium { border: 2px solid #ffb700; }
    </style>
    """, unsafe_allow_html=True)
    
    for r in range(1, rows + 1):
        c_cols = st.columns(len(cols))
        for i, col_label in enumerate(cols):
            with c_cols[i]:
                if col_label == "":
                    st.markdown("<div class='seat-aisle'></div>", unsafe_allow_html=True)
                    continue
                
                seat_id = f"{r}{col_label}"
                status = "available"
                if seat_id in occupied_seats:
                    status = "occupied"
                elif seat_id == selected_seat:
                    status = "selected"
                
                # Pricing logic for visual cue
                is_premium = r <= 3 or r == 12 or r == 13 # Front rows or Exit rows
                premium_class = "seat-premium" if is_premium else ""
                
                # We use a button for interaction, styled to look like a seat
                # Note: Streamlit buttons are full width, so we rely on columns to size them
                # To make it look like a custom seat map, we might need to use pure HTML/JS, 
                # but for Streamlit pure python, we use buttons.
                
                # Better approach for Streamlit: Use buttons with keys.
                # To style them, we can't easily inject classes into st.button.
                # So we stick to standard buttons but arrange them in a grid.
                
                btn_type = "primary" if status == "selected" else "secondary"
                disabled = status == "occupied"
                
                if st.button(f"{seat_id}", key=f"seat_{seat_id}", type=btn_type, disabled=disabled):
                    on_select(seat_id, is_premium)

def render_seat_map(session):
    st.markdown("### 💺 Select Seats")
    
    # Passengers who need seats (exclude infants)
    passengers = [p for p in session.passenger_details if p["type"] != "Infant"]
    
    if not passengers:
        st.info("No seat selection required for infants.")
        if st.button("Continue to Payment"):
            session.next_step()
            st.rerun()
        return

    # Tabs for Outbound / Return
    tabs = st.tabs(["Outbound Flight", "Return Flight"])
    
    legs = [("outbound", tabs[0]), ("return", tabs[1])]
    
    for leg_name, tab in legs:
        with tab:
            c1, c2 = st.columns([1, 2])
            
            # Passenger Selector
            with c1:
                st.markdown("#### Passengers")
                selected_pax_idx = st.radio(
                    "Select Passenger to assign seat:",
                    options=[i for i in range(len(passengers))],
                    format_func=lambda i: f"{passengers[i]['name']} ({passengers[i]['type']})",
                    key=f"pax_select_{leg_name}"
                )
                
                current_pax = passengers[selected_pax_idx]
                
                # Show current selection
                current_selection = session.seat_selection.get(leg_name, {}).get(selected_pax_idx, {})
                if current_selection:
                    st.success(f"Seat Selected: {current_selection['seat']}")
                    st.caption(f"Price: ₹{current_selection['price']}")
                else:
                    st.warning("No seat selected")
                    
                st.info("""
                **Legend:**
                ⬜ Regular (Free)
                🟨 Premium (+₹300-500)
                🟦 Selected
                🟥 Occupied
                """)

            # Seat Map
            with c2:
                st.markdown("#### Aircraft Map (Front ⬆️)")
                
                # Mock occupied seats
                occupied = ["1A", "2C", "5D", "10F"] 
                
                # Callback for selection
                def on_seat_click(seat_id, is_premium):
                    price = 0
                    if is_premium:
                        price = 500 # Simplified premium price
                    session.select_seat(leg_name, selected_pax_idx, seat_id, price)
                    # Rerun to update UI
                    # st.rerun() # Can't rerun inside callback easily in this structure without session state trigger
                
                # We need to handle the click in the main flow because st.button returns bool immediately
                # Re-implementing grid loop with direct logic
                
                rows = 20
                cols = ['A', 'B', 'C', '', 'D', 'E', 'F']
                
                for r in range(1, rows + 1):
                    c_cols = st.columns(len(cols))
                    for i, col_label in enumerate(cols):
                        with c_cols[i]:
                            if col_label == "":
                                st.write("") # Aisle
                                continue
                            
                            seat_id = f"{r}{col_label}"
                            is_occupied = seat_id in occupied
                            
                            # Check if selected by ANY passenger
                            is_selected_by_current = current_selection.get('seat') == seat_id
                            is_selected_by_other = False
                            for pid, sel in session.seat_selection.get(leg_name, {}).items():
                                if pid != selected_pax_idx and sel['seat'] == seat_id:
                                    is_selected_by_other = True
                                    break
                            
                            disabled = is_occupied or is_selected_by_other
                            btn_type = "primary" if is_selected_by_current else "secondary"
                            
                            # Premium logic
                            is_premium = r <= 3 or r == 12 or r == 13
                            label = f"{seat_id}{'★' if is_premium else ''}"
                            
                            if st.button(label, key=f"btn_{leg_name}_{seat_id}", type=btn_type, disabled=disabled):
                                price = 500 if is_premium else 0
                                session.select_seat(leg_name, selected_pax_idx, seat_id, price)
                                st.rerun()

    st.markdown("---")
    
    # Add-ons Section (Simplified)
    st.markdown("### 🎒 Add-ons")
    with st.expander("Baggage & Meals"):
        c1, c2 = st.columns(2)
        with c1:
            st.checkbox("Add Extra Baggage (5kg) - ₹1000", key="addon_baggage")
        with c2:
            st.checkbox("Add In-flight Meal - ₹350", key="addon_meal")

    if st.button("Continue to Payment", type="primary", use_container_width=True):
        # Save addons
        session.addons["baggage"] = st.session_state.get("addon_baggage", False)
        session.addons["meal"] = st.session_state.get("addon_meal", False)
        session.next_step()
        st.rerun()
