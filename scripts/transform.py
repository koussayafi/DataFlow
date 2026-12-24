
def transform_customers(customers):

    transformed_customers = []

    for customer in customers:

        # Nettoyer les espaces
        customer["first_name"] = customer["first_name"].strip().title()
        customer["last_name"] = customer["last_name"].strip().title()

        # Uniformiser le pays
        customer["country"] = customer["country"].strip().title()

        # Uniformiser l'email
        customer["email"] = customer["email"].strip().lower()

        # Vérifier les données obligatoires
        if not customer["customer_id"]:
            continue

        if not customer["email"]:
            continue

        transformed_customers.append(customer)

    print(
        f"[TRANSFORM] Customers: "
        f"{len(customers)} -> {len(transformed_customers)}"
    )

    return transformed_customers


def transform_products(products):

    transformed_products = []

    for product in products:

        product["product_name"] = product["product_name"].strip().title()
        product["category"] = product["category"].strip().title()

        # Convertir le prix en nombre décimal
        product["price"] = float(product["price"])

        if product["price"] <= 0:
            continue

        transformed_products.append(product)

    print(
        f"[TRANSFORM] Products: "
        f"{len(products)} -> {len(transformed_products)}"
    )

    return transformed_products


def transform_orders(orders):

    transformed_orders = []

    for order in orders:

        order["quantity"] = int(order["quantity"])
        order["unit_price"] = float(order["unit_price"])

        order["status"] = order["status"].strip().title()

        # Calculer le montant de la commande
        order["total_amount"] = (
            order["quantity"] * order["unit_price"]
        )

        if order["quantity"] <= 0:
            continue

        if order["unit_price"] <= 0:
            continue

        transformed_orders.append(order)

    print(
        f"[TRANSFORM] Orders: "
        f"{len(orders)} -> {len(transformed_orders)}"
    )

    return transformed_orders
