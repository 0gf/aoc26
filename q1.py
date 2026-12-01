with open("lib/q1.txt", "r") as f:
    numbers = [int(line.strip()) for line in f if line.strip()]

# part ii

dict = {}

for n in numbers:
    dict[n] = dict.get(n, 0) + 1

top = sorted(dict.items(), key=lambda x: x[1], reverse=True)
topsum = 1

for t in top[:3]:
    topsum *= t[0]

print(topsum) # 134626765

# part ii

bottom = sorted(dict.items(), key=lambda x: x[1])
bottomsum = 1

for b in bottom[:3]:
    bottomsum *= b[0]

print(bottomsum) # 220355787