
import sys

def sum_of_multiples_3_5 (digits =2)  -> int:
    '''
        If we list all the natural numbers below 10 that are multiples of 3 or 5, we get 3,5,6  and 9 . The sum of these multiples is 23.

        Find the sum of all the multiples of 3 or 5 below 1000.

    '''
    sum = 0
    for number in range (1, 10**digits,+1):  
        if number % 3 == 0 or number % 5 == 0:
            sum +=number
    return sum



if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] == "":
        digits = 2
    else:
        digits = sys.argv[1]
    print(sum_of_multiples_3_5(int(digits)))