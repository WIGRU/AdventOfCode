with open("day4.txt") as f:
    lines = f.readlines()


# For Part 2
# =======================
line = ""
for s in lines:
    line += s.strip()
lines = [line]
# =======================

instruction_sum = 0
for line in lines:
    line = line.strip()
    for i in range(1, len(line)+1):
        split_list = []
        for x in range(0, len(line), i):
            split_list.append(line[x:x+i])
        
        tmp_str = ["?"] * i
        possible = True

        for chunk in split_list:
            for pos, char in enumerate(chunk):
                if tmp_str[pos] == "?":
                    tmp_str[pos] = char
                elif char != tmp_str[pos] and char != "?":
                    possible = False
                    break
        if possible:
            instruction_sum += i
            break

print(instruction_sum)
