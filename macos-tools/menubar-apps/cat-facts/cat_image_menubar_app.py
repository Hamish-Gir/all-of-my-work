import requests
import rumps
import tempfile

url = "https://catfact.ninja/fact?max_length=25"
url2 = "https://cataas.com/cat"


class Test(rumps.App):
    def __init__(self):
        super().__init__(":3")

        self.cat_image_item = rumps.MenuItem(
            "",
            dimensions=(256, 256)  # custom size
        )

        self.menu = [self.cat_image_item]

        self.cat()
        self.update_cat_image()

        self.timer = rumps.Timer(self.refresh, 30)
        self.timer.start()

    def refresh(self, _):
        self.cat()
        self.update_cat_image()

    def cat(self, _=None):
        try:
            response = requests.get(url)
            data = response.json()
            self.title = data["fact"]
        except Exception:
            self.title = "Error"

    def update_cat_image(self):
        try:
            response = requests.get(url2)
            response.raise_for_status()

            temp_file = tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".jpg"
            )
            temp_file.write(response.content)
            temp_file.close()

            self.cat_image_item.icon = temp_file.name

        except Exception as e:
            print(f"Image error: {e}")


if __name__ == "__main__":
    Test().run()