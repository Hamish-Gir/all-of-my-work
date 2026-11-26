import time
frame = 0
FPS = 25
text = "░▒▒▓▓▓▓████████▓▓▓▓▒▒░"
#░▒▓█
print("\033[?25l", end="")
while frame < FPS*5:
    print("\033[H", end="")
    print(text)
    text = text[1:] + text[0]
    time.sleep(1/FPS)
    frame += 1
print("Hello, World!")