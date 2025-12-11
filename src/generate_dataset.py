import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

# Set seed for reproducibility
np.random.seed(42)
Faker.seed(42)
fake = Faker()

def generate_sales_data(num_records=5000):
    """
    Generates a realistic E-commerce Sales dataset with intentional anomalies for EDA practice.
    """
    print(f"Generating {num_records} records...")
    
    # Categories and realistic price ranges
    categories = {
        'Electronics': (200, 2000),
        'Fashion': (20, 500),
        'Home & Garden': (50, 800),
        'Books': (10, 100),
        'Beauty': (15, 150)
    }
    
    # Payment methods
    payment_methods = ['Credit Card', 'PayPal', 'Debit Card', 'Bank Transfer', 'Crypto']
    
    data = []
    
    start_date = datetime(2024, 1, 1)
    
    for _ in range(num_records):
        cat = random.choice(list(categories.keys()))
        min_p, max_p = categories[cat]
        
        # Generate basic fields
        price = round(random.uniform(min_p, max_p), 2)
        qty = np.random.geometric(p=0.35)  # Realistic quantity distribution (mostly 1s and 2s)
        total = round(price * qty, 2)
        
        record = {
            'order_id': fake.uuid4(),
            'customer_id': fake.random_int(min=1000, max=9999),
            'customer_name': fake.name(),
            'customer_email': fake.email(),
            'product_category': cat,
            'product_name': f"{fake.word().title()} {fake.word().title()}",
            'price_per_unit': price,
            'quantity': qty,
            'total_amount': total,
            'payment_method': random.choice(payment_methods),
            'order_date': start_date + timedelta(days=random.randint(0, 365)),
            'shipping_address': fake.address().replace('\n', ', '),
            'is_membership': random.choice([True, False, False]),  # 1/3 probability
            'review_rating': np.random.choice([1, 2, 3, 4, 5, np.nan], p=[0.05, 0.05, 0.1, 0.3, 0.4, 0.1]) # Intentional NaN
        }
        
        # --- Inject Intentional Anomalies for EDA ---
        
        # 1. Negative Prices (Data Entry Error)
        if random.random() < 0.01:
            record['price_per_unit'] = record['price_per_unit'] * -1
            
        # 2. Outliers (VIP Orders)
        if random.random() < 0.005:
            record['quantity'] = random.randint(50, 100)
            record['total_amount'] = record['price_per_unit'] * record['quantity']
            
        # 3. Missing Dates
        if random.random() < 0.02:
            record['order_date'] = np.nan
            
        # 4. Duplicate Transactions (Logic Error Simulation)
        data.append(record)
        if random.random() < 0.01:
            data.append(record) # Duplicate
            
    df = pd.DataFrame(data)
    
    # Save to CSV
    output_path = './data/ecommerce_sales_raw.csv'
    df.to_csv(output_path, index=False)
    print(f"Dataset generated at: {output_path}")
    print(f"Shape: {df.shape}")
    
    return df

if __name__ == "__main__":
    generate_sales_data()
