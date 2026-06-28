
def is_palindrome(value):
    value = str(value)  
    if value == value[::-1]:
        return "Palindrome"
    else:
        return "Not a Palindrome"


print("121 ->", is_palindrome(121))
print("madam ->", is_palindrome("madam"))
print("hello ->", is_palindrome("hello"))
print("123 ->", is_palindrome(123))