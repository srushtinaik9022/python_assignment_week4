
square = lambda x: x * x
print("Square =", square(5))

cube = lambda x: x ** 3
print("Cube =", cube(3)) 

maximum = lambda a, b: a if a > b else b
print("Maximum =", maximum(10, 20))

even_odd = lambda n: "Even" if n % 2 == 0 else "Odd"
print("Even/Odd =", even_odd(8))

c_to_f = lambda c: (c * 9 / 5) + 32
print("Fahrenheit =", c_to_f(30))