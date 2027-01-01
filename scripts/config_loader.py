
import json
import os


def load_config(config_path="config/datasets.json"):
    """
    Load dataset configurations from a JSON file.
    """

    if not os.path.exists(config_path):
        raise FileNotFoundError(
            f"Configuration file not found: {config_path}"
        )

    with open(config_path, "r", encoding="utf-8") as file:
        config = json.load(file)

    if not isinstance(config, dict):
        raise ValueError(
            "Configuration must be a JSON object."
        )

    print(
        f"[CONFIG] {len(config)} dataset configurations loaded"
    )

    return config


def get_dataset_config(config, dataset_name):
    """
    Return configuration for one dataset.
    """

    if dataset_name not in config:
        raise ValueError(
            f"No configuration found for dataset: {dataset_name}"
        )

    return config[dataset_name]
