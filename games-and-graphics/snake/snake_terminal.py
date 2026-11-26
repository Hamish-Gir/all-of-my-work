# this code is a complete mess
# have fun modding it if you dare
# trust me this was annoying to deal with
# #dontuseglobalskid

import pyautogui # you will have to run pip install pyautogui or pip3 install pyautogui --break-system-packages in the console
import time
import random
import sys
print("\033[H\033[2J\033[3J", end="")

global Running
Running = False
pyautogui.PAUSE = 0
mx, my = pyautogui.position()
sx, sy = pyautogui.size()
global width
global height
width = 10
height = 10
line = ""
fps = 240 # the framerate for it to run at
frametime = 1/ fps # the amount of time it takes between each frame, linked to framerate, shocker
score = 0
high = 0
amount_of_edibles = 3
amount_of_not_edibles = 1
hard = 0

def settings():
    global amount_of_edibles
    global amount_of_not_edibles
    global width
    global height
    global hard
    print("1: Game Width | 2: Game Height")
    print("3: food count | 4: wall count")
    print("5: impossible mode (experimental)")
    start = input("value: ")
    if start == "1":
        width = int(input("How wide should the game be?: "))
        menu()
    if start == "2":
            height = int(input("How tall should the game be?: "))
            menu()
    if start == "3":
            amount_of_edibles = int(input("how much food?: "))
            menu()
    if start == "4":
            amount_of_not_edibles = int(input("how many obsticles?: "))
            menu()
    if start == "5":
                hard = int(input("you sure (type 1 to confirm)?: "))
                menu()
    

def begin_game():
    ## -- start of really bad practice -- ##
    global Running
    global score
    global line
    global frametime
    ## -- end of really bad practice, seriously never global this much -- ##

    score = 0
    trail = [] # empty list for now, dont fill it, or do, im not your dad, it fills later anyway
    shades = ["[]", "██", "██", "██", "▓▓", "▓▓", "▓▓", "▓▓", "▒▒", "▒▒", "▒▒", "▒▒", "▒▒", "░░"] # the shades of white, duh

    num_objects = amount_of_edibles
    num_obstacles = amount_of_not_edibles

    all_positions = [(x, y) for x in range(0, width) for y in range(0, height)]
    objects = random.sample(all_positions, num_objects)
    remaining_positions = [pos for pos in all_positions if pos not in objects]
    obstacles = random.sample(remaining_positions, num_obstacles)

    length = 1
    print("\033[?25l", end="")

    try:
        while Running == True:
            mx, my = pyautogui.position()
            ## -- player positioning --##
            px = int((mx/sx) * width)
            px = min(width -1, px)
            py = int((my/sy) * height)
            py = min(height -1, py)
            ## -- ##
            if (px, py) in objects: # collision detection for the "apples"
                objects.remove((px, py))
                ## -- thanks gemini for this one -- ##
                all_positions = {(x, y) for x in range(width) for y in range(height)}
                occupied = set(objects) | set(trail) | set(obstacles)
                available_spots = list(all_positions - occupied)

                if available_spots:
                    new_spot = random.choice(available_spots)
                    objects.append(new_spot)
                else:
                    print("cant find spot!! board is full!")
                    Running = False
                ## -- end of thanking gemini because why continue thanking it? -- ##
                length += 1
                score += 1
                if hard == 1:
                     pyautogui.moveRel(random.randint(-score*10, score*10), random.randint(-score*10, score*10))

            if (px, py) in trail[1:] or (px, py) in obstacles: # collision detection for the player
                print(f"\ngame over loser, score is {score}")
                print("\033[?25h")
                time.sleep(1)
                Running = False

            if not trail or (px, py) != trail[0]:
                trail.insert(0, (px, py))

            if len(trail) > length:
                trail.pop()
                
            print("\033[H", end="")
            for y in range(height): # the actual rendering
                for x in range(width):
                    char = "  "
                    for i, (tx, ty) in enumerate(trail):
                        if x == tx and y == ty:
                            char = shades[min(i, len(shades) - 1)]
                            break

                    if (x, y) in objects:
                        char = "{}"

                    elif (x, y) in obstacles:
                        char = "██"

                    line += char
                print(line)
                line = ""
            print(f"score: {score}")
            time.sleep(frametime)
            
    except KeyboardInterrupt:
        print("\033[?25h")

def menu():
    global high
    print("\033[H\033[2J\033[3J", end="")
    if score > high:
            high = score
            print(f"New High Score!! {high}")
    
    else:
        print(f"high score: {high}")
    print("1: BEGIN | 2: QUIT")
    print("3: CONFIG|")

    start = input("choice: ")
    if start == "1":
        global Running
        Running = True
        begin_game()
    elif start == "2":
        sys.exit()
    elif start == "3":
        settings()

while True:
    menu()