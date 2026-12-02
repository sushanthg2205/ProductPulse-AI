
import csv
import random
import os

random.seed(42)

os.makedirs("data/pdfs", exist_ok=True)

products = [
    ("Samsung Galaxy S24", "Mobile", "Samsung", 65000, 4.5, 100, "1 Year"),
    ("Samsung Galaxy A55", "Mobile", "Samsung", 28000, 4.3, 150, "1 Year"),
    ("iPhone 15", "Mobile", "Apple", 65000, 4.7, 80, "1 Year"),
    ("iPhone 16", "Mobile", "Apple", 79000, 4.8, 70, "1 Year"),
    ("OnePlus 12", "Mobile", "OnePlus", 60000, 4.5, 90, "1 Year"),
    ("Redmi Note 13", "Mobile", "Xiaomi", 18000, 4.2, 200, "1 Year"),
    ("Dell Inspiron 15", "Laptop", "Dell", 55000, 4.3, 50, "1 Year"),
    ("Dell XPS 13", "Laptop", "Dell", 110000, 4.7, 30, "1 Year"),
    ("HP Pavilion", "Laptop", "HP", 62000, 4.2, 60, "1 Year"),
    ("HP Victus", "Laptop", "HP", 75000, 4.4, 40, "1 Year"),
    ("MacBook Air M3", "Laptop", "Apple", 105000, 4.8, 35, "1 Year"),
    ("Lenovo IdeaPad", "Laptop", "Lenovo", 48000, 4.1, 70, "1 Year"),
    ("Sony WH-1000XM5", "Headphones", "Sony", 25000, 4.7, 60, "1 Year"),
    ("Boat Rockerz 450", "Headphones", "Boat", 2000, 4.1, 150, "1 Year"),
    ("JBL Tune 760NC", "Headphones", "JBL", 6500, 4.4, 100, "1 Year"),
    ("Samsung 55 inch TV", "Television", "Samsung", 55000, 4.5, 25, "2 Years"),
    ("LG OLED TV", "Television", "LG", 120000, 4.8, 15, "2 Years"),
    ("Sony Bravia TV", "Television", "Sony", 85000, 4.6, 20, "2 Years"),
    ("Canon EOS R50", "Camera", "Canon", 75000, 4.6, 20, "1 Year"),
    ("Sony Alpha A6400", "Camera", "Sony", 82000, 4.7, 15, "1 Year")
]

descriptions = {
    "Mobile": "Smartphone with advanced camera and battery features",
    "Laptop": "Laptop designed for productivity and performance",
    "Headphones": "Wireless headphones with high quality audio",
    "Television": "Smart television with high resolution display",
    "Camera": "Digital camera with advanced photography features"
}

product_rows = []

for i in range(30):
    item = products[i % len(products)]

    product_rows.append({
        "product_id": f"P{i+101}",
        "product_name": item[0],
        "category": item[1],
        "brand": item[2],
        "price": item[3],
        "rating": item[4],
        "stock": item[5],
        "warranty": item[6],
        "description": descriptions[item[1]]
    })

with open("data/products.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=product_rows[0].keys())
    writer.writeheader()
    writer.writerows(product_rows)

review_comments = [
    "Excellent product and good quality",
    "Very good performance",
    "Battery life is average",
    "Value for money",
    "Product quality is impressive",
    "Delivery was fast",
    "Not satisfied with the product",
    "Good features and design",
    "Camera quality is excellent",
    "Customer support was helpful"
]

with open("data/reviews.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=["review_id", "product_id", "rating", "review"]
    )

    writer.writeheader()

    for i in range(100):
        writer.writerow({
            "review_id": f"R{i+101}",
            "product_id": random.choice(product_rows)["product_id"],
            "rating": random.randint(1, 5),
            "review": random.choice(review_comments)
        })

print("ProductPulse AI sample data created!")
print("Products:", len(product_rows))
print("Reviews: 100")

