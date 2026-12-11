n = int(input("Enter a number: "))
if n > 1:
    for i in range(2, n):
        if n % i == 0:
            print(f"The number {n} is not a prime number")
            break
    else:
        print(f"The number {n} is a prime number")
else:
    print(f"The number {n} is not a prime number")
