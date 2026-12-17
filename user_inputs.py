from data_processing import *
from classes import *

dish = get_dish_type()
dish_type = dish.__name__

original_date = input("Did you eat it today? (Yes/No/Yesterday) ").lower().strip()

processed_date = process_date(original_date)

name = input(f"What was the name of the {dish_type}? ")
rating = get_rating(dish_type)
specific_location = location(input(f"Where was the {dish_type}? "))
notes = input("Do you want to add any extra notes)? (Yes/No) ").lower()

notes = obtain_notes(notes)
dish = dish(name,rating,notes,specific_location,processed_date)

print(dish.summary())

#Time to add dish instance, like joining the date with the name and stuff yk, idk if to add the date to the dish and thats it