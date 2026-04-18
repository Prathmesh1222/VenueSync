import os
import json
import threading
import time
import random
try:
    from supabase import create_client, Client
except ImportError:
    create_client = None

class VenueState:
    def __init__(self):
        self.local_data = self._load_local_data()
        self.supabase = None
        
        url = os.environ.get("SUPABASE_URL")
        key = os.environ.get("SUPABASE_KEY")
        if url and key and create_client:
            try:
                self.supabase = create_client(url, key)
                print("VenueSync: Supabase connected successfully.")
            except Exception as e:
                print(f"VenueSync: Supabase init failed: {e}. Falling back to Local IoT Simulator.")
                self._start_local_simulator()
        else:
            print("VenueSync: No Supabase API keys found (SUPABASE_URL, SUPABASE_KEY). Using Local IoT Simulator background thread.")
            self._start_local_simulator()

    def _load_local_data(self):
        data_path = os.path.join(os.path.dirname(__file__), 'venue_data.json')
        try:
            with open(data_path, 'r') as f:
                return json.load(f)
        except Exception:
            return {"gates": [], "facilities": []}

    def _start_local_simulator(self):
        def simulate_iot():
            densities = ["Low", "Medium", "High"]
            while True:
                time.sleep(30)
                # Randomly fluctuate metrics to simulate IoT gates/sensors
                if 'gates' in self.local_data:
                    for gate in self.local_data['gates']:
                        gate['crowd_density'] = random.choice(densities)
                        gate['estimated_wait_time_minutes'] = random.randint(1, 20)
                if 'facilities' in self.local_data:
                    for facility in self.local_data['facilities']:
                        facility['crowd_density'] = random.choice(densities)
        
        t = threading.Thread(target=simulate_iot, daemon=True)
        t.start()

    def get_state(self):
        if self.supabase:
            # In a full deployment, this queries Supabase:
            # return self.supabase.table('venue_sensors').select("*").execute().data
            pass
            
        return self.local_data

venue_state_manager = VenueState()

def get_live_venue_data():
    return venue_state_manager.get_state()
