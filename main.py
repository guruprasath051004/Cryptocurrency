import requests
import csv
from datetime import datetime

# --- Configuration ---
LIMIT = 10
OUTPUT_FILE = f"coinmarketcap_api_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
FIELD_NAMES = ['Rank', 'Name', 'Symbol', 'Price (USD)', 'Change (24h)', 'Market Cap']

# --- Fetch data ---
def fetch_top_cryptos(limit=LIMIT):
    url = 'https://api.coinmarketcap.com/data-api/v3/cryptocurrency/listing'
    params = {
        'start': 1,
        'limit': limit,
        'sortBy': 'market_cap',
        'sortType': 'desc',
        'convert': 'USD',
        'cryptoType': 'all',
        'tagType': 'all',
        'audited': 'false'
    }
    headers = {
        'User-Agent': 'Mozilla/5.0',
        'Accept': 'application/json',
    }

    response = requests.get(url, params=params, headers=headers, timeout=15)
    response.raise_for_status()
    data = response.json().get('data', {}).get('cryptoCurrencyList', [])
    results = []

    for idx, coin in enumerate(data, start=1):
        name = coin.get('name', 'N/A')
        symbol = coin.get('symbol', 'N/A')
        quotes = coin.get('quotes', [])
        quote = quotes[0] if quotes else {}
        price = quote.get('price', 0)
        change_24h = quote.get('percentChange24h', 0)
        market_cap = quote.get('marketCap', 0)

        results.append({
            'Rank': idx,
            'Name': name,
            'Symbol': symbol,
            'Price (USD)': f"${price:,.2f}",
            'Change (24h)': f"{change_24h:.2f}%",
            'Market Cap': f"${market_cap:,.0f}"
        })

    return results

# --- Save to CSV ---
def save_to_csv(data, filename, fieldnames):
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
    print(f"✅ Saved {len(data)} entries to '{filename}'.")

# --- Main ---
if __name__ == "__main__":
    crypto_data = fetch_top_cryptos(limit=LIMIT)
    save_to_csv(crypto_data, OUTPUT_FILE, FIELD_NAMES)
