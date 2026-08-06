from unicodedata import name

import requests

#download a web page
response = requests.get('https://www.github.com')
get_status = response.status_code
print(get_status)

age = 25
has_license = True
drunk = True

can_drive = has_license and age >= 18 and not drunk
print(f"Can drive: {can_drive}")




new_age = 50
idea = """I have a bright idea
it's to make a multi-indented string
that spans multiple lines"""
single = False
status = "single"

if (single):
    status = "single"
else:
    status = "taken"

print(age + new_age)
print(age / new_age)
print(age // new_age)
print (5 ** 2)
print(idea)
print("Alex is " + status)

print()

my_list = [25, age, has_license, True, drunk]
print(my_list[0])
print(f"List length: {len(my_list)}")
my_list.append("Dave")
print(f"drunk? {my_list[4]}")



# tuples
# sets
# list
# dictionary
person = {name: "Alex", "age": 25, "has_license": True, "drunk": True}

print(person.values())
print(person.keys())

import functions
print(functions.add(person["age"], functions.generate()))