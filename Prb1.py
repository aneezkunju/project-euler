
import sys

def sum_of_multiples_3_5_ver1 (digits =2)  -> int:
    '''
        If we list all the natural numbers below 10 that are multiples of 3 or 5, we get 3,5,6  and 9 . The sum of these multiples is 23.

        Find the sum of all the multiples of 3 or 5 below 1000.

    '''
    sum = 0
    for number in range (1, 10**digits,+1):  
        if number % 3 == 0 or number % 5 == 0:
            sum +=number
    return sum


def sum_of_multiples_3_5 (digits =2)  -> int:
    '''
        If we list all the natural numbers below 10 that are multiples of 3 or 5, we get 3,5,6  and 9 . The sum of these multiples is 23.

        Find the sum of all the multiples of 3 or 5 below 1000.

    '''
    total = 0

    N =  (10**digits - 1 )// 3
    sum_of_all_3_multiples = ( N *((N+1)//2) ) * 3
    
    N = (10**digits - 1) // 5
    sum_of_all_5_multiples = ( N *((N+1)//2) ) * 5
   

    N= (10**digits - 1)//15
    sum_of_all_15_multiples = (N* ((N+1)//2)) *15

    total = sum_of_all_3_multiples + sum_of_all_5_multiples - sum_of_all_15_multiples
    return total


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] == "":
        digits = 2
    else:
        digits = sys.argv[1]
    print(sum_of_multiples_3_5(int(digits)))