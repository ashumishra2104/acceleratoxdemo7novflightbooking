import uuid

class BookingSession:
    def __init__(self):
        self.booking_id = str(uuid.uuid4())[:8].upper()
        self.step = 1
        self.search_params = {}
        self.selected_outbound = None
        self.selected_return = None
        self.passenger_details = []
        self.seat_selection = {"outbound": {}, "return": {}}
        self.addons = {"meals": [], "baggage": [], "insurance": False}
        self.contact_info = {}
        self.total_price = 0
        
    def set_search_params(self, params):
        self.search_params = params
        
    def select_flight(self, flight, leg="outbound"):
        if leg == "outbound":
            self.selected_outbound = flight
        else:
            self.selected_return = flight
            
    def update_passenger_details(self, details):
        self.passenger_details = details
        
    def update_contact_info(self, info):
        self.contact_info = info
        
    def select_seat(self, leg, passenger_idx, seat_id, price):
        if leg not in self.seat_selection:
            self.seat_selection[leg] = {}
        self.seat_selection[leg][passenger_idx] = {"seat": seat_id, "price": price}
        
    def next_step(self):
        self.step += 1
        
    def prev_step(self):
        if self.step > 1:
            self.step -= 1
            
    def reset(self):
        self.__init__()
