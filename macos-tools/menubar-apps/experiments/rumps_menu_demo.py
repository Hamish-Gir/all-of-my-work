import rumps

class test(rumps.App):
    def __init__(self):
        super(test, self).__init__("test")
        self.menu = ["eg1", "eg2", "eg3"]

    @rumps.clicked("eg1")
    def prefs(self, _):
        rumps.alert("example notif")

    @rumps.clicked("eg2")
    def onoff(self, sender):
        sender.state = not sender.state

    @rumps.clicked("eg3")
    def sayhi(self, _):
        rumps.notification("example title", "example subtitle", "example button")

if __name__ == "__main__":
    test().run()
