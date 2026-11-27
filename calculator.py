while True:
    num1_input = input("enter number one (or q to quit): ")
    if num1_input.strip().lower() == "q":
        break

    num2_input = input("enter number two (or q to quit): ")
    if num2_input.strip().lower() == "q":
        break

    try:
        num1 = float(num1_input)
        num2 = float(num2_input)
    except ValueError:
        print("Invalid input: please enter numbers for both values.")
        continue

    opration = input("enter opration (+,-,*,/) (or q to quit): ").strip()
    if opration.lower() == "q":
        break

    if opration == "+":
        result = num1 + num2
        print("result:", result)

    elif opration == "-":
        result = num1 - num2
        print("result:", result)

    elif opration == "*":
        result = num1 * num2
        print("result:", result)

    elif opration == "/":
        if num2 == 0:
            print("invalid opration ")
        else:
            result = num1 / num2
            print("result:", result)

    else:
        print("invalid opration")
