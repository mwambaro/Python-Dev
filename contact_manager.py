import csv
import os

name = input("Give name: ")
number = input("Give phone number: ")

fields = ["Name", "Phone Number"]
phone_dic = {"Name": name, "Phone Number": number}
file_name = "phone_book.csv"
exists = os.path.exists(file_name)

with open(file_name, "a", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    if not exists:
        writer.writeheader()
    writer.writerow(phone_dic)