def num(n):
    return n*(n+1) // 2

print(num(10))

#Question 2
def factorial(n) :
    result = 1
    for i in range(2, n + 1):
        result *= i 
    return result 
print(factorial(5))
    
#Question 3
def even_odd(x):
    return "even" if x % 2 == 0 else "odd"
print(even_odd(5))
#Question 4
def multiplication_table(n):
    for i in range(1, 11):
        print(f"{n}*{i}={n*i}")

multiplication_table(3)
#Question 5
def is_prime(n) :
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
print(is_prime(7)) # output : True (7 is prime)

#Question 6
def greatest(*args):
    return max(args)
print (greatest(1, 2 ,3, 4)) # output: 4
#Question 7
def reverse_number(n):
    return int(str(n)[::-1])

print(reverse_number(1234)) # output : 4321

#Question8
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        print(a, end=' ')
        a, b = b, a + b

fibonacci(7)
              

#QUESTION 9
def is_armstrong(num):
    digits = [int(d) for d in str(num)]
    power = len(digits)
    total = sum(d**power for d in digits)
    return total == num

# example:
print(is_armstrong(153)) # True




        #Question 10
def calculation(a, b, op):
            if op == "+":
                return a + b
            elif op == "*":
                return a * b
            elif op == "/":
                return a / b
            else:
                return "Invalid operator"
        
        # Example
print(calculation(4, 2, "+")) # 6
          
          
                 






