#3.03 Functions 3 Lab
from lists import find_longer_list
from lists import find_shorter_list
from lists import find_common_elements
###############################Functions#################################
 
#Name: find_mult_pers
#Purpose: Take the digits of the number and multiply them together to get a new number.
#Take the digits of the new number, multiply them together and get another number.
#Continue this process until you get down to a single digit. The number of times you have to multiply a number’s digits to get down to a single
#digit is called the persistence of the number.
#Inputs: num(integer)
#Outputs: the persistence of the inputted number

def find_mult_pers(num):
    persistence = 0
    while num >= 10:
        product = 1
        temp_num = num
        while temp_num > 0:
            digit = temp_num % 10         
            product *= digit              
            temp_num //= 10                
        num = product
        persistence += 1
    return persistence

#Name: find_small_pers
#Purpose: takes a range of number entered by the user and finds the smallest number with the largest persistence within a range of numbers
#Inputs: num_list(list(integers))
#Outputs: The number it finds with the largest persistence and smallest number

def find_small_pers(num1,num2):
    max_persistence = -1
    best_num = 'a'
    current_num = num1
    while current_num <= num2:
        current_persistence = find_mult_pers(current_num)
        if current_persistence > max_persistence:
            max_persistence = current_persistence
            best_num = current_num
        elif current_persistence == max_persistence:
            if best_num == 'a' or current_num < best_num:
                best_num = current_num
        current_num += 1
    return best_num
            
    

###############################Variables#################################
user_list = []
test1 = False
test2 = False
lista = ['a','b','c',1,2,3]
listb = [2,4,'b','d','f']
answer = find_common_elements(lista,listb)
###############################Main Code#################################
while test1 == False:
    try:
        user_num = int(input("Enter a positive integer: "))
        if user_num < 0:
            print("Please enter a positive integer.")
        else:
            test1 = True
            answer = find_mult_pers(user_num)
            print(f"The multiplicative persistence of {user_num} is {answer}.")
    except ValueError:
        print("Invalid input. Please enter a valid whole number.")

while test2 == False:
    try:
        user_num1,user_num2 = input("Enter 2 positive integer separated by commas with the second being larger than the first: ").split(",")
        if int(user_num1) < 0:
            print("Please enter a positive integer.")
        else:
            user_num1 = int(user_num1)
            if int(user_num2) < 0:
                print("Please enter a positive integer.")
            elif int(user_num2) <=  int(user_num1):
                print("Please enter a larger integer.")
            else:
                test2 = True
                user_num2 = int(user_num2)
                answer2 = find_small_pers(user_num1,user_num2)
                print(f"The smallest number with the largest multiplicative persistence is {answer2}.")
    except ValueError:
        print("Invalid input. Please enter a valid whole number.")

print(f"The common elements in your 2 lists are {answer}.")
print(find_longer_list( ['a','b','c','d',1,2,3] , [2,4,'b','d','f']))
print(find_shorter_list(['a','b','c','d',1,2,3] , [2,4,'b','d','f']))
