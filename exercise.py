#                                  -{** Python Control Flow Lab **}-

print("---- Ex 0 ----")
# Exercise 0: Example
#
# This is a practice exercise to help you understand how to write code "inside" a provided Python function.
#
# We'll create a function that checks a condition and prints a specific greeting message based on that condition.
#
# Requirements:
# - The function is named `print_greeting`.
# - Inside the function, declare a variable `python_is_fun` and set it to `True`.
# - Use a conditional statement to check if `python_is_fun` is `True`.
# - If `python_is_fun` is `True`, print the message "Python is fun!"


def print_greeting():
    # Your code goes here. Remember to indent!
    python_is_fun = True
    if python_is_fun:
        print("Python is fun!")


# Call the function
print_greeting()

print("-------------------------------------")
print("---- Ex 1 ----")

# Exercise 1: Vowel or Consonant
#
# Write a Python function named `check_letter` that determines if a given letter
# is a vowel or a consonant.
#
# Requirements:
# - The function should prompt the user to enter a letter (a-z or A-Z) and determine its type.
# - It should handle both uppercase and lowercase letters.
# - If the letter is a vowel (a, e, i, o, u), print: "The letter x is a vowel."
# - If the letter is a consonant, print: "The letter x is a consonant."
# - Replace 'x' with the actual letter entered by the user.
#
# Hints:
# - Use the `input()` function to capture user input.
# - Utilize the `in` operator to check for vowels.
# - Ensure to provide feedback for non-alphabetical or invalid entries.

vowels = {"a", "e", "i", "o", "u"}


def check_letter():
    inputi = input(" Enter a letter (a-z or A-Z): ").strip().lower()

    if len(inputi) != 1 or not inputi.isalpha():
        print("Invalid input: please enter a single letter (a-z or A-Z).")
        return

    if inputi in vowels:
        print("The letter %s is a vowel." % (inputi))
    else:
        print("The letter %s is a consonant." % (inputi))


# Call the function
check_letter()

print("-------------------------------------")
print("---- Ex 2 ----")

# Exercise 2: Old enough to vote?
#
# Write a Python function named `check_voting_eligibility` that determines if a user is old enough to vote.
# Fill in the logic to perform the eligibility check inside the function.
#
# Function Details:
# - Prompt the user to input their age: "Please enter your age: "
# - Validate the input to ensure the age is a possible value (no negative numbers).
# - Determine if the user is eligible to vote. Set a variable for the voting age.
# - Print a message indicating whether the user is eligible to vote based on the entered age.
#
# Hints:
# - Use the `input()` function to capture the user's age.
# - Use `int()` to convert the input to an integer. Ensure to handle any conversion errors gracefully.
# - Use a conditional statement to check if the age meets the minimum voting age requirement.

voting_age = 21


def check_voting_eligibility():
    age_input = input("Please enter your age: ")

    if not age_input.isdigit():
        print("Invalid input: please enter a whole number.")
        return

    age = int(age_input)

    if age < voting_age:
        print(
            "you are not eligible to vote because your age %d < %d." % (age, voting_age)
        )
    else:
        print("you are eligible to vote (%d >= %d)." % (age, voting_age))


# Call the function
check_voting_eligibility()

print("-------------------------------------")
print("---- Ex 3 ----")

# Exercise 3: Calculate Dog Years
#
# Write a Python function named `calculate_dog_years` that calculates a dog's age in dog years.
# Fill in the logic to perform the calculation inside the function.
#
# Function Details:
# - Prompt the user to enter a dog's age: "Input a dog's age: "
# - Calculate the dog's age in dog years:
#      - The first two years of the dog's life count as 10 dog years each.
#      - Each subsequent year counts as 7 dog years.
# - Print the calculated age: "The dog's age in dog years is xx."
# - Replace 'xx' with the calculated dog years.
#
# Hints:
# - Use the `input()` function to capture user input.
# - Convert the string input to an integer using `int()`.
# - Apply conditional logic to perform the correct age calculation based on the dog's age.


def calculate_dog_years():
    dog_age_input = input("Input a dog's age: ")

    if not dog_age_input.isdigit():
        print("Invalid input: please enter a whole number.")
        return

    dog_age = int(dog_age_input)

    if dog_age <= 2:
        dog_years = dog_age * 10
    else:
        dog_years = 20 + (dog_age - 2) * 7

    print("The dog's age in dog years is %d." % (dog_years))


# Call the function
calculate_dog_years()


print("-------------------------------------")
print("---- Ex 4 ----")

# Exercise 4: Weather Advice
#
# Write a Python script named `weather_advice` that provides clothing advice based on weather conditions.
#
# Requirements:
# - The script should prompt the user to enter if it is cold (yes/no).
# - Then, ask if it is raining (yes/no).
# - Use logical operators to determine clothing advice:
#   - If it is cold AND raining, print "Wear a waterproof coat."
#   - If it is cold BUT NOT raining, print "Wear a warm coat."
#   - If it is NOT cold but raining, print "Carry an umbrella."
#   - If it is NOT cold AND NOT raining, print "Wear light clothing."
#
# Hints:
# - Use logical operators (`AND`, `OR`, `NOT`) in your if statements to handle multiple conditions.


def weather_advice():
    cold_input = input("Is it cold? (yes/no): ").lower()
    raining_input = input("Is it raining? (yes/no): ").lower()

    if cold_input == "yes" and raining_input == "yes":
        print("Wear a waterproof coat.")
    elif cold_input == "yes" and not raining_input == "yes":
        print("Wear a warm coat.")
    elif not cold_input == "yes" and raining_input == "yes":
        print("Carry an umbrella.")
    else:
        print("Wear light clothing.")


# Call the function
weather_advice()


print("--------Level Up Exs------------")
print("---- Ex 5 ----")


# Exercise 5: What's the Season?
#
# Write a Python function named `determine_season` that figures out the season based on the entered date.
#
# Requirements:
# - The function should first prompt the user to enter the month (as three characters): "Enter the month of the year (Jan - Dec):"
# - Then, the function should prompt the user to enter the day of the month: "Enter the day of the month:"
# - Determine the current season based on the date:
#      - Dec 21 - Mar 19: Winter
#      - Mar 20 - Jun 20: Spring
#      - Jun 21 - Sep 21: Summer
#      - Sep 22 - Dec 20: Fall
# - Print the season for the entered date in the format: "<Mmm> <dd> is in <season>."
#
# Hints:
# - Use 'in' to check if a string is in a list or tuple.
# - Adjust the season based on the day of the month when needed.
# - Ensure to validate input formats and handle unexpected inputs gracefully.


def determine_season():
    months = (
        "Jan",
        "Feb",
        "Mar",
        "Apr",
        "May",
        "Jun",
        "Jul",
        "Aug",
        "Sep",
        "Oct",
        "Nov",
        "Dec",
    )

    month_input = (
        input("Enter the month of the year (Jan - Dec): ").strip().capitalize()
    )
    day_input = input("Enter the day of the month: ").strip()

    # --- Validate month ---
    if month_input not in months:
        print("Invalid input: month must be Jan, Feb, ..., Dec.")
        return

    # --- Validate day ---
    if not day_input.isdigit():
        print("Invalid input: day must be a whole number.")
        return
    day = int(day_input)

    # Days per month (non-leap year; good enough for this exercise)
    days_in_month = {
        "Jan": 31,
        "Feb": 28,
        "Mar": 31,
        "Apr": 30,
        "May": 31,
        "Jun": 30,
        "Jul": 31,
        "Aug": 31,
        "Sep": 30,
        "Oct": 31,
        "Nov": 30,
        "Dec": 31,
    }
    if day < 1 or day > days_in_month[month_input]:
        print("Invalid input: day is out of range for that month.")
        return

    # --- Determine season ---
    month_num = months.index(month_input) + 1  # Jan=1 ... Dec=12
    md = (month_num, day)  # comparable (month, day) tuple

    if md >= (12, 21) or md <= (3, 19):
        season = "Winter"
    elif md <= (6, 20):
        season = "Spring"
    elif md <= (9, 21):
        season = "Summer"
    else:
        season = "Fall"

    print("%s %02d is in %s." % (month_input, day, season))


# Call the function
determine_season()
