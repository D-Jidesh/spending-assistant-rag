"""seed_demo_data.py

Your local Banking API uses H2 in-memory, so all data disappears when you
restart it. Run this script after every restart to get sample data.

    python seed_demo_data.py

It registers the demo user (if needed), logs in, and posts sample
transactions dated relative to today, so "this month" always has data.
"""
import os
from datetime import date, timedelta

import requests
from dotenv import load_dotenv

load_dotenv()

BASE = os.getenv("BANKING_API_URL", "http://localhost:8080/api/v1")
EMAIL = os.getenv("BANKING_EMAIL", "demo@example.com")
PASSWORD = os.getenv("BANKING_PASSWORD", "Demo@12345")

# (days ago, description, amount, type, category)
SAMPLE = [
    (2, "Monthly salary", 85000, "CREDIT", "SALARY"),
    (1, "Swiggy dinner", 640, "DEBIT", "FOOD"),
    (3, "Zomato lunch", 380, "DEBIT", "FOOD"),
    (4, "Grocery store", 2450, "DEBIT", "FOOD"),
    (5, "Uber to office", 320, "DEBIT", "TRANSPORT"),
    (6, "Metro recharge", 500, "DEBIT", "TRANSPORT"),
    (7, "Electricity bill", 1850, "DEBIT", "UTILITIES"),
    (8, "Internet bill", 999, "DEBIT", "UTILITIES"),
    (9, "Amazon shopping", 4200, "DEBIT", "SHOPPING"),
    (10, "Movie tickets", 700, "DEBIT", "ENTERTAINMENT"),
    (12, "Pharmacy", 560, "DEBIT", "HEALTHCARE"),
    (35, "Monthly salary", 85000, "CREDIT", "SALARY"),
    (36, "Grocery store", 2100, "DEBIT", "FOOD"),
    (38, "Flipkart shopping", 6800, "DEBIT", "SHOPPING"),
    (40, "Cab rides", 1150, "DEBIT", "TRANSPORT"),
]


def main():
    # Register. If the user already exists the API returns an error; that is fine.
    requests.post(f"{BASE}/auth/register", json={
        "fullName": "Demo User", "email": EMAIL, "password": PASSWORD,
    }, timeout=10)

    resp = requests.post(f"{BASE}/auth/login", json={"email": EMAIL, "password": PASSWORD}, timeout=10)
    resp.raise_for_status()
    headers = {"Authorization": f"Bearer {resp.json()['token']}"}

    today = date.today()
    for days_ago, desc, amount, typ, cat in SAMPLE:
        body = {
            "description": desc,
            "amount": amount,
            "type": typ,
            "category": cat,
            "transactionDate": (today - timedelta(days=days_ago)).isoformat() + "T10:00:00",
        }
        r = requests.post(f"{BASE}/transactions", json=body, headers=headers, timeout=10)
        r.raise_for_status()
    print(f"Seeded {len(SAMPLE)} transactions for {EMAIL}")


if __name__ == "__main__":
    main()
