import random
import re
import string


def create_regex_file() -> None:
    text = ""
    position = random.randint(1, 999)
    with open("regex/file.txt", "w") as file:
        for x in range(1000):
            if x == position:
                text += "xxxsniperxxx"
                continue
            i = list(string.ascii_letters)
            random.shuffle(i)
            text += "".join(i)
        file.write(text)


create_regex_file()
