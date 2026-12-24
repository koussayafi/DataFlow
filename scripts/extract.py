
import csv
import os


def extract_data(file_name):

    file_path = os.path.join(
        "data",
        "raw",
        file_name
    )

    data = []

    with open(file_path, "r", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:
            data.append(row)

    print(f"[EXTRACT] {file_name}: {len(data)} rows extracted")

    return data


if __name__ == "__main__":

    customers = extract_data("customers.csv")
    products = extract_data("products.csv")
    orders = extract_data("orders.csv")
