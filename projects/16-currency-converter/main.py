#step 1- install and import get from requests and prettyprinter from pprint
from requests import get
from pprint import PrettyPrinter

#step 2 - grab api key from a  BASE_URL website
BASE_URL = "https://v6.exchangerate-api.com/v6/"
API_KEY = "b7ed9885333694b62c41a81e"

# step 3- get list of all currency and display it
printer = PrettyPrinter() # provide nicely output for json ( a dictionary that returns to us when we sent a request)


# step 4- get the currency
def get_currencies():
    endpoint = f"{API_KEY}/latest/USD" #QUERYPARAMETER: parameter of data we send to the url
    url = BASE_URL + endpoint
    data = get(url).json()
    #printer.pprint(data.keys())
    
    data = list(data.items())
    data.sort()

    return data

# step 5- write another function which displays in much nicer format
def print_currencies(currencies):
    for currency in currencies:
        name = currency["currencyName"]
        _id = currency["id"]

        symbol = currency.get("currencySymbol", "")
        print(f"{_id} - {name} - {symbol}")

# step 6 - a function to get exchange rate
def exchange_rate(currency1, currency2):



    data = get_currencies()
    printer.pprint(data)
