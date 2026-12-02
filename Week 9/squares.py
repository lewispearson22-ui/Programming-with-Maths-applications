
print(f"Please select a positive integer, n, to find all of the squares of even numbers below n:")
while True:

    try:
        value = int(input())
        if value <=0:
            print("You must pick a positive integer.")
            continue
        break
    except ValueError:
        print("That is not a positive integer.")

print(f"The squares of the even numbers less than {value} are:")

i = 0
while i**2<=value:
    if i % 2 == 0:
        print(i**2)
    i = i + 1
