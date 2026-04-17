import re
from collections import Counter
while True:
    path =  input("Enter the path to the text file: ")
    try:
        with open(path, "r") as file:
                data = file.read()
        break
    except FileNotFoundError:
        print("File not found")

words = re.findall(r'\b[a-z]+\b', data.lower())
count: dict = Counter(words)
for word, frequency in count.items():
    print(f"{word.capitalize()}: {frequency}")



