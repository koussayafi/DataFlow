
import re
from datetime import datetime


def validate_customers(customers):

    valid = []
    rejected = []
    seen_ids = set()

    for customer in customers:

        reasons = []

        customer_id = customer["customer_id"].strip()
        email = customer["email"].strip()
        first_name = customer["first_name"].strip()
        last_name = customer["last_name"].strip()

        # 1. Vérifier les champs obligatoires
        if not customer_id:
            reasons.append("Missing customer ID")

        if not first_name or not last_name:
            reasons.append("Missing customer name")

        if not email:
            reasons.append("Missing email")

        # 2. Vérifier le format de l'email
        elif not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
            reasons.append("Invalid email format")

        # 3. Vérifier les doublons
        if customer_id:

            if customer_id in seen_ids:
                reasons.append("Duplicate customer ID")

            else:
                seen_ids.add(customer_id)

        # Classer les données
        if reasons:

            customer["rejection_reason"] = "; ".join(reasons)
            rejected.append(customer)

        else:
            valid.append(customer)

    return valid, rejected


def validate_products(products):

    valid = []
    rejected = []
    seen_ids = set()

    for product in products:

        reasons = []

        product_id = product["product_id"].strip()

        # Vérifier les informations obligatoires
        if not product_id:
            reasons.append("Missing product ID")

        if not product["product_name"].strip():
            reasons.append("Missing product name")

        if not product["category"].strip():
            reasons.append("Missing category")

        # Vérifier le prix
        try:
            price = float(product["price"])

            if price <= 0:
                reasons.append("Price must be positive")

        except (ValueError, TypeError):
            reasons.append("Invalid product price")

        # Vérifier les doublons
        if product_id:

            if product_id in seen_ids:
                reasons.append("Duplicate product ID")

            else:
                seen_ids.add(product_id)

        if reasons:

            product["rejection_reason"] = "; ".join(reasons)
            rejected.append(product)

        else:
            valid.append(product)

    return valid, rejected


def validate_orders(orders, customers, products):

    valid = []
    rejected = []
    seen_ids = set()

    # Récupérer les identifiants existants
    customer_ids = {
        customer["customer_id"]
        for customer in customers
    }

    product_ids = {
        product["product_id"]
        for product in products
    }

    allowed_statuses = {
        "Completed",
        "Pending",
        "Cancelled"
    }

    for order in orders:

        reasons = []

        order_id = order["order_id"].strip()
        customer_id = order["customer_id"].strip()
        product_id = order["product_id"].strip()

        # Vérifier les identifiants
        if not order_id:
            reasons.append("Missing order ID")

        if order_id in seen_ids and order_id:
            reasons.append("Duplicate order ID")

        elif order_id:
            seen_ids.add(order_id)

        # Vérifier les relations
        if customer_id not in customer_ids:
            reasons.append("Unknown customer ID")

        if product_id not in product_ids:
            reasons.append("Unknown product ID")

        # Vérifier la quantité
        try:
            quantity = int(order["quantity"])

            if quantity <= 0:
                reasons.append("Invalid quantity")

        except (ValueError, TypeError):
            reasons.append("Invalid quantity")

        # Vérifier le prix
        try:
            price = float(order["unit_price"])

            if price <= 0:
                reasons.append("Invalid unit price")

        except (ValueError, TypeError):
            reasons.append("Invalid unit price")

        # Vérifier la date
        try:
            datetime.strptime(order["order_date"], "%Y-%m-%d")

        except ValueError:
            reasons.append("Invalid order date")

        # Vérifier le statut
        if order["status"].strip().title() not in allowed_statuses:
            reasons.append("Invalid order status")

        if reasons:

            order["rejection_reason"] = "; ".join(reasons)
            rejected.append(order)

        else:
            valid.append(order)

    return valid, rejected
