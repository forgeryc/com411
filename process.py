"""
This module is responsible for processing the data.  It will largely contain functions that will recieve the overall dataset and 
perfrom necessary processes in order to provide the desired result in the desired format.
It is likely that most sections will require functions to be placed in this module.
"""
import csv


def open_file():
    records = []
    with open("project_template/data/disneyland_reviews.csv") as d:
        reader = csv.reader(d)
        header = next(reader)
        for row in reader:
            records.append(row)
    return records
print(open_file())

# def find_parks(records):
    


def number_of_rows(file):
    for i, _ in enumerate(file):
        pass
    return i + 1


