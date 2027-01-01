
from datetime import datetime


def detect_type(values):

    values = [
        str(value).strip()
        for value in values
        if value is not None and str(value).strip() != ""
    ]

    if not values:
        return "Unknown"

    # Integer
    try:
        for value in values:
            int(value)
        return "Integer"
    except ValueError:
        pass

    # Numeric
    try:
        for value in values:
            float(value)
        return "Numeric"
    except ValueError:
        pass

    # Date
    date_formats = [
        "%Y-%m-%d",
        "%d/%m/%Y",
        "%Y/%m/%d"
    ]

    for date_format in date_formats:
        try:
            for value in values:
                datetime.strptime(value, date_format)
            return "Date"
        except ValueError:
            continue

    # Boolean
    boolean_values = {"true", "false", "yes", "no"}

    if all(value.lower() in boolean_values for value in values):
        return "Boolean"

    return "String"


def profile_dataset(data):

    if not data:
        return {}

    columns = data[0].keys()

    profile = {}

    for column in columns:

        values = [row.get(column) for row in data]

        non_empty = [
            value for value in values
            if value is not None and str(value).strip() != ""
        ]

        profile[column] = {
            "type": detect_type(values),
            "missing": len(values) - len(non_empty),
            "distinct": len(set(str(v) for v in non_empty)),
            "samples": non_empty[:3]
        }

    return profile


def print_profile(dataset_name, profile):

    print(f"\n========== SCHEMA: {dataset_name} ==========")

    for column, info in profile.items():

        print(f"\nColumn: {column}")
        print(f"Type: {info['type']}")
        print(f"Missing values: {info['missing']}")
        print(f"Distinct values: {info['distinct']}")
        print(f"Samples: {info['samples']}")
