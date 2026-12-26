import argparse
import csv
import json
import logging
from pathlib import Path


def load_json(file_path):
    with file_path.open("r", encoding="utf-8") as file:
        return json.load(file)


def validate_data(data):
    if not isinstance(data, dict):
        raise ValueError("JSON root must be an object")

    if "account_id" not in data:
        raise ValueError("Missing account_id")

    if not isinstance(data.get("products"), list):
        raise ValueError("products must be a list")

    for product in data["products"]:
        if not isinstance(product, dict):
            raise ValueError("Each product must be an object")

        required = ["product_id", "product_name", "status"]

        for field in required:
            if field not in product:
                raise ValueError(f"Missing product field: {field}")

        if not isinstance(product.get("offers", []), list):
            raise ValueError("offers must be a list")

        for offer in product.get("offers", []):
            if not isinstance(offer, dict):
                raise ValueError("Each offer must be an object")

            for field in ["offer_id", "offer_name", "status"]:
                if field not in offer:
                    raise ValueError(f"Missing offer field: {field}")


def analyse_products(data):
    products = data["products"]

    active_products = [
        product
        for product in products
        if product["status"] == "ACTIVE"
    ]

    return {
        "total_products": len(products),
        "active_products": len(active_products)
    }


def export_csv(data, output_file):
    fields = [
        "account_id",
        "product_id",
        "product_name",
        "product_status",
        "offer_id",
        "offer_name",
        "offer_status"
    ]

    with output_file.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

        for product in data["products"]:
            offers = product.get("offers", [])

            for offer in offers:
                writer.writerow({
                    "account_id": data["account_id"],
                    "product_id": product["product_id"],
                    "product_name": product["product_name"],
                    "product_status": product["status"],
                    "offer_id": offer["offer_id"],
                    "offer_name": offer["offer_name"],
                    "offer_status": offer["status"]
                })


def main():
    parser = argparse.ArgumentParser(
        description="Billing JSON Analyser"
    )

    parser.add_argument("filename")

    args = parser.parse_args()

    input_file = Path(args.filename)

    output_dir = Path("output")
    log_dir = Path("logs")

    output_dir.mkdir(exist_ok=True)
    log_dir.mkdir(exist_ok=True)

    logging.basicConfig(
        filename=log_dir / "application.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    logging.info("Application started")

    try:
        data = load_json(input_file)

        validate_data(data)

        logging.info("JSON loaded and validated successfully")

        summary = analyse_products(data)

        print("Account ID:", data["account_id"])
        print("Total Products:", summary["total_products"])
        print("Active Products:", summary["active_products"])

        output_file = output_dir / "products_report.csv"

        export_csv(data, output_file)

        logging.info("CSV report generated successfully")

        print("CSV report created:", output_file)

    except FileNotFoundError:
        logging.error("Input JSON file not found")
        print("ERROR: Input JSON file not found")

    except json.JSONDecodeError:
        logging.exception("Invalid JSON format")
        print("ERROR: Invalid JSON format")

    except ValueError as error:
        logging.error("Validation failed: %s", error)
        print("ERROR:", error)

    finally:
        logging.info("Application finished")


if __name__ == "__main__":
    main()
    