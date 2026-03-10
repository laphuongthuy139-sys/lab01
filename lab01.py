import random
from datetime import timedelta
from faker import Faker
import pandas as pd

pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)

faker = Faker()

#brand with 20 rows

brand  = []

for i in range (1,21):
    brand.append({
        "brand_id": i,
        "brand_name": faker.company(),
        "country": faker.country(),
        "created_at": faker.date_time_this_decade()
    })

brand_df = pd.DataFrame(brand)
print(brand_df)

#category

category = []
main_category = ["Fashion", "Electronics", "Beauty", "Home"]

#parent_category

for i, name in enumerate(main_category, start=1):
    category.append({
        "category_id": i,
        "category_name": name,
        "parent_category_id": None,
        "level": 1,
        "created_at": faker.date_time_this_year()
    })

#child_category

for i in range(5,11):
    category.append({
        "category_id": i,
        "category_name": faker.word(),
        "parent_category_id": random.choice(range(1,5)),
        "level": 2,
        "created_at": faker.date_time_this_year()
    })

category_df = pd.DataFrame(category)
print(category_df)

#seller
seller_types = ["Marketplace", "Official"]
seller = []

for i in range(1,26):
    seller.append({
        "seller_id": i,
        "seller_name": faker.company(),
        "join_date": faker.date_between(start_date='-5y', end_date='today'),
        "seller_type": random.choice(seller_types),
        "rating": round(random.uniform(3,5),1),
        "country": "Vietnam"
    })

seller_df = pd.DataFrame(seller)
print(seller_df)

#product

product = []

for i in range(1,2001):
    price =  random.uniform(100000,50000000)
    product.append({
        "product_id": i,
        "product_name": faker.catch_phrase(),
        "category_id": random.choice(category_df["category_id"]),
        "brand_id": random.choice(brand_df["brand_id"]),
        "seller_id": random.choice(seller_df["seller_id"]),
        "price": price,
        "discount_price": price * random.uniform(0.7,1.0),
        "stock_qty": random.randint(0,500),
        "rating": round(random.uniform(3,5),1),
        "created_at": faker.date_between(start_date='-3y', end_date='now'),
        "is_active": random.choice([True, False])
    })

product_df = pd.DataFrame(product)
print(product_df)

#promotion

promotion = []

promotion_types = ["product", "category", "seller", "flash_sale"]
discount_types = ["percentage", "fixed_amount"]

for i in range(1,11):
    discount_type = random.choice(discount_types)

    if discount_type == "percentage":
        discount_value = round(random.uniform(5,50),2)
    else:
        discount_value = random.randint(10000,200000)

    start_date = faker.date_between(start_date='-1y', end_date='today')
    end_date = start_date + timedelta(days=random.randint(30,50))

    promotion.append({
        "promotion_id": i,
        "promotion_name": faker.catch_phrase(),
        "promotion_type": random.choice(promotion_types),
        "discount_type": discount_type,
        "discount_value": discount_value,
        "start_date": start_date,
        "end_date": end_date
    })

promotion_df = pd.DataFrame(promotion)
print(promotion_df)

#promotion_product

promotion_product = []

for i in range(1,101):
    promotion_product.append({
    "promo_product_id": i, 
    "promotion_id": random.choice(promotion_df["promotion_id"]),
    "product_id": random.choice(product_df["product_id"]),
    "created_at": faker.date_time_this_year()
    })

promotion_product_df = pd.DataFrame(promotion_product)
print(promotion_product_df)

# export csv
brand_df.to_csv("brand.csv", index=False)
category_df.to_csv("category.csv", index=False)
seller_df.to_csv("seller.csv", index=False)
product_df.to_csv("product.csv", index=False)
promotion_df.to_csv("promotion.csv", index=False)
promotion_product_df.to_csv("promotion_product.csv", index=False)
