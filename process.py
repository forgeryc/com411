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
    header = records[0]
    foundParks = []
    newPark = records[1][4]
    foundParks.append(newPark)
    for row in range(len(records)):
        if records[row][4] != newPark:
            newPark = records[row][4]
            foundParks.append(newPark)
    return foundParks


def number_of_rows(file):
    for i, _ in enumerate(file):
        pass
    return i + 1


