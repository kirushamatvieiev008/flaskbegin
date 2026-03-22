# class Person:
    
#     def __init__(self, name, age):
#         self.name = name
#         if age < 0:
#             raise ValueError("Возраст не может быть отрицательным")
#         self.age = age

#     def introduce(self):
#         print(f"Меня зовут {self.name}, мне {self.age} лет")

# person1 = Person("Николай", 20)
# person1.introduce()


# message = 'lorem ipsum dolor sit amur'
# number = 5

# print(message.__len__)


# first programm


# def calculator(x, y, inp):
#     if (inp == 'minus'):
#         print(f'result: {x - y}')
#     elif (inp == 'plus'):
#         print(f'result: {x + y}')
#     elif (inp == 'slash'):
#         print(f'result: {x / y}')
#     elif (inp == 'star'):
#         print(f'result: {x * y}')

# first_num = int(input('enter first num: '))
# second_num = int(input('enter second num: '))
# move = input('enter type of operation (it could be plus/minus/slash/star): ')
    
# calculator(first_num, second_num, move)


# second programm


# import random

# def coin(user_variant):
#     cp_var = random.randint(1, 2)
#     if cp_var == 1 and user_variant == 1: 
#         print('you guessed!')
#     elif cp_var == 2 and user_variant == 2:
#         print('you guessed!')
#     elif user_variant == 0:
#         print('home page')
#     else:
#         print('u lose')
        
        
#     # if random.randint(1, 2) == 2 and user_variant == 2: 
#     #     print('you guessed!')
#     # elif user_variant == 0:
#     #     print('home page')
#     # else:
#     #     print('u lose')
        
#     if user_variant == 0:
#         print('u stopped the programm')

    
#     # if (user_variant != 1 and user_variant != 2):
#     #     print('u did a mistake, try more')
#     #     x = None
#     #     while x < 0 or x > 2:
#     #         x = int(input("u did a mistake, try more"))
#     #         if random.randint(1, 2) == 1 and user_variant == 1: 
#     #             print('you guessed!')
#     #         else:
#     #             print('u lose:(')
                
#     #         if random.randint(1, 2) == 2 and user_variant == 2: 
#     #             print('you guessed!')
#     #         else:
#                 # print('u lose:(')
                
    
    
# coin(int(input('enter: 0 - exit, 1 - true, 2 - false')))







    

import random

def one_more():
    return input('enter frontside, backside or exit to leave: ')

user_won = True

user_answer = input('enter frontside, backside or exit to leave: ')
while user_won:
    cp_num = random.randint(1, 2)

    if user_answer == 'frontside':
        user_answer = 1
    elif user_answer == 'backside':
        user_answer = 2
    elif user_answer == "exit":
        user_answer = 3
    
    if (user_answer == cp_num):
        print('congratulations, u won!!!')
        user_won = False
    elif (user_answer == 3):
        print('home page')
        user_won = False
    else:
        print('sorry, u lost ((((')
        user_answer = one_more()