import requests 

url = "https://api.frankfurter.dev/v1/latest?base=GBP&symbols=USD,EUR,CNY"
reply = requests.get(url, timeout=10)
print(reply.status_code)
print(reply.json())

data = reply.json()
print(data)

usd = data["rates"]["USD"]
print(usd)

#steel price in USD turn to GBP
price_usd = 1.05
price_gbp = price_usd / usd
print("Steel costs", round(price_gbp, 3), "pounds per kg")
