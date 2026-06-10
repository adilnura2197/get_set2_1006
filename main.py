yigindi = 0
sanoq = 0

while True:
    son = int(input("Son kiriting: "))

    if son < 0:
        break

    yigindi += son
    sanoq += 1

if sanoq > 0:
    print("O'rtacha:", yigindi / sanoq)
else:
    print("Musbat son kiritilmadi")


son = abs(int(input("Butun son kiriting: ")))

if son == 0:
    xona = 1
else:
    xona = 0
    while son > 0:
        xona += 1
        son //= 10

print("Xonalar soni:", xona)


a = 1
b = 1

while a < 1000:
    print(a, end=" ")
    a, b = b, a + b
