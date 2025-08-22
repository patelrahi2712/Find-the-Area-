while True:
    print("\n--- area calculator ---")
    print("1. circle")
    print("2. triangle")
    print("3. square")

    ch = int(input("Enter choice: "))

    if ch == 1:
        r = float(input("enter raqdius:"))
        print("area of circle =", 3.14 * r * r)

    elif ch == 2:
        b = float(input("Enter base:"))
        h = float(input("enter height:"))
        print("area of triangle =", 0.5 * b * h)

    elif ch == 3:
        s = float(input("enter side: "))
        print("area of square = ", s * s)

    else:
        print("Invalid choice")