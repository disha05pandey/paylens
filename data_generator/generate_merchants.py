import random

import pandas as pd
from faker import Faker

NUM_MERCHANTS = 100
CATEGORIES = ["grocery", "food", "travel", "gaming", "electronics"]

fake = Faker("en_IN")
Faker.seed(42)
random.seed(42)

merchants = []

for i in range(1, NUM_MERCHANTS + 1):
    merchant = {
        "merchant_id": f"M{i:03d}",
        "company_name": fake.company(),
        "category": random.choice(CATEGORIES),
        "gst_id": random.choice([f"FAKEGST{i:05d}", None]),
        "location": fake.city(),
        "contact_number": fake.phone_number(),
        "business_email_id": fake.company_email(),
    }
    merchants.append(merchant)

merchants_df = pd.DataFrame(merchants)
merchants_df.to_csv("data/merchants.csv", index=False)

print(merchants_df.head())
print(merchants_df["category"].value_counts())