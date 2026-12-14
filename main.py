"""
This module is responsible for the overall program flow. It controls how the user interacts with the
program and how the program behaves. It uses the other modules to interact with the user, carry out
processing, and for visualising information.

Note:   any user input/output should be done in the module 'tui'
        any processing should be done in the module 'process'
        any visualisation should be done in the module 'visual'
"""
import tui
import process
import visual

tui.title_screen("Disneyland Review Analyser")
data, header = process.open_file()
tui.print_number_of_rows(process.number_of_rows(data))
viewSubChoice = ""
visualSubChoice = ""
if tui.menu("View Data", "Visualise Data") == "a":
        viewSubChoice = tui.view_data(data)
else:
        visualSubChoice = tui.visualise_data(data)

if viewSubChoice != "" and viewSubChoice != "x":
        parks = process.find_parks(data)
        if viewSubChoice == "a":
                # find_parks will return a list of parks
                choiceOfPark = tui.reviews_by_park(parks)
                tui.print_all_reviews(data, choiceOfPark, header)
        elif viewSubChoice == "b":
                locations = process.find_locations(data)
                #choiceOfLocation = tui.reviews_by_park_and_location(parks, locations)
