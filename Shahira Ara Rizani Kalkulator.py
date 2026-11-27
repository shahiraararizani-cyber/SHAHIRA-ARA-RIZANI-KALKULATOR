print("kalkulator sederhana")

bil1 = int(input("Bil 1 = "))

opr = input("Opr (+ - * / %) = ")

bil2 = int(input("Bil 2 = "))

if opr == "+":
    print(bil1, "+", bil2, "=", bil1 + bil2)

elif opr == "-":
    print(bil1, "-", bil2, "=", bil1 - bil2)

elif opr == "*":
    print(bil1, "x", bil2, "=", bil1 * bil2)

elif opr == "/":
    if bil2 != 0:
        print(bil1, ":", bil2, "=", bil1 / bil2)
    else:
        print("Error: Tidak bisa dibagi nol!")

elif opr == "%":
    if bil2 != 0:
        print(bil1, "%", bil2, "=", bil1 % bil2)
    else:
        print("Error: Tidak bisa dibagi nol!")

else:
    print("Error: Pilih operator +, -, *, /, atau %")
