import arcade

SCREEN_WIDTH = 1600
SCREEN_HEIGHT = 1200
SCREEN_TITLE = "Mouse Tracking Example"

class Testing(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        arcade.set_background_color(arcade.color.BLACK)
        
        self.mouse_x = width // 2
        self.mouse_y = height // 2

    def on_mouse_motion(self, x, y, dx, dy):
        self.mouse_x = x
        self.mouse_y = y

    def on_draw(self):
        self.clear()
        
        arcade.draw_point(self.mouse_x, self.mouse_y, arcade.color.WHITE, 15)
        
        arcade.draw_circle_outline(self.mouse_x, self.mouse_y, 20, arcade.color.RED, 2)

def main():
    window = Testing(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    arcade.run()

if __name__ == "__main__":
    main()
