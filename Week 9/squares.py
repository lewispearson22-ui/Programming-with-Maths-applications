
print(f"Please select a value, n, to find all of the squares of even numbers below n:")
value = int(input())
print(f"The squares of the even numbers less than {value} are:")



i = 0
while i**2<=value:
    if i % 2 == 0:
        print(i**2)
    i = i + 1
