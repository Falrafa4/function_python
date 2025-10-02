def fizz_buzz(n):
    if n % 3 == 0 and n % 5 == 0:
        return "FizzBuzz"
    elif n % 5 == 0:
        return "Buzz"
    elif n % 3 == 0:
        return "Fizz"
    else:
        return n
    
print(fizz_buzz(2))

# def fizz_buzz(n):
#     if n % 3 == 0 and n % 5 == 0:
#         return "FizzBuzz"
#     if n % 5 == 0:
#         return "Buzz"
#     if n % 3 == 0:
#         return "Fizz"
#     return n