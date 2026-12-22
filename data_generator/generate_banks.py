import pandas as pd 

banks = [
    {"bank_id": "B01", "bank_name": "State Bank of India", "bank_location": "Mumbai"},
    {"bank_id": "B02", "bank_name": "HDFC Bank", "bank_location": "Delhi"},
    {"bank_id": "B03", "bank_name": "ICICI Bank", "bank_location": "Bangalore"},
    {"bank_id": "B04", "bank_name": "Axis Bank", "bank_location": "Chennai"},
    {"bank_id": "B05", "bank_name": "Kotak Mahindra Bank", "bank_location": "Kolkata"},
    {"bank_id": "B06", "bank_name": "Punjab National Bank", "bank_location": "Hyderabad"},
    {"bank_id": "B07", "bank_name": "Bank of Baroda", "bank_location": "Pune"}
]

banks_df=pd.DataFrame(banks)

banks_df.to_csv("data/banks.csv", index=False)
print(banks_df)