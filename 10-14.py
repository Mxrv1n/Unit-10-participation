#10-5 and 10-14
''''Name: participation activity 10-5 and 10-14
Author: Marvin Perez
Purpose: 10-14 participation activity. Modified code to prompt the user whether they aree login in as the same user.
Date: 03/24/2026'''
"""
Q:Why do we have to batch up all the names and then write to the file?
A: Becaue the write_text method overrites the file each time its called. So we have to append the name to the list and
then write the whole list to the file.

Could we write to the file one name at a time using path.write_text?
No, because it overwrites the whole file each time. There are other methods that make that possible but i believe they are more complex.

Why would we want to write one name at a time instead of batching them up?
Maybe it would make the program simpler to run and read.
"""
from pathlib import Path
import json
def get_stored_username(path):
    """Get stored username if available."""
    if path.exists():
        contents = path.read_text()
        username = json.loads(contents)
        return username
    else:
        return None
    
def get_new_username(path):
    """Prompt for a new username."""
    username = input("What is your name? ")
    contents = json.dumps(username)
    path.write_text(contents)
    return username

def greet_user():
    """Greet the user by name."""
    path = Path('Unit 10 participation/username.json')
    username = get_stored_username(path)
    
    if username:
        login = input(f"Is {username} your name? (y/n) ")
        if login == 'y':
            print(f"Welcome back, {username}!")
        else :
            username = get_new_username(path)
            print(f"We'll remember you when you come back, {username}!")
    else:
        username = get_new_username(path)
        print(f"We'll remember you when you come back, {username}!")

greet_user()