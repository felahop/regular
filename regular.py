from pprint import pprint
import csv
import re

with open("phonebook_raw.csv", encoding="utf-8") as f:
  rows = csv.reader(f, delimiter=",")
  contacts_list = list(rows)

phone_pattern = r"(\+7|8)\s?\(?(\d{3})\)?(\s?|-)(\d{3})-?(\d{2})-?(\d{2})\s?\(?(доб.)?\s?(\d{4})?\)?"
replacement_pattern = r"+7(\2)\4-\5-\6 \7\8"

for row in contacts_list:

    name = " ".join(row[:3])
    parts = name.split(" ")

    clear_parts = [part for part in parts if part]

    if len(clear_parts) > 0:
        row[0] = clear_parts[0]
    if len(clear_parts) > 1:
        row[1] = clear_parts[1]
    else:
        row[1] = ""
    if len(clear_parts) > 2:
        row[2] = clear_parts[2]
    else:
        row[2] = ""

    row[5] = re.sub(phone_pattern, replacement_pattern, row[5])

cont_dict = {}

for row in contacts_list[1:]:
    key = (row[0], row[1])

    if key not in cont_dict:
        cont_dict[key] = row
    else:
        existing = cont_dict[key]
        for i in range(2, 7):
            if existing[i] == "" and row != "":
                existing[i] = row[i]

contacts_list = contacts_list[0] + list(cont_dict.values())

with open("phonebook.csv", "w", encoding="utf-8") as f:
  datawriter = csv.writer(f, delimiter=',')
  datawriter.writerows(contacts_list)