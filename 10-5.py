#10-5 and 10-14
''''Name: participation activity 10-5 and 10-14
Author: Marvin Perez
Purpose: 10-5 participation activity. While loop that inputs names and writes them to a file.
Date: 03/24/2026'''
import pathlib
path = pathlib.Path('Unit 10 participation/guestbook.txt')
content = ''
while True:
    name = input('Whats your name?')
    content += f"{name}\n"
    path.write_text(content)
    