import rumps
import requests

url = "https://360.thormobile.net/thorcloud/api/productionpackets/GetBySystemID?ids=12A&ms=1779084023645"

class AdvisoryApp(rumps.App):
    def __init__(self):
        super().__init__("Loading...")
        self.update_status()

    def update_status(self, _=None):
        try:
            response = requests.get(url)
            data = response.json()
            self.title = str(data["24-01-08-010"]["EnergyLevel"])
            print(response.json)
        except Exception:
            self.title = "Error"

if __name__ == "__main__":
    AdvisoryApp().run()