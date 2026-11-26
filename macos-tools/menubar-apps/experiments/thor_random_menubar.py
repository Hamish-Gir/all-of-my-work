import random
import rumps
import requests

url = "https://360.thormobile.net/thorcloud/api/productionpackets/GetBySystemID?ids=12A&ms=1779084023645"


class RandomNumberApp(rumps.App):
    def __init__(self):
        super().__init__("Random: 0")

        # Timer that fires every 1 second
        self.timer = rumps.Timer(self.update_random_number, 1)
        self.timer.start()

    def update_random_number(self, _):
        response = requests.get(url)
        data = response.json()
        self.title = f"{data["24-01-08-010"]["FriendlyAdvisoryLevel"]}"


if __name__ == "__main__":
    RandomNumberApp().run()