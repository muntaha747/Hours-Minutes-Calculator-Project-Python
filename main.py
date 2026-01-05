from helper import user_input_message, execute_and_validate

user_input = ""
while user_input != "exit":
    user_input = (input(user_input_message))
    days_and_unit = user_input.split(":") #We first put user input in list and used two function .replace().split() and we than stored this in the variable.
    print(days_and_unit)
    days_and_unit_dictionary = {"days": days_and_unit[0] , "unit": days_and_unit[1]}
    print(days_and_unit_dictionary)
    execute_and_validate(days_and_unit_dictionary)
    












    # print(list_of_days)
    # print(set(days_and_units))
    # print(type(list_of_days))
    # print(type(set(list_of_days)))
    # for num_of_days_element in set(days_and_units): #-------> By using .split() we are converting user_input which is in string to list. Even if we give user_input to list. still it will output as a string.
    #     execute_and_validate()                              #-------> We also provided set in front of user_input because we don't want any duplicate values is input by the users.






















#Built in List of Functions: these functions below are built in functions where you have to set the parameters in order to execute:
# print()
# set()
# print(type())
# days_to_units()
# execute_and_validate()
# int()
# user_input()

# .function: These types of functions are directly called on the variable or list for example
# .replace()
# .split()
# .isdigit()
# "text".find()
# [1,2,3].count()
# {1,2,3}.add()











# my_list = ["jan","feb","march","april", "may", "june"]
# my_list.append("july")
# print(my_list)
