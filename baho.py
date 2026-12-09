ball = int(input("Ballni kiriting (0-100): "))

if ball < 0 or ball > 100:
    print("Noto'g'ri ball!")
elif ball >= 90:
    print("Baho: 5")
elif ball >= 70:
    print("Baho: 4")
elif ball >= 50:
    print("Baho: 3")
else:
    print("Baho: 2")
