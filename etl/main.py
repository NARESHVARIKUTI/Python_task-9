from extract import extract_mongo_data
from transform import cleaned_customer_order_data


def main():

    print("➡ Extracting data from MongoDB...")
    customer_df, order_df = extract_mongo_data()

    print("➡ Cleaning and transforming data...")
    clean_customer_df, clean_order_df, final_df = cleaned_customer_order_data(customer_df, order_df)

  

    

