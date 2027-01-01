
import csv
import os


def extract_data(file_path):

    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )

    data = []

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:

        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError(
                f"No columns found in {file_path}"
            )

        for row in reader:
            data.append(row)

    print(
        f"[EXTRACT] {os.path.basename(file_path)}: "
        f"{len(data)} rows extracted"
    )

    return data


def extract_all_csv(folder_path="data/raw"):

    if not os.path.isdir(folder_path):
        raise NotADirectoryError(
            f"Folder not found: {folder_path}"
        )

    datasets = {}

    for file_name in os.listdir(folder_path):

        if file_name.lower().endswith(".csv"):

            file_path = os.path.join(
                folder_path,
                file_name
            )

            dataset_name = os.path.splitext(file_name)[0]

            datasets[dataset_name] = extract_data(file_path)

    print(f"\n[EXTRACT] {len(datasets)} CSV files extracted")

    return datasets
