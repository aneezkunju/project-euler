import sys

def is_palindrome(aNumber) -> bool:
    original = aNumber
    rev =0
    while aNumber > 0 :
        rev=  aNumber %10 + rev*10
        aNumber = aNumber//10
    #print (rev)
   # print (f"Number is a pallindrom (true/false): {rev==original}")
    return rev == original


# def maxPallindromeOfProductOf2DigitNumbers (digits =2) :
    
#     max = n1 = n2=0
#     found = False
#     #for num1 in range(10 ** (digits - 1), 10 ** digits):
#     for num1 in range(10 ** digits -1,10 ** (digits - 1)-1,-1 ):
#         for num2 in range(num1-1, 10 ** (digits - 1)-1,-1):
            
#             if  num1 < n1 and num2 < n2 :
#                 # found = True;
#                 break
#             product = num1 *num2
#             if is_palindrome(product) :
#                 print (f"Pallindrome product found: {num1} x {num2} = {product}")
#                 if product > max:
#                     max=product
#                     n1=num1
#                     n2=num2
#                     # found = True
#         if found:
#             break
          
#     print(f"max pallindrome product for {digits} digit numbers is {max} and is product of {n1}x{n2}")

def maxPallindromeOfProductOf2DigitNumbers (digits =2) :
    
    max = n1 = n2=0
    found = False
    #for num1 in range(10 ** (digits - 1), 10 ** digits):
    for num1 in range(10 ** digits -1,10 ** (digits - 1)-1,-1 ):
        # for num2 in range(num1-1, 10 ** (digits - 1)-1,-1):
        if max > num1 * 10 ** digits -1:    
            break
        for num2 in range(10 ** digits -1, 10 ** (digits - 1)-1,-1):
            
            if num2 < num1:
                #break inner loop on the first pallindrom encountered and call it the max for the given num1 and num2.
                product = num1 *num2
                if is_palindrome(product) :
                    if product > max:   
                        max=product
                        n1=num1
                        n2=num2
                        break   
            
          
    print(f"max pallindrome product for {digits} digit numbers is {max} and is product of {n1}x{n2}")


if len(sys.argv) < 2 or sys.argv[1] == "":
    digits = 2
else:
    digits = sys.argv[1]
maxPallindromeOfProductOf2DigitNumbers(int(digits))
