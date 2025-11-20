import pandas as pd
import re

def cleaned_customer_order_data(customer_data, order_data):
    # remove duplicate customer values
    customer_data=customer_data.drop_duplicates(subset="customer_id")
    #Arrange name case
    customer_data["name"]=customer_data["name"].astype(str).str.strip().str.title().str.replace(r'^(mr|mrs|ms|smt|dr|prof|shri|miss).?', '', case=False, regex=True)
    
    customer_data["email"]=customer_data.apply(
        lambda row: f"{row['name'].lower().replace(' ', '')}@gmail.com"
        if pd.isna(row["email"]) else row["email"].lower(),
        axis=1
    )

    customer_data["phone"] = (
    customer_data["phone"]
    .astype(str)
    .str.replace(r"[^0-9]", "", regex=True)
)

    customer_data["phone"]= customer_data.apply(
        lambda row: "00000000000" if pd.isna(row["phone"]) else row["phone"],
        axis=1
    )
    customer_data["phone"]=customer_data.apply(
        lambda row: f"({row["phone"][:3]}) {row["phone"][3:6]}-{row["phone"][6:10]}"
        if len(row["phone"]) >= 10 else row["phone"],
        axis = 1
    )

    customer_data["registration_date"]= pd.to_datetime(customer_data["registration_date"], errors='coerce')

    order_data["order_amount"]= pd.to_numeric(order_data["order_amount"], errors='coerce')
    order_data["order_date"]= pd.to_datetime(order_data["order_date"], errors='coerce')

    final_df = pd.merge(customer_data, order_data, on="customer_id", how="left")

    return customer_data, order_data, final_df
                                             
