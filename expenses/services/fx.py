# expenses/services/fx.py

import requests

def convert_currency(amount, from_currency, to_currency):
    """
    Placeholder for a real currency conversion API call.
    For now, it just returns the same amount.
    """
    # In a real app:
    # try:
    #     response = requests.get(f"https://api.exchangerate-api.com/v4/latest/{from_currency}")
    #     response.raise_for_status()
    #     rates = response.json().get('rates', {})
    #     rate = rates.get(to_currency, 1)
    #     return amount * rate
    # except requests.RequestException:
    #     return amount # Fallback
    print(f"DEBUG: Faking currency conversion from {from_currency} to {to_currency}.")
    return amount