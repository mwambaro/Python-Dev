import json

with open("config.json", "r") as file:
    content = json.load(file)
    for key, value in content.items():
        print(f"{key}: {value}")

