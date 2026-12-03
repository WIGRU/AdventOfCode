with open("day3.txt") as f:
    data = f.readlines()

count = 0
xmax = len(data[0].strip())
ymax = len(data)

for y, line in enumerate(data):
    for x, char in enumerate(line):
        if char != "#":
            continue
        for i, c in enumerate(line[x+1:]):
            side = i+1
            if (x+side < xmax) and (y+side < ymax):
                if data[y][x] == data[y][x+side] == data[y+side][x] == data[y+side][x+side] == "#":
                    count += 1

print("Part A", count)


chords = set()
for y, line in enumerate(data):
    for x, char in enumerate(line):
        if char == "#":
            chords.add((x,y))


count = 0
for chord in chords:
    x1,y1 = chord

    for chord2 in chords:
        x2, y2 = chord2

        dx = x2-x1
        dy = y2-y1
        if dx <= 0 or dy < 0:
            continue
            
        x3 = x2 - dy
        y3 = y2 + dx

        x4 = x3 - dx
        y4 = y3 - dy
        if ((x3,y3) in chords) and ((x4,y4) in chords):
            count += 1

print("Part B", count)
