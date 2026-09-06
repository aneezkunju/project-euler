#https://projecteuler.net/problem=2

fib1 = 1
fib2 = 2
result = 0
next = 0
while next < 100 :
    next = fib1+fib2
    if(next%2 == 0):
        result = result + next

    fib1 =fib2
    fib2 = next
print (result)


