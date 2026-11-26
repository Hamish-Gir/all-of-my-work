# f this s im moving to godot

import arcade
from pathlib import Path
from collections import deque
import math
import random

# --- Constants ---
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "buttass snake"


class MyGame(arcade.Window):
    """Main application class."""

    def __init__(self, width, height, title):
        super().__init__(width, height, title)

        # Create the list to hold player sprites
        self.player_list = arcade.SpriteList()

        # Load the sprite image
        self.player_sprite = arcade.Sprite(str(Path(__file__).resolve().parent / "snake_sprite.png"), scale=1)

        # Set the initial position
        self.player_sprite.center_x = SCREEN_WIDTH / 2
        self.player_sprite.center_y = SCREEN_HEIGHT / 2

        # Add it to the sprite list
        self.player_list.append(self.player_sprite)

        # Set background color
        self.background_color = arcade.color.BLACK

        # Movement speed tracking variables
        self.change_x = 0
        self.change_y = 0

        # the trail, el snakeo
        self.trail_max_length = 1
        self.trail_positions = deque(maxlen=self.trail_max_length)
        self.trail_spacing = 16

        # foods
        self.food_list = arcade.SpriteList()
        self.food_sprite = arcade.SpriteSolidColor(16, 16, arcade.color.RED)
        self.spawn_food()
        self.food_list.append(self.food_sprite)
        
## -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- ##

    def on_draw(self):
        """Render the screen."""
        self.clear()

        # Render trail positions using the player sprite
        for pos in self.trail_positions:
            self.player_sprite.center_x = pos[0]
            self.player_sprite.center_y = pos[1]
            self.player_list.draw()

        self.food_list.draw()

## -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- ##

    def spawn_food(self):
        """Place food at a random grid-aligned position."""
        # Align with the 16-pixel grid system used by the mouse/trail
        self.food_sprite.center_x = random.randrange(32, SCREEN_WIDTH - 32, 16)
        self.food_sprite.center_y = random.randrange(32, SCREEN_HEIGHT - 32, 16)

## -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- ##

    def on_update(self, delta_time):
        """Movement and game logic."""
        
        # Update sprite position directly
        self.player_sprite.center_x += self.change_x
        self.player_sprite.center_y += self.change_y
        trail_list = list(self.trail_positions)
        # collision
        if (self.player_sprite.center_x, self.player_sprite.center_y) in trail_list[:-1]:
            self.close()

        # Check if the player is colliding with any food sprites
        foods_hit = arcade.check_for_collision_with_list(self.player_sprite, self.food_list)
        if foods_hit:
            self.trail_max_length += 1
            self.trail_positions = deque(self.trail_positions, maxlen=self.trail_max_length)
            self.spawn_food() # Move the food to a new spot, duh, why did i even comment that

        # Screen boundary checks
        if self.player_sprite.center_x < 20:
            self.player_sprite.center_x = 20
        if self.player_sprite.center_x > SCREEN_WIDTH - 20:
            self.player_sprite.center_x = SCREEN_WIDTH - 20
        if self.player_sprite.center_y < 20:
            self.player_sprite.center_y = 20
        if self.player_sprite.center_y > SCREEN_HEIGHT - 20:
            self.player_sprite.center_y = SCREEN_HEIGHT - 20

        # collision
        current_pos = (self.player_sprite.center_x, self.player_sprite.center_y)
        
        # if the trail is completely empty, add the first point immediately
        if not self.trail_positions:
            self.trail_positions.append(current_pos)
        else:
            last_pos = self.trail_positions[-1]
            distance = math.dist(current_pos, last_pos)
            if distance >= self.trail_spacing:
                self.trail_positions.append(current_pos)

## -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- ##

    def on_mouse_motion(self, x: float, y: float, dx: float, dy: float):
        # Called every time the mouse moves
        self.mouse_x = x
        self.mouse_y = y
        self.player_sprite.center_x = math.floor(x/16) * 16
        self.player_sprite.center_y = math.floor(y/16) * 16

## -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- ##



## -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- ##

def main():
    """Main function"""
    game = MyGame(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    arcade.run()


if __name__ == "__main__":
    main()