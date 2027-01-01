
def transform_dataset(data, rules, dataset_name="Dataset"):
    """
    Generic Transformation Engine.
    Applies configurable transformations to any dataset.
    """

    transformed_data = []

    for index, original_row in enumerate(data, start=1):

        row = original_row.copy()

        try:

            # 1. Remove unnecessary spaces
            for field in rules.get("strip", []):
                if row.get(field) is not None:
                    row[field] = str(row[field]).strip()

            # 2. Title Case
            for field in rules.get("title", []):
                if row.get(field) is not None:
                    row[field] = str(row[field]).strip().title()

            # 3. Lowercase
            for field in rules.get("lower", []):
                if row.get(field) is not None:
                    row[field] = str(row[field]).strip().lower()

            # 4. Uppercase
            for field in rules.get("upper", []):
                if row.get(field) is not None:
                    row[field] = str(row[field]).strip().upper()

            # 5. Convert data types
            for field, data_type in rules.get("convert", {}).items():

                value = row.get(field)

                if value is None or str(value).strip() == "":
                    raise ValueError(f"Empty value in {field}")

                if data_type == "integer":
                    row[field] = int(value)

                elif data_type == "float":
                    row[field] = float(value)

                elif data_type == "string":
                    row[field] = str(value)

                else:
                    raise ValueError(
                        f"Unsupported type '{data_type}' for {field}"
                    )

            # 6. Calculate new columns
            for new_field, calculation in rules.get(
                "calculations", {}
            ).items():

                operation = calculation["operation"]
                fields = calculation["fields"]

                if operation == "multiply":

                    result = 1

                    for field in fields:
                        result *= float(row[field])

                    row[new_field] = result

                elif operation == "add":

                    row[new_field] = sum(
                        float(row[field]) for field in fields
                    )

                else:
                    raise ValueError(
                        f"Unsupported calculation: {operation}"
                    )

            transformed_data.append(row)

        except (ValueError, TypeError, KeyError) as error:

            raise ValueError(
                f"Transformation failed in {dataset_name}, "
                f"row {index}: {error}"
            ) from error

    print(
        f"[TRANSFORM] {dataset_name}: "
        f"{len(data)} -> {len(transformed_data)}"
    )

    return transformed_data


def transform_customers(customers, rules):
    return transform_dataset(
        customers,
        rules,
        "Customers"
    )


def transform_products(products, rules):
    return transform_dataset(
        products,
        rules,
        "Products"
    )


def transform_orders(orders, rules):
    return transform_dataset(
        orders,
        rules,
        "Orders"
    )
