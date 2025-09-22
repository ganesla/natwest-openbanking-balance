# main.py

import requests
import json
from config import CLIENT_ID, CLIENT_SECRET, REDIRECT_URI, AUTH_URL, BALANCE_API_URL, SCOPE

def get_access_token():
    try:
        print("[*] Requesting access token")

        headers = {
            'Content-Type': 'application/x-www-form-urlencoded'
        }

        data = {
            'grant_type': 'client_credentials',
            'scope': SCOPE,
            'client_id': CLIENT_ID,
            'client_secret': CLIENT_SECRET,
        }

        response = requests.post(AUTH_URL, headers=headers, data=data)

        if response.status_code == 200:
            token_data = response.json()
            return token_data['access_token']
        else:
            print(f"[!] Failed to obtain token: {response.status_code}")
            print(response.text)
            return None

    except Exception as e:
        print(f"[!] Error while fetching access token: {str(e)}")
        return None


def get_balances(access_token):
    try:
        print("[*] Fetching account balances")

        headers = {
            'Authorization': f'Bearer {access_token}',
            'Accept': 'application/json'
        }

        response = requests.get(BALANCE_API_URL, headers=headers)

        if response.status_code == 200:
            data = response.json()
            balances = data.get("Data", {}).get("Balance", [])
            print("\n== Account Balances ==")
            for b in balances:
                amount = b["Amount"]["Amount"]
                currency = b["Amount"]["Currency"]
                account_id = b.get("AccountId", "N/A")
                print(f"- Account ID: {account_id} | Balance: {amount} {currency}")
        else:
            print(f"[!] Failed to fetch balances: {response.status_code}")
            print(response.text)

    except Exception as e:
        print(f"[!] Error fetching balances: {str(e)}")


if __name__ == "__main__":
    token = get_access_token()
    if token:
        get_balances(token)

