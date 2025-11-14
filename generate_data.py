import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(42)

OUTPUT_DIR = Path(".")

NUM_CUSTOMERS = 80
NUM_PRODUCTS = 60
NUM_ORDERS = 90
MIN_ORDER_ITEMS = 1
MAX_ORDER_ITEMS = 5
NUM_REVIEWS = 100

FIRST_NAMES = [
    "Aarav",
    "Liam",
    "Noah",
    "Olivia",
    "Emma",
    "Sophia",
    "Mia",
    "Isabella",
    "Ethan",
    "Mason",
    "Lucas",
    "Elijah",
    "Amelia",
    "Harper",
    "Evelyn",
    "Abigail",
    "Henry",
    "Sebastian",
    "Jack",
    "Daniel",
]

LAST_NAMES = [
    "Patel",
    "Smith",
    "Johnson",
    "Williams",
    "Brown",
    "Jones",
    "Garcia",
    "Martinez",
    "Davis",
    "Lopez",
    "Miller",
    "Wilson",
    "Taylor",
    "Anderson",
    "Thomas",
    "Moore",
    "Clark",
    "Hall",
    "Allen",
    "Young",
]

COUNTRIES = [
    "United States",
    "Canada",
    "United Kingdom",
    "Germany",
    "France",
    "Australia",
    "India",
    "Brazil",
    "Japan",
    "South Africa",
]

PRODUCT_CATALOG = {
    "Electronics": [
        ("Wireless Earbuds", 89.99),
        ("Smartphone Stand", 24.5),
        ("Portable Charger", 39.0),
        ("Smartwatch", 199.99),
        ("Bluetooth Speaker", 79.5),
        ("Noise Cancelling Headphones", 249.99),
        ("USB-C Hub", 54.99),
    ],
    "Home": [
        ("Aroma Diffuser", 34.99),
        ("Weighted Blanket", 119.0),
        ("Air Purifier", 159.99),
        ("Robot Vacuum", 299.99),
        ("LED Floor Lamp", 89.0),
    ],
    "Outdoors": [
        ("Insulated Water Bottle", 29.99),
        ("Camping Lantern", 44.5),
        ("Hiking Backpack", 129.99),
        ("Portable Grill", 189.99),
        ("Foldable Chair", 59.99),
    ],
    "Beauty": [
        ("Vitamin C Serum", 49.5),
        ("Moisturizing Cream", 38.99),
        ("Hair Styling Kit", 74.99),
        ("Facial Cleansing Brush", 69.99),
    ],
    "Sports": [
        ("Yoga Mat", 32.0),
        ("Resistance Bands Set", 27.5),
        ("Adjustable Dumbbells", 249.0),
        ("Cycling Helmet", 95.0),
        ("Tennis Racket", 129.0),
    ],
}

REVIEW_COMMENTS = [
    "Exceeded my expectations, great quality.",
    "Works well but shipping was a bit slow.",
    "Love this product! Highly recommend.",
    "Decent value for the price.",
    "I use it every day and it never disappoints.",
    "Packaging could be better but product is solid.",
    "Customer service was helpful with my questions.",
    "It looks great and performs as described.",
    "Not perfect, yet still satisfied overall.",
    "Gave it as a gift and they loved it.",
]


def random_email(first, last):
    domains = ["example.com", "mail.com", "shopper.net", "ecommerce.io"]
    return f"{first.lower()}.{last.lower()}{random.randint(1, 999)}@{random.choice(domains)}"


def generate_customers():
    customers = []
    for cid in range(1, NUM_CUSTOMERS + 1):
        first = random.choice(FIRST_NAMES)
        last = random.choice(LAST_NAMES)
        customers.append(
            {
                "customer_id": f"C{cid:04d}",
                "name": f"{first} {last}",
                "email": random_email(first, last),
                "country": random.choice(COUNTRIES),
            }
        )
    return customers


def generate_products():
    products = []
    product_id = 1
    while len(products) < NUM_PRODUCTS:
        for category, items in PRODUCT_CATALOG.items():
            for name, price in items:
                if len(products) >= NUM_PRODUCTS:
                    break
                products.append(
                    {
                        "product_id": f"P{product_id:04d}",
                        "name": name,
                        "category": category,
                        "price": round(price + random.uniform(-5, 10), 2),
                    }
                )
                product_id += 1
    return products


def random_order_date():
    start = datetime.now() - timedelta(days=365)
    delta_days = random.randint(0, 364)
    order_date = start + timedelta(days=delta_days)
    return order_date.strftime("%Y-%m-%d")


def generate_orders(customers):
    orders = []
    for oid in range(1, NUM_ORDERS + 1):
        customer = random.choice(customers)
        orders.append(
            {
                "order_id": f"O{oid:05d}",
                "customer_id": customer["customer_id"],
                "order_date": random_order_date(),
                "total_amount": 0.0,
            }
        )
    return orders


def generate_order_items(orders, products):
    order_items = []
    order_totals = {order["order_id"]: 0.0 for order in orders}
    order_item_id = 1

    for order in orders:
        items_in_order = random.randint(MIN_ORDER_ITEMS, MAX_ORDER_ITEMS)
        product_choices = random.sample(products, k=items_in_order)
        for product in product_choices:
            quantity = random.randint(1, 5)
            subtotal = round(product["price"] * quantity, 2)
            order_items.append(
                {
                    "order_item_id": f"OI{order_item_id:05d}",
                    "order_id": order["order_id"],
                    "product_id": product["product_id"],
                    "quantity": quantity,
                    "subtotal": subtotal,
                }
            )
            order_totals[order["order_id"]] += subtotal
            order_item_id += 1

    for order in orders:
        order["total_amount"] = round(order_totals[order["order_id"]], 2)

    return order_items


def generate_reviews(customers, products):
    reviews = []
    pairs = set()
    review_id = 1
    while len(reviews) < NUM_REVIEWS:
        customer = random.choice(customers)
        product = random.choice(products)
        key = (customer["customer_id"], product["product_id"])
        if key in pairs:
            continue
        pairs.add(key)
        reviews.append(
            {
                "review_id": f"R{review_id:05d}",
                "customer_id": customer["customer_id"],
                "product_id": product["product_id"],
                "rating": random.randint(3, 5),
                "review_text": random.choice(REVIEW_COMMENTS),
            }
        )
        review_id += 1
    return reviews


def write_csv(filename, fieldnames, rows):
    output_path = OUTPUT_DIR / filename
    with output_path.open("w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to {output_path}")


def main():
    customers = generate_customers()
    products = generate_products()
    orders = generate_orders(customers)
    order_items = generate_order_items(orders, products)
    reviews = generate_reviews(customers, products)

    write_csv(
        "customers.csv",
        ["customer_id", "name", "email", "country"],
        customers,
    )
    write_csv(
        "products.csv",
        ["product_id", "name", "category", "price"],
        products,
    )
    write_csv(
        "orders.csv",
        ["order_id", "customer_id", "order_date", "total_amount"],
        orders,
    )
    write_csv(
        "order_items.csv",
        ["order_item_id", "order_id", "product_id", "quantity", "subtotal"],
        order_items,
    )
    write_csv(
        "reviews.csv",
        ["review_id", "customer_id", "product_id", "rating", "review_text"],
        reviews,
    )


if __name__ == "__main__":
    main()

