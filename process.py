"""
This module is responsible for processing the data.  It will largely contain functions that will recieve the overall dataset and 
perfrom necessary processes in order to provide the desired result in the desired format.
It is likely that most sections will require functions to be placed in this module.
"""
import csv



def open_file():
    records = []
    with open("data/disneyland_reviews.csv") as d:
        reader = csv.reader(d)
        header = next(reader)
        for row in reader:
            records.append(row)
    return records, header

def find_parks(records):
    foundParks = []
    newPark = records[0][4]
    foundParks.append(newPark)
    for row in range(len(records)):
        if records[row][4] != newPark:
            newPark = records[row][4]
            foundParks.append(newPark)
    return foundParks

def find_locations(records):
    first_location = records[0][3]
    found_locations = [first_location]
    for row in range(len(records)):
        if records[row][3] not in found_locations:
            found_locations.append(records[row][3])
    return found_locations

def number_of_rows(file):
    for i, _ in enumerate(file):
        pass
    return i + 1

def sanitise(input):
    # .lower() converts the inputs to lowercase for Sanitisation
    # .strip() removes whitespace for sanitisation
    input.lower()
    input.strip()
    return input

