users = [
    {"id": 1, "name": "Alvaro", "age": 30},
    {"id": 3, "name": "Alvaro", "age": 35},
    {"id": 3, "name": "Pepe", "age": 37},
    {"id": 3, "name": "David", "age": 90},
]


# MAP
names_map = list(map(lambda user: user["name"], users))
names_generic = [user["age"] for user in users]


# FILTER
names_filtered = list(filter(lambda user: user["age"] > 35, users))
names_filtered_generic = [user for user in users if user["age"] > 35]


# FIND
user = next((user for user in users if user["name"] == 'Alvaro'),  None)
print(user)
