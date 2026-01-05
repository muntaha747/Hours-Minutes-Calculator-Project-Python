# hours = 24
# name_of_unit = "hours"


def days_to_units (num_of_days, conversion_unit):
    if conversion_unit == "hours":
        return f"{num_of_days} days are {num_of_days * 24} {conversion_unit}"

    elif conversion_unit == "minutes":
        return f"{num_of_days} days are {num_of_days * 24 * 60} {conversion_unit}"

    else:
        return "Unsupported unit"


def execute_and_validate(days_and_unit_dictionary):
    # if user_input.isdigit(): ---> So the reason we are not using this user_input.isdigit(): because Try/Except are better at detecting false values as a input.
    try:

        user_input_number = int(days_and_unit_dictionary["days"])
        if user_input_number > 0:
            calculated_hours = days_to_units(user_input_number, days_and_unit_dictionary["unit"])
            print(calculated_hours)
        elif user_input_number == 0:
            print ("You have entered 0. Please enter a number greater than 0")
        else:
            print ("You have entered Negative number. Please enter a number greater than 0")

    except ValueError:
        print("You have entered a invalid input please input a valid number")


user_input_message = "Hey, user enter number of days and conversion unit? Type exit to exit the loop\n "
