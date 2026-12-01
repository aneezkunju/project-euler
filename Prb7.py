'''
problem 7: By listing the first six prime numbers: 2,3,5,7,11,13, and , we can see that the 6th prime is 13.

What is the  10,001st prime number?

https://projecteuler.net/problem=7
'''

def is_prime(n:int) -> bool :
    if n < 2 :
        return False
    if n ==2:
        return True
    if n%2==0:
        return False
    for i in range (3, int(n**0.5)+1,2):
        if n%i == 0:
            return False
    return True

if __name__ == "__main__":
    i=0
    i_prime = 0
    while (i_prime < 10001):
        i_prime += is_prime(i)
        i+=1
    
    print(f"the 10001st prime numer is {i-1}")

