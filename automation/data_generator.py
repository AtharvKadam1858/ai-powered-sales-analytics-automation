import os
import random
from datetime import datetime, timedelta

import pandas as pd
from faker import Faker

fake = Faker("en_IN")
random.seed(42)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)


def generate_dataset():
    categories = {
        "Electronics": ["Laptop", "Smartphone", "Headphones", "Smartwatch", "Tablet"],
        "Fashion": ["T-Shirt", "Jeans", "Shoes", "Jacket", "Backpack"],
        "Home & Kitchen": ["Mixer", "Cookware Set", "Water Bottle", "Chair", "Lamp"],
        "Office Supplies": ["Notebook", "Printer", "Pen Set", "Desk Organizer", "Office Chair"],
        "Sports": ["Cricket Bat", "Football", "Yoga Mat", "Dumbbell Set", "Sports Shoes"],
    }

    regions = ["North", "South", "East", "West", "Central"]
    payment_methods = ["UPI", "Credit Card", "Debit Card", "Cash on Delivery", "Net Banking"]

    rows = []
    start_date = datetime(2025, 1, 1)

    for order_id in range(10001, 11501):
        category = random.choice(list(categories.keys()))
        product = random.choice(categories[category])

        quantity = random.randint(1, 8)
        unit_price = random.randint(500, 15000)
        discount_percent = random.choice([0, 5, 10, 15, 20])

        gross_sales = quantity * unit_price
        discount_amount = gross_sales * discount_percent / 100
        revenue = gross_sales - discount_amount
        cost = revenue * random.uniform(0.55, 0.82)
        profit = revenue - cost

        rows.append({
            "order_id": order_id,
            "order_date": (start_date + timedelta(days=random.randint(0, 540))).strftime("%Y-%m-%d"),
            "customer_name": fake.name(),
            "customer_city": fake.city(),
            "region": random.choice(regions),
            "category": category,
            "product_name": product,
            "quantity": quantity,
            "unit_price": unit_price,
            "discount_percent": discount_percent,
            "revenue": round(revenue, 2),
            "cost": round(cost, 2),
            "profit": round(profit, 2),
            "payment_method": random.choice(payment_methods),
            "order_status": random.choices(
                ["Delivered", "Cancelled", "Returned"],
                weights=[85, 8, 7]
            )[0],
        })

    df = pd.DataFrame(rows)

    df.loc[10, "customer_city"] = None
    df.loc[25, "payment_method"] = None
    df.loc[40, "profit"] = None
    df = pd.concat([df, df.iloc[[5, 18, 72]]], ignore_index=True)

    output_file = os.path.join(DATA_DIR, "raw_sales_data.csv")
    df.to_csv(output_file, index=False)

    print(f"Raw sales dataset created successfully: {output_file}")
    print(f"Total rows generated: {len(df)}")


if __name__ == "__main__":
    generate_dataset()