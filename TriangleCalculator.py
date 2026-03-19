a = float(input("Enter side A: "))
b = float(input("Enter side B: "))
c = float(input("Enter side C: "))
if a == b == c:
    print("Triangle type: Equilateral")
elif a == b or b == c or a == c:
    print("Triangle type: Isoscelas")
else:
    print("Triangle type: Scalene")