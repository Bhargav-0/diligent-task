import sqlite3
from pathlib import Path

import pandas as pd

BASE_DIR = Path(".")
DB_PATH = BASE_DIR / "ecom.db"

CSV_FILES = {
    "customers": BASE_DIR / "customers.csv",
    "products": BASE_DIR / "products.csv",
    "orders": BASE_DIR / "orders.csv",
    "order_items": BASE_DIR / "order_items.csv",
    "reviews": BASE_DIR / "reviews.csv",
}


def ensure_files_exist():
    missing = [str(path) for path in CSV_FILES.values() if not path.exists()]
    if missing:
        raise FileNotFoundError(f"Missing CSV files: {', '.join(missing)}")


def create_tables(conn: sqlite3.Connection):
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS customers (
            customer_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            country TEXT NOT NULL
        )
        """
    )
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS products (
            product_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL
        )
        """
    )
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS orders (
            order_id TEXT PRIMARY KEY,
            customer_id TEXT NOT NULL,
            order_date TEXT NOT NULL,
            total_amount REAL NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        )
        """
    )
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS order_items (
            order_item_id TEXT PRIMARY KEY,
            order_id TEXT NOT NULL,
            product_id TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            subtotal REAL NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
        """
    )
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS reviews (
            review_id TEXT PRIMARY KEY,
            customer_id TEXT NOT NULL,
            product_id TEXT NOT NULL,
            rating INTEGER NOT NULL,
            review_text TEXT NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
        """
    )
    conn.commit()


def load_csv_to_sql(conn: sqlite3.Connection, table_name: str, csv_path: Path):
    df = pd.read_csv(csv_path)
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    print(f"Loaded {len(df)} rows into {table_name}")


def main():
    ensure_files_exist()

    with sqlite3.connect(DB_PATH) as conn:
        create_tables(conn)
        for table, csv_path in CSV_FILES.items():
            load_csv_to_sql(conn, table, csv_path)

    print(f"Ingestion complete. Database created at {DB_PATH.resolve()}")


if __name__ == "__main__":
    main()

