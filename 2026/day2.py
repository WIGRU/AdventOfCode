with open("day2.txt") as f:
    data = f.readlines()[0]

st = 'roygbvroygbv'
current = 'r'

dist = 0
for s in data:
    i = st.index(current)
    dist += st[i+1:].index(s)+1
    current = s

print(dist)


# Part 2:
# get frquency of each waypoint
freq_dict = {}
for x in data:
    if x in freq_dict:
        freq_dict[x] += 1
    else:
        freq_dict[x] = 1

# reconstruct data
data = ''
for s in 'rvbgyo':
    if s in freq_dict:
        data += s * freq_dict[s]

# same as before
st = 'roygbvroygbv'
current = 'r'
dist = 0
for s in data:
    i = st.index(current)
    dist += st[i+1:].index(s)+1
    current = s

print(dist)
