from datetime import date

import pandas as pd
from faker import Faker

NUM_USERS = 1000

fake = Faker("en_IN")   # Indian-style names and phone numbers
Faker.seed(42)          # same fake data on every run

users = []

for i in range(1, NUM_USERS + 1):
    user = {
        "user_id": f"U{i:04d}",
        "username": fake.name(),
        "contact_number": fake.phone_number(),
        "email_id": fake.email(),
        "city": fake.city(),
        "registration_date": fake.date_between(
            start_date=date(2024, 1, 1),
            end_date=date(2026, 11, 30),
        ),
    }
    users.append(user)

users_df = pd.DataFrame(users)
users_df.to_csv("data/users.csv", index=False)

print(users_df.head())
print(f"Saved {len(users_df)} users")