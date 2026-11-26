height = 20
width = 20
line = ""
d = 3000
xs = 1
ys = 1
zs = 1
for y in range(height):
    for x in range(width):
        if x == ((xs*zs)/d) and y == ((ys*zs)/d):
            line += "XX"
        else:
            line += "  "
    print(line)
    line = ""