import json

with open('expenses.json', 'r') as f:
    data = json.load(f)
print(data[1]["amount"])
print(data[1]["category"])
print(data[1]["date"])