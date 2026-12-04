waypoints = "roygbv"
file = open("input")

order = file.read()
len = len(order)
i = 0
k = 0
res = 0
while i < len:
    if (waypoints[k] == order[i]):
        i += 1
    if (k == 5):
        k = 0
    else:
        k += 1
    res +=1

print ("res", res - 1)
