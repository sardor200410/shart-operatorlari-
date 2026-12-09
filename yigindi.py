yigindi = 0
soni = 0

while True:
    x = int(input("Son kiriting (0 - to'xtatish): "))
    if x == 0:
        break
    yigindi += x
    soni += 1

print("Yig'indi:", yigindi)
print("Kiritilgan sonlar soni:", soni)
