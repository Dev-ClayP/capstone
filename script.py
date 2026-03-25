import csv
from faker import Faker
import random

fake = Faker()

def generate_customer_data(num_records):
    customers = []

    for i in range(num_records):
        customer = {
            "id": i + 1,
            "first_name": fake.first_name(),
            "last_name": fake.last_name(),
            "email": fake.email(),
            "phone": fake.phone_number(),
            "address": fake.street_address(),
            "city": fake.city(),
            "state": fake.state(),
            "zip_code": fake.zipcode(),
            "date_of_birth": fake.date_of_birth(minimum_age=18, maximum_age=80),
        }
        customers.append(customer)

    return customers

def save_to_csv(filename, data):
    if not data:
        return

    keys = data[0].keys()

    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=keys)
        writer.writeheader()
        writer.writerows(data)

if __name__ == "__main__":
    num_records = 3000  # change this to generate more/less data
    filename = "fake_customers.csv"

    customer_data = generate_customer_data(num_records)
    save_to_csv(filename, customer_data)

    print(f"{num_records} fake customer records saved to {filename}")
