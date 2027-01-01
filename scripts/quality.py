
import re
from datetime import datetime


def validate_dataset(data, rules):
    """
    Generic Data Quality Engine.
    Validates any dataset using configurable rules.
    """

    valid = []
    rejected = []

    seen_values = {
        field: set()
        for field in rules.get("unique", [])
    }

    for original_row in data:

        row = original_row.copy()
        reasons = []

        # 1. Required fields
        for field in rules.get("required", []):

            value = row.get(field)

            if value is None or str(value).strip() == "":
                reasons.append(f"Missing required field: {field}")

        # 2. Email validation
        for field in rules.get("email", []):

            value = row.get(field)

            if value is not None and str(value).strip():

                if not re.match(
                    r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
                    str(value).strip()
                ):
                    reasons.append(f"Invalid email format: {field}")

        # 3. Numeric validation
        for field in rules.get("numeric", []):

            value = row.get(field)

            try:
                number = float(value)

                if field in rules.get("integer", []):
                    if not number.is_integer():
                        raise ValueError()

                if field in rules.get("positive", []) and number <= 0:
                    reasons.append(f"Value must be positive: {field}")

            except (ValueError, TypeError):
                reasons.append(f"Invalid numeric value: {field}")

        # 4. Allowed values
        for field, allowed_values in rules.get("allowed", {}).items():

            value = row.get(field)

            if value is not None and str(value).strip():

                normalized_value = str(value).strip().title()

                if normalized_value not in allowed_values:
                    reasons.append(f"Invalid value for: {field}")

        # 5. Date validation
        for field, date_format in rules.get("dates", {}).items():

            value = row.get(field)

            try:
                datetime.strptime(str(value).strip(), date_format)

            except (ValueError, TypeError, AttributeError):
                reasons.append(f"Invalid date: {field}")

        # 6. Unique values
        for field in rules.get("unique", []):

            value = row.get(field)

            if value is None:
                continue

            value = str(value).strip()

            if not value:
                continue

            if value in seen_values[field]:
                reasons.append(f"Duplicate value: {field}")
            else:
                seen_values[field].add(value)

        # 7. Foreign key validation
        for field, reference_values in rules.get("foreign_keys", {}).items():

            value = row.get(field)

            if value is None or str(value).strip() not in reference_values:
                reasons.append(f"Unknown reference: {field}")

        # 8. Classification
        if reasons:
            row["rejection_reason"] = "; ".join(reasons)
            rejected.append(row)
        else:
            valid.append(row)

    return valid, rejected


def validate_customers(customers, rules):
    return validate_dataset(customers, rules)


def validate_products(products, rules):
    return validate_dataset(products, rules)


def validate_orders(orders, customers, products, rules):

    # Foreign key references
    customer_ids = {
        str(customer["customer_id"]).strip()
        for customer in customers
    }

    product_ids = {
        str(product["product_id"]).strip()
        for product in products
    }

    rules = rules.copy()

    rules["foreign_keys"] = {
        "customer_id": customer_ids,
        "product_id": product_ids
    }

    return validate_dataset(orders, rules)
