print("Give me two numbers, and i'll divide them.")

first_number = input("\nFirst number: ")
second_number = input("Second number: ")

try:
    answer = int(first_number) / int(second_number)

except ZeroDivisionError:
    print("Error: You can't divide by 0!")

except ValueError:
    print("Error: Input must be a number.")

else:
    print(answer)