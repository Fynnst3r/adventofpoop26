waypoints = "roygbv"
file = open("input")

order = file.read()
length = len(order)
i = 0
k = 0
res = 0

dictionary = {
    'r': 0,
    'v': 0,
    'b': 0,
    'g': 0,
    'y': 0,
    'o': 0,
}
for char in order:
    dictionary[char] += 1
print(dictionary)

sorted = ""
for char, count in dictionary.items():
    sorted += char * count
print(sorted)
print(len(sorted))
print(order)
print(length)

while i < length:
    if (waypoints[k] == order[i]):
        i += 1
    if (k == 5):
        k = 0
    else:
        k += 1
    res +=1

print ("res", res - 1)
