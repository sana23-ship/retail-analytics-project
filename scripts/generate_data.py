"""
Retail Analytics Data Generator
Generates 50,000+ synthetic records for SQL practice
"""
import pandas as pd
from faker import Faker
import random
from datetime import datetime, timedelta
import psycopg2
from sqlalchemy import create_engine
from urllib.parse import quote_plus

# Initialize Faker
fake = Faker()
random.seed(42)  # For reproducible results

# Configuration
NUM_CUSTOMERS = 10000
NUM_PRODUCTS = 500
NUM_ORDERS = 30000
# order_items will be generated based on orders (1-5 items per order)

print("🚀 Starting data generation...")

# Generate Customers
print("👥 Generating customers...")

customers = []
for i in range(NUM_CUSTOMERS):
    signup_date = fake.date_between(start_date= '-3years', end_date='today')

    customers.append({
        'customer_id': i + 1,
        'first_name': fake.first_name(),
        'last_name': fake.last_name(),
        'email': f'customer{i+1}@retailstore.com',
        'phone': fake.phone_number(),
        'city': fake.city(),
        'state': fake.state(),
        'country': fake.country(),
        'signup_date': signup_date,
        'customer_segment': random.choices(
            ['Premium', 'Regular', 'Budget'], 
            weights=[0.2, 0.5, 0.3] # 20% Premium, 50% Regular, 30% Budget
        )[0]
    })

df_customers = pd.DataFrame(customers)
print(f"✅ Generated {len(df_customers)} customers.")

#Generate Products
print("📦 Generating products...")

categories = {
    'Electronics': ['Laptop', 'Phone', 'Tablet', 'Headphones', 'Camera', 'Speaker'],
    'Clothing': ['Shirt', 'Pants', 'Dress', 'Jacket', 'Shoes', 'Hat'],
    'Home': ['Sofa', 'Table', 'Chair', 'Lamp', 'Rug', 'Mirror'],
    'Books': ['Fiction', 'Non-Fiction', 'Textbook', 'Comic', 'Magazine']
}

suppliers = ['SupplierA', 'SupplierB', 'SupplierC', 'SupplierD', 'SupplierE']

products = []
product_id = 1

for category, product_types in categories.items():
    for _ in range(NUM_PRODUCTS // len(categories)):
        product_type = random.choice(product_types)
        base_price = random.uniform(500, 50000)  # INR 500 to 50,000
        cost = base_price * random.uniform(0.4, 0.7)  # Cost is 40-70% of price
        
        products.append({
            'product_id': product_id,
            'product_name': f"{fake.company()} {product_type}",
            'category': category,
            'price': round(base_price, 2),
            'cost': round(cost, 2),
            'supplier': random.choice(suppliers)
        })
        product_id += 1

df_products = pd.DataFrame(products)
print(f"✅ Generated {len(df_products)} products")

# Generate Orders
print("🛒 Generating orders..." )

orders = []
order_items = []
order_item_id = 1

for order_id in range(1, NUM_ORDERS + 1):
    # Random customer
    customer_id = random.randint(1, NUM_CUSTOMERS)
    
    # Order date: last 2 years
    order_date = fake.date_between(start_date='-2y', end_date='today')
    
    # Order status
    order_status = random.choices(
        ['Completed', 'Cancelled', 'Returned'],
        weights=[0.85, 0.10, 0.05]  # 85% completed, 10% cancelled, 5% returned
    )[0]
    
    # Number of items in this order (1-5)
    num_items = random.randint(1, 5)
    
    # Generate order items
    total_amount = 0
    for _ in range(num_items):
        product = df_products.sample(1).iloc[0]
        quantity = random.randint(1, 3)
        unit_price = product['price']
        
        order_items.append({
            'order_item_id': order_item_id,
            'order_id': order_id,
            'product_id': product['product_id'],
            'quantity': quantity,
            'unit_price': unit_price
        })
        
        total_amount += quantity * unit_price
        order_item_id += 1
    
    orders.append({
        'order_id': order_id,
        'customer_id': customer_id,
        'order_date': order_date,
        'order_status': order_status,
        'total_amount': round(total_amount, 2)
    })

df_orders = pd.DataFrame(orders)
df_order_items = pd.DataFrame(order_items)
print(f"✅ Generated {len(df_orders)} orders with {len(df_order_items)} order items")

#Generate Inventory
print("📦 Generating inventory..."  )

inventory = []
for product_id in df_products['product_id']:
    inventory.append({
        'inventory_id': product_id,
        'product_id': product_id,
        'stock_quantity': random.randint(0, 1000),  # Some products out of stock (0)
        'last_restock_date': fake.date_between(start_date='-6m', end_date='today')
    })

df_inventory = pd.DataFrame(inventory)
print(f"✅ Generated {len(df_inventory)} inventory records")

# SAVE TO CSV (For Backup)

print("💾 Saving to CSV...")

df_customers.to_csv('data/customers.csv', index=False)
df_products.to_csv('data/products.csv', index=False)
df_orders.to_csv('data/orders.csv', index=False)
df_order_items.to_csv('data/order_items.csv', index=False)
df_inventory.to_csv('data/inventory.csv', index=False)

print("✅ CSV files saved")

# Load to PostgreSQL

print("📤 Loading data into PostgreSQL...")

# create connection to PostgreSQL
password = quote_plus("Aaron@9108")

engine = create_engine(
    f"postgresql://postgres:{password}@localhost:5432/retail_analytics"
)


df_customers = df_customers.drop(columns=['customer_id'])
df_products = df_products.drop(columns=['product_id'])
df_orders = df_orders.drop(columns=['order_id'])
df_order_items = df_order_items.drop(columns=['order_item_id'])
df_inventory = df_inventory.drop(columns=['inventory_id'])

# Load Tables
df_customers.to_sql('customers', engine, if_exists='append', index=False)
print("✅ Loaded customers")

df_products.to_sql('products', engine, if_exists='append', index=False)
print("✅ Loaded products")

df_orders.to_sql('orders', engine, if_exists='append', index=False)
print("✅ Loaded orders")

df_order_items.to_sql('order_items', engine, if_exists='append', index=False)
print("✅ Loaded order_items")

df_inventory.to_sql('inventory', engine, if_exists='append', index=False)
print("✅ Loaded inventory")

print("\n🎉 DATA GENERATION COMPLETE!")
print("\n📊 Summary:")
print(f"   - Customers: {len(df_customers):,}")
print(f"   - Products: {len(df_products):,}")
print(f"   - Orders: {len(df_orders):,}")
print(f"   - Order Items: {len(df_order_items):,}")
print(f"   - Inventory: {len(df_inventory):,}")
print(f"   - Total Records: {len(df_customers) + len(df_products) + len(df_orders) + len(df_order_items) + len(df_inventory):,}")

