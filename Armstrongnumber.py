# Function to check Armstrong Number

def is_armstrong(num):
    num_str = str(num)
    power = len(num_str)

    total = sum(int(digit) ** power for digit in num_str)

    if total == num:
        return "Armstrong Number"
    else:
        return "Not an Armstrong Number"

print("153 ->", is_armstrong(153))
print("370 ->", is_armstrong(370))
print("123 ->", is_armstrong(123))