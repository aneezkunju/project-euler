'''
(a+b)^2 - a^2 + b^2 = ?

(a+b)^2 = a^2 + b^2 + 2ab

sum of squares of first ten natural numbers is 1^2+2^2+...10^2 = 385

square of the sum of squares of first ten natural number is (1+2+3...+10)^2= 3025

Difference betqween two is 3025-385 =2640

Find the idfference btween the sum of the squares of the first one 
hundred natural numbers and the auqarte of the sum

sum of first n numbers = n(n+1)/2
sum of squares of first N NUMBERS = n(n+1)(2n+1)/6
'''

def calculate_difference (n : int) -> int :
    sum_of_first_n_numbers = (n*(n+1))/2
    square_of_sum_of_first_n_numbers = sum_of_first_n_numbers * sum_of_first_n_numbers
    sum_of_squares_of_first_n_numbers = (n*(n+1)*(2*n+1))/6
    difference =  square_of_sum_of_first_n_numbers - sum_of_squares_of_first_n_numbers 
    return difference

if __name__ == "__main__":
    difference=calculate_difference(100)
    print(difference)
    print(f"{difference:,.0f}")
