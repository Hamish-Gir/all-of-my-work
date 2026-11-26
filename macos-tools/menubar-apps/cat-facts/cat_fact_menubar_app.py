import requests
import rumps
import random
import threading
from PyObjCTools import AppHelper  # Standard helper bundled with PyObjC

URL_FACT = "https://catfact.ninja/fact?max_length=80"
URL_BREED = "https://catfact.ninja/breeds?limit=99"

class CatApp(rumps.App):
    def __init__(self):
        super().__init__(":3")
        
        self.refresh_btn = rumps.MenuItem("refresh :3", callback=self.fetch_data)
        self.fact_display = rumps.MenuItem("Fact: Loading...")
        self.breed_display = rumps.MenuItem("Breed: Loading...")
        
        self.menu = [
            self.refresh_btn,
            None, 
            self.fact_display,
            self.breed_display
        ]
        
        self.fetch_data(None)

    def fetch_data(self, _):
        # Indicate loading state on the main thread safely
        self.title = "..." 
        threading.Thread(target=self._get_cat_data).start()

    def _get_cat_data(self):
        """BACKGROUND THREAD: Web scraping / API calls only."""
        try:
            resp_fact = requests.get(URL_FACT, timeout=5).json()
            resp_breed = requests.get(URL_BREED, timeout=5).json()

            fact = resp_fact.get("fact", "No fact found.")
            breeds = resp_breed.get("data", [])
            
            if breeds:
                rand_index = random.randint(0, len(breeds) - 1)
                breed = breeds[rand_index].get("breed", "Unknown Breed")
            else:
                breed = "No breed found."

            # package data up and ship it back to the main thread!
            data_payload = {"fact": fact, "breed": breed, "error": False}
            
        except Exception as e:
            print(f"Error: {e}")
            data_payload = {"fact": "Network error.", "breed": "Could not connect.", "error": True}

        # AppHelper.callAfter schedules this function to execute safely inside the main macOS event loop
        AppHelper.callAfter(self._update_ui_main_thread, data_payload)

    def _update_ui_main_thread(self, payload):
        """MAIN THREAD: Safe to touch rumps/AppKit objects here."""
        self.fact_display.title = f"Fact: {payload['fact']}"
        self.breed_display.title = f"Breed: {payload['breed']}"
        
        if payload["error"]:
            self.title = "error."
        else:
            self.title = ":3"

if __name__ == "__main__":
    CatApp().run()