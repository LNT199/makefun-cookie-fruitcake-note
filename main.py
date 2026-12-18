import os

ENTRY = "I ate Santa's cookie and left him Grandma's fruitcake. His note said: 'Nice try. See you next year.'"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
