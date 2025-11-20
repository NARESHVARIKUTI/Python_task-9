from pymongo import MongoClient
import pandas as pd

def extract_mongo_data():
    client = MongoClient("mongodb://localhost:27017/")
    db = client["etl_connecter"]
    
    customer_data = pd.DataFrame(list(db["customer_data"].find({})))
    order_data = pd.DataFrame(list(db["order_data"].find({})))
    
    return customer_data, order_data


# Simple Test Execution
customer_data, order_data = extract_mongo_data()

print(customer_data.head())
print(order_data.head())
