
import random
from pathlib import Path

import pandas as pd
from faker import Faker


# 1. INITIAL CONFIGURATION

fake = Faker()
Faker.seed(42)
random.seed(42)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_ROOT / "data" / "sample"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# 2. GENERATE CUSTOMER DATA

customers = []

countries = ["UAE", "USA", "UK", "India", "Germany", "France"]

for i in range(1, 1001):
    customers.append({
        "customer_id": f"C{i:04d}",
        "customer_name": fake.name(),
        "email": fake.email().lower(),
        "country": random.choice(countries),
        "registration_date": fake.date_between(
            start_date="-5y",
            end_date="today"
        )
    })

customers_df = pd.DataFrame(customers)

# Introduce missing values for data quality testing
customers_df.loc[10, "email"] = None
customers_df.loc[20, "country"] = None


# 3. GENERATE PRODUCT DATA

products = []

product_names = [
    "Laptop",
    "Mobile Phone",
    "Headphones",
    "Keyboard",
    "Mouse",
    "Monitor",
    "Tablet",
    "Smart Watch",
    "Camera",
    "Speaker"
]

for i in range(1, 101):
    products.append({
        "product_id": f"P{i:03d}",
        "product_name": random.choice(product_names),
        "category": random.choice([
            "Electronics",
            "Accessories",
            "Computers"
        ]),
        "price": round(random.uniform(20, 2000), 2)
    })

products_df = pd.DataFrame(products)


# 4. GENERATE TRANSACTION DATA

transactions = []

customer_ids = customers_df["customer_id"].tolist()
product_ids = products_df["product_id"].tolist()

for i in range(1, 5001):
    transactions.append({
        "transaction_id": f"T{i:06d}",
        "customer_id": random.choice(customer_ids),
        "product_id": random.choice(product_ids),
        "quantity": random.randint(1, 5),
        "transaction_date": fake.date_between(
            start_date="-2y",
            end_date="today"
        ),
        "payment_method": random.choice([
            "Credit Card",
            "Debit Card",
            "Cash",
            "Digital Wallet"
        ])
    })

transactions_df = pd.DataFrame(transactions)

# Introduce missing customer IDs
transactions_df.loc[15, "customer_id"] = None

# Introduce duplicate transaction records
duplicate_rows = transactions_df.sample(
    n=50,
    random_state=42
)

transactions_df = pd.concat(
    [transactions_df, duplicate_rows],
    ignore_index=True
)


# 5. SAVE DATASETS AS CSV

customers_df.to_csv(
    OUTPUT_DIR / "customers.csv",
    index=False
)

products_df.to_csv(
    OUTPUT_DIR / "products.csv",
    index=False
)

transactions_df.to_csv(
    OUTPUT_DIR / "transactions.csv",
    index=False
)


# 6. DISPLAY GENERATION SUMMARY

print("===================================")
print("RETAIL DATA GENERATION COMPLETED")
print("===================================")

print(f"Customers: {len(customers_df)}")
print(f"Products: {len(products_df)}")
print(f"Transactions: {len(transactions_df)}")

print(f"\nFiles saved in: {OUTPUT_DIR}")