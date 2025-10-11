import re
from datetime import datetime
from datetime import date
import logging

try:

    birthdate = input("Give your birth date (e.g January 26; or 26 January): ")

    match = re.search(r"(\w+)\s+(\d+)", birthdate)
    if bool(match):
        month = match.group(1)
        day = match.group(2)
    else:
        match = re.search(r"(\d+)\s+(\w+)", birthdate)
        if bool(match):
            month = match.group(1)
            day = match.group(2)
        else:
            print(
                "\nInvalid birth date format. It should be in format \n" + 
                "'Month Day' or 'Day Month'. \n\tExamples: 1) February 22; 2) 22 February"
            )
            exit()

    now = datetime.now()
    current_year = now.year 
    next_year = current_year + 1
    today = date(current_year, now.month, now.day)
    birth_time = datetime.strptime(f"{day} {month} {current_year}", "%d %B %Y")
    birth_date = date(current_year, birth_time.month, birth_time.day)

    if today > birth_date:
        print("\nYour birth day this year has already passed.")
        delta = date(next_year, birth_time.month, birth_time.day) - today 
        print(f"Your next birth day will be in {delta.days} days.")
    else:
        delta = birth_date - today
        print(f"\nYour birth day will be in {delta.days} days.")
except Exception as e:
    logging.basicConfig(level="INFO")
    logging.info("Error: {}".format(e))

    