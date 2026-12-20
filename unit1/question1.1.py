# Menu-Driven Number Theory & Pattern Suite

while True:
    print("\n===== MAIN MENU =====")
    print("1. Prime Factors and Prime Check")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid")
    print("5. Future Option")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input! Enter a number.")
        continue

    if choice == 1:
        try:
            n = int(input("Enter a number: "))
            if n <= 0:
                print("Enter a positive number.")
                continue

            num = n
            factors = []
            for i in range(2, n + 1):
                while n % i == 0:
                    factors.append(i)
                    n //= i

            print("Prime factors:", factors)
            if len(factors) == 1:
                print("Prime Number")
            else:
                print("Not a Prime Number")

        except ValueError:
            print("Invalid input!")

    elif choice == 2:
        try:
            n = int(input("Enter a number: "))
            if n < 0:
                print("Enter a non-negative number.")
                continue

            digits = str(n)
            power = len(digits)
            arm = sum(int(d) ** power for d in digits)

            rev = int(digits[::-1])

            if arm == n:
                print("Armstrong Number")
            else:
                print("Not Armstrong")

            if rev == n:
                print("Palindrome Number")
            else:
                print("Not Palindrome")

        except ValueError:
            print("Invalid input!")

    elif choice == 3:
        try:
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))

            x, y = a, b
            while b != 0:
                a, b = b, a % b

            gcd = abs(a)
            lcm = abs(x * y) // gcd if gcd != 0 else 0

            print("GCD =", gcd)
            print("LCM =", lcm)

        except ValueError:
            print("Invalid input!")

    elif choice == 4:
        try:
            rows = int(input("Enter number of rows: "))
            if rows <= 0:
                print("Enter positive rows.")
                continue

            for i in range(1, rows + 1):
                for j in range(1, i + 1):
                    print(j, end=" ")
                print()

        except ValueError:
            print("Invalid input!")

    elif choice == 5:
        pass

    elif choice == 6:
        print("Exiting program...")
        break

    else:
        print("Invalid choice!")
        continue
