import rumps
import requests

url = "https://360.thormobile.net/thorcloud/api/productionpackets/GetBySystemID?ids=12A&ms=1779084023645"


class ThorApp(rumps.App):
    def __init__(self):
        super().__init__("Loading...")

        self.latest_data = {}

        # Menu items shown when clicked
        self.menu = [
            rumps.MenuItem("EnergyLevel: Loading..."),
            rumps.MenuItem("StrikeCount: Loading...")
        ]

        # Update every second
        self.timer = rumps.Timer(self.update_data, 1)
        self.timer.start()

    def update_data(self, _):
        try:
            response = requests.get(url, timeout=5)
            data = response.json()

            device = data["24-01-08-010"]
            self.latest_data = device

            # Update menubar title
            self.title = str(device["FriendlyAdvisoryLevel"])

            # Update menu items (shown on click)
            self.menu["EnergyLevel: Loading..."].title = (
                f'EnergyLevel: {device["EnergyLevel"]}'
            )

            self.menu["StrikeCount: Loading..."].title = (
                f'StrikeCount: {device["StrikeCount"]}'
            )

        except Exception as e:
            self.title = "Error"
            print(e)


if __name__ == "__main__":
    ThorApp().run()