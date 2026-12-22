import time
import requests

base_url = "https://catalog." + "onliner.by"
endpoint = "/sdapi/catalog.api/search/products"
url = base_url + endpoint

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML,"
        " like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": "application/json",
}

page = 1
ram_list = []

while True:
  params = {
      "query": "оперативная память",
      "schemas[]": "dram",
      "page": page,
      "limit": 30,
  }

  response = requests.get(url, params=params, headers=headers)
  if response.status_code != 200:
    break

  data = response.json()
  products = data.get("products", [])
  if not products:
    break

  for item in products:
    full_name = item.get("full_name", "")
    description = item.get("description", "")
    prices = item.get("prices")

    if not prices or not prices.get("price_min"):
      continue

    info_text = f"{full_name} {description}".lower()
    is_ddr4 = "ddr4" in info_text
    is_16gb = any(tag in info_text for tag in ["16gb", "16гб"])

    if is_16gb and is_ddr4:
      min_price = float(prices["price_min"]["amount"])
      currency = prices["price_min"]["currency"]
      price_gb = round(min_price / 16, 2)

      ram_list.append({
          "name": full_name,
          "min_price": min_price,
          "price_gb": price_gb,
          "currency": currency,
      })

  break

ram_list.sort(key=lambda x: x["min_price"])
ram_list = ram_list[:5]

print(f"Найдено позиций: {len(ram_list)}")
for i, ram in enumerate(ram_list, start=1):
  print(
      f"{i}. {ram['name']} | {ram['min_price']} {ram['currency']} |"
      f" {ram['price_gb']} {ram['currency']}/ГБ"
  )
