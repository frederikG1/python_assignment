from dotenv import load_dotenv, set_key
import os
import argparse
import requests

load_dotenv()

parser = argparse.ArgumentParser()

parser.add_argument("--key", type=str)
parser.add_argument("amount", type=float, nargs="?")
parser.add_argument("from_currency", nargs="?")
parser.add_argument("to_currency", nargs="?")

args = parser.parse_args()

if args.key:
    set_key(".env", "API_KEY", args.key)
    print(f"API key has been saved")
else:
    api_key = os.getenv("API_KEY")

    if not api_key:
        print("There is no API key. Please run the following:")
        print("python valutaconvert.py --key INSERT_API_HERE")
    elif not args.amount or not args.from_currency or not args.to_currency:
        print("To convert currenct, please insert amount (e.g. 100) and currency FROM (e.g. USD) and curreny TO (e.g. DKK). Example on following line:")
        print("python valutaconvert.py 100 USD DKK")
    else:
        url = f"https://v6.exchangerate-api.com/v6/{api_key}/pair/{args.from_currency}/{args.to_currency}/{args.amount}"
        res = requests.get(url)
        data = res.json()
        print(f"{args.amount} {args.from_currency} = {data['conversion_result']} {args.to_currency}")