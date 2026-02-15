from kafka_publisher import send
from mongo_connection import load_data, store_data

def main():
    #store_data()
    data = load_data()
    for item in data:
        send(item)

if __name__ == '__main__':
    main()