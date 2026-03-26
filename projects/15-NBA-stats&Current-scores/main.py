# step 1- install requests : pip install requests
# step 2- import modulles
from requests import get
from pprint import PrettyPrinter # gives us nice formatted output for json data

BASE_URL = "https://cdn.nba.com"
ALL_JSON = "/static/json/liveData/scoreboard/todaysScoreboard_00.json"

# step 3- now we wanna send equest to this link, everytime we send request we get responce 
printer = PrettyPrinter()

def get_scoreboard():
#    data = get(BASE_URL + ALL_JSON).json()
    data = get(BASE_URL + ALL_JSON).json()
    games = get(BASE_URL + data).json()["games"]

    #printer.pprint(data)
# print(data) if we print it it gives us undetailed result instead we use PrettyPrinter()
# its first gonna send a request to ALL_JSON url, gives us the data and print it out
# its difficult to see the keys so, lets print out keys() and see what deta we can grab next because it is a pyston dictionary. dict_keys(['meta', 'scoreboard']), lets grab scoreboard
    for game in games:
         
         printer.pprint(game.keys())
         break


get_scoreboard()
 