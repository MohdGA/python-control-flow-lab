# Question 1
# def check_letter():
#     letter = 'U'.lower()

#     # your logic here
#     if letter not in 'abcdefghijklmnopqrstuvwxyz':
#         print(f"Invalid input: please enter a letter.")
#     elif letter in 'aouei':
#         print(f"The letter {letter} is a vowel.")
#     else:
#         print(f"The letter {letter} is a consonant.")
    
# check_letter()


# Question 2
# def check_even_or_odd():
#     num = 2  # change to test

#     # your logic here
#     if num % 2 == 0:
#         print(f"{num} is even")
#     else:
#         print(f"{num} is odd")

# check_even_or_odd()

# Question 3
# def check_temperature():
#     temp_c = 23  # change to test

#     # your logic here
#     if temp_c >= 15 and temp_c <= 29:
#         print("Warm")
#     elif temp_c < 15:
#         print('Cold')
#     else:
#         print("Hot")

# check_temperature()

# Question 4
# def apply_discount():
#     amount = 80  # change to test
#     discount_rate = 0.10

#     # your logic here
#     if amount >= 50:
#         dis_price = amount * discount_rate
#         total_price = amount  - dis_price
#         print(f"Final price: {total_price:.2f}")
#     else:
#         print(f"Final price: {amount:.2f} (No discount)")

# apply_discount()

# Question 5
# def determine_time_of_day():
#     hour = 100 # 0-23, change to test

#     # your logic here
#     if hour >= 5 and hour <= 11:
#         print('Morning')
#     elif hour >=12 and hour <=16:
#         print('Afternoon')
#     elif hour >= 17 and hour <= 20:
#         print('Evening')
#     elif hour >= 21 and hour <= 23 or hour >= 0 and hour <= 4:
#         print('Night')
#     else:
#         print("Invalid hour: use 0–23.")

# determine_time_of_day()

# Question 6
def check_grade():
    score = 69  # change to test

    # your logic here
    if score < 0 or score > 100:
        print('Invalid score: use 0–100.')
    elif score >= 90:
        print('A')
    elif score >= 80:
        print('B')
    elif score >= 70:
        print('C')
    elif score >= 60:
        print('D')
    else:
        print('F')

check_grade()

