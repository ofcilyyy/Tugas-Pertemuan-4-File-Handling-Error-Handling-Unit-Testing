print("Give me two numbers, and i'll divide them.")
print("Enter 'q' to quit.")

while True:
    first_number = input("\nFirst number: ")
    if first_number.lower() == 'q':
        break
    second_number = input("Second number: ")
    if second_number.lower() == 'q':
        break
    try:
        answer = int(first_number) / int(second_number)
    except ZeroDivisionError:
        print("Error: You can't divide by 0!")
    except ValueError:
        print("Error: Input must be a number.")
    else:
        print(answer)