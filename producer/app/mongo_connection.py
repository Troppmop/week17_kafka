import json

from pymongo import MongoClient

mongo = MongoClient(host='localhost', port=27017)

db = mongo['kafka_test']

collection = db['suspicious_customers']

def store_data():
    with open('suspicious_customers_orders.json') as file:
        customers = json.loads(file.read())

    collection.insert_many(customers)

def load_data():
    data = collection.find()
    return data