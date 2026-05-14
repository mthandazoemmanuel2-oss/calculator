number = int(input("Enter a number (1–20): "))

if 1 <= number <= 20:
    for i in range(1, 21):
        print(f"{number} x {i} = {number * i}")
else:
    print("Please enter a number between 1 and 20.")