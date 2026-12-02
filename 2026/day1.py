with open("day1.txt") as file:
    data = file.readlines()

freq_dict = {}
for x in data:
    if int(x) in freq_dict:
        freq_dict[int(x)] += 1
    else:
        freq_dict[int(x)] = 1

ls = (sorted(freq_dict.items(), key=lambda x: x[1]))

selected_a = ls[-3:]
print("Part A", selected_a[0][0] * selected_a[1][0] * selected_a[2][0])

selected_b = ls[:3]
print("Part B", selected_b[0][0] * selected_b[1][0] * selected_b[2][0])