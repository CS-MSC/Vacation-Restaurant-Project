# Vacation Restaurant Project
 
A small command-line Python program for logging the restaurants and snacks you try while traveling. For each entry you record what it was, when you had it, where it was, a rating, and optional notes, then get a formatted summary back.
 
> **Status:** work in progress. Entries are currently printed to the screen only. Saving them permanently is the next milestone (see [Roadmap](#roadmap)).
 
## Features
 
- Log either a **restaurant** or a **snack**
- Enter the date as `today`, `yesterday`, or a custom day, month, and year
  - The month can be a number (`12`) or a name (`Dec`, `December`)
- Rate each entry from **0.0 to 5.0**
- Record the **location** (with optional coordinates)
- Add multi-line **notes** (press Enter on a blank line to finish)
- Input validation with re-prompting on invalid answers
 
## Example
 
```
Was it a restaurant or a snack? snack
Did you eat it today? (Yes/No/Yesterday) yesterday
What was the name of the snack? Churros
What rating do you give the snack? (0.0 - 5.0) 4.5
Where was the snack? Mercado Roma
Do you want to add any extra notes)? (Yes/No) no
```
 
Output:
 
```
Snack Name: Churros | Date: <yesterday's date> | Rating: 4.5/5 | Location: Mercado Roma |
Notes:
None
```
 
## Getting started
 
**Requirements:** Python 3 (standard library only, no packages to install).
 
```bash
git clone https://github.com/CS-MSC/Vacation-Restaurant-Project.git
cd Vacation-Restaurant-Project
python user_inputs.py
```
 
## Project structure
 
| File | Purpose |
|------|---------|
| `user_inputs.py` | Entry point. Asks the questions and prints the summary |
| `data_processing.py` | Input handling and validation: dates, ratings, notes, dish type |
| `classes.py` | Data classes: `restaurant`, `snack`, and `location` |
 
## How it works
 
1. `get_dish_type()` asks whether the entry is a restaurant or a snack and returns the matching class.
2. `process_date()` turns the answer into a formatted date, using `datetime` and `timedelta` for "today" and "yesterday".
3. `get_rating()` validates that the rating is a number between 0 and 5.
4. `obtain_notes()` collects optional multi-line notes.
5. The answers are used to build a `restaurant` or `snack` object, which holds a `location` object, and `summary()` prints the result.
 
## Roadmap
 
- [ ] Save entries permanently to a JSON file
- [ ] Load saved entries and rebuild the objects
- [ ] Menu to add, view, and search past entries
- [ ] Sort or filter entries by rating or date
 