from datetime import date as dt, datetime, timedelta
from classes import *

months = ["jan", "feb", "mar", "apr", "may", "jun",
          "jul", "aug", "sep", "oct", "nov", "dec"]

def now():
    today = dt.today()
    today = today.strftime("%B %d, %Y")
    return today

def yesterday():
    date = dt.today() - timedelta(days=1)
    date = date.strftime("%B %d, %Y")
    return date

def make_date(month, day, year):
    
    if month.isdigit():
        month,day,year = int(month), int(day[:2]), int(year)
    else:
        day,year = int(day[:2]), int(year)
        month = months.index(month[:3].lower()) + 1

    date = dt(year, month, day)
    date = date.strftime("%B %d, %Y")
    return date

def process_date(check):
    if check == "yes":
        date = now()
    elif check == "yesterday":
        date = yesterday()
    elif check == "no":
        day = input("What day was it? ")
        month = input("What month was it in? ")
        year = input("What year was it? ")
        try: 
            date = make_date(month, day, year)
        except Exception as _:
            print("Try again, an input is wrong")
            date = process_date(check)
    else:
        print("Please try again")
        check = input("Was the restaurant from today? (Yes/No/Yesterday) ").lower()
        date = process_date(check)
    return date

def obtain_notes(notes): 
    if notes == "yes":
        print("Enter your notes (press Enter on a blank line to finish):")
        lines = []
        while True:
            line = input()
            if line == "":  # Stops when the user submits an empty line
                break
            lines.append(line)
        return lines
    elif notes == "no":
        return
    else:
        print("Please answer yes or no")
        return obtain_notes(input("Do you want to add any extra notes)? (Yes/No) ").lower())

def get_dish_type():
    dish_type = input("Was it a restaurant or a snack? ").lower()


    if dish_type == "snack":
        return snack
    elif dish_type == "restaurant": 
        return restaurant
    else:
        print("Please choose one of the options")
        return get_dish_type()

def get_rating(dish_type):
    rating_given = input(f"What rating do you give the {dish_type}? (0.0 - 5.0) ")
    try:
        if float(rating_given) <= 5 and float(rating_given) >= 0:
            rating_given = float(rating_given)
            return rating_given
        else:
            print("Please give it a rating from 0.0 to 5.0")
            return get_rating(dish_type) 
    except ValueError as _:
        print("Please give a number")
        return get_rating(dish_type)