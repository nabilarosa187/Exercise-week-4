vehicle = input("Enter Vehicle type (motorcycle/car/bus): ").lower()
hours = int(input("Enter parking hours: "))

if vehicle == "motorcycle":
    first_hour = 1
    additional = 0.5
elif vehicle == "car":
    first_hour = 2
    additional = 1
elif vehicle == "bus":
    first_hour = 3
    additional = 2
else:
    print("Invalid vehicle type")
    exit()

if hours <= 1:
    total = first_hour
else:
    total = first_hour + (hours - 1) * additional

print("parking fee: $", total)