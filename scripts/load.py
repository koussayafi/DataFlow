
import csv
import os


def load_data(data, file_name, folder="processed"):

    directory = os.path.join("data", folder)

    os.makedirs(directory, exist_ok=True)

    if not data:
        print(f"[LOAD] No data to save: {file_name}")
        return

    file_path = os.path.join(directory, file_name)

    fieldnames = list(data[0].keys())

    with open(file_path, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(data)

    print(
        f"[LOAD] {folder}/{file_name}: "
        f"{len(data)} rows saved"
    )

def load_to_postgres(connection, customers, products, orders):

    cursor = connection.cursor()

    try:

        # 1. Load customers
        customer_query = """
            INSERT INTO staging.customers
            (customer_id, first_name, last_name, email, country)
            VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT (customer_id)
            DO UPDATE SET
                first_name = EXCLUDED.first_name,
                last_name = EXCLUDED.last_name,
                email = EXCLUDED.email,
                country = EXCLUDED.country;
        """

        customer_values = [
            (
                int(c["customer_id"]),
                c["first_name"],
                c["last_name"],
                c["email"],
                c["country"]
            )
            for c in customers
        ]

        cursor.executemany(customer_query, customer_values)

        print(f"[POSTGRES] Customers loaded: {len(customers)}")


        # 2. Load products
        product_query = """
            INSERT INTO staging.products
            (product_id, product_name, category, price)
            VALUES (%s, %s, %s, %s)
            ON CONFLICT (product_id)
            DO UPDATE SET
                product_name = EXCLUDED.product_name,
                category = EXCLUDED.category,
                price = EXCLUDED.price;
        """

        product_values = [
            (
                int(p["product_id"]),
                p["product_name"],
                p["category"],
                p["price"]
            )
            for p in products
        ]

        cursor.executemany(product_query, product_values)

        print(f"[POSTGRES] Products loaded: {len(products)}")


        # 3. Load orders
        order_query = """
            INSERT INTO staging.orders
            (order_id, customer_id, product_id, quantity,
             unit_price, order_date, status, total_amount)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (order_id)
            DO UPDATE SET
                customer_id = EXCLUDED.customer_id,
                product_id = EXCLUDED.product_id,
                quantity = EXCLUDED.quantity,
                unit_price = EXCLUDED.unit_price,
                order_date = EXCLUDED.order_date,
                status = EXCLUDED.status,
                total_amount = EXCLUDED.total_amount;
        """

        order_values = [
            (
                int(o["order_id"]),
                int(o["customer_id"]),
                int(o["product_id"]),
                o["quantity"],
                o["unit_price"],
                o["order_date"],
                o["status"],
                o["total_amount"]
            )
            for o in orders
        ]

        cursor.executemany(order_query, order_values)

        print(f"[POSTGRES] Orders loaded: {len(orders)}")

        connection.commit()

        print("[POSTGRES] All data successfully loaded!")

    except Exception:

        connection.rollback()
        raise

    finally:

        cursor.close()
