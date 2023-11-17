import pandas as pd
import random
from datetime import datetime, timedelta
import os

# --- Configuration ---
NUM_ROWS = 10000

# Updated PRODUCTS dictionary with a wider variety of items and estimated prices in Ethiopian Birr (ETB)
PRODUCTS = {
    # Phones
    'iPhone 14': 105000,
    'Samsung Galaxy S23': 95000,
    'Tecno Phantom X2': 45000,
    'Google Pixel 7': 65000,

    # Laptops
    'HP Pavilion Laptop': 115000,
    'Lenovo ThinkPad Laptop': 89000,
    'Macbook Pro Laptop (M2)': 140000,
    'Dell XPS 15': 130000,

    # Monitors
    'Samsung 27in 4K Monitor': 38000,
    'LG 24in Monitor': 15000,
    'Dell UltraSharp 32in': 55000,

    # Audio
    'Apple Airpods Pro': 18000,
    'Bose SoundSport Headphones': 12500,
    'Anker Wired Headphones': 1800,
    'JBL Flip 6 Speaker': 9500,

    # Home Appliances
    'Digital Mitad Grill': 18500,
    'LG Microwave Oven': 12000,
    'Nespresso Coffee Machine': 25000,

    # Accessories & Peripherals
    'Logitech MX Master 3 Mouse': 8000,
    'Keychron K2 Mechanical Keyboard': 9500,
    'Samsung T7 1TB SSD': 14000,
    'SanDisk 128GB Flash Drive': 1200,
    'Playstation 5 Controller': 7500,

    # Cables & Power
    'USB-C Charging Cable': 1500,
    'Lightning Charging Cable': 1800,
    'Anker Power Bank': 4500,
    'AA Batteries (4-pack)': 350,
    'AAA Batteries (4-pack)': 300,
}

# Updated with Addis Ababa sub-cities
SUB_CITIES = [
    'Bole',
    'Kirkos',
    'Arada',
    'Yeka',
    'Nifas Silk-Lafto',
    'Kolfe Keranio',
    'Gullele',
    'Lideta',
    'Akaky Kaliti',
    'Lebu'
]
# Updated with major roads in Addis Ababa
STREETS = [
    'Bole Rd', 'Churchill Ave', 'Meskel Sq', 'Africa Ave', 'Ring Rd',
    'Debre Zeit Rd', 'Menelik II Ave', 'Patrice Lumumba St'
]


# --- Data Generation ---
def generate_data(num_rows=NUM_ROWS):
    """Generates a list of sales records."""
    data = []
    order_id = 176558
    # REVERTED to 2019 for the GitHub test
    start_date = datetime(2019, 1, 1) 

    for _ in range(num_rows):
        # Create some messy data occasionally
        if random.random() < 0.05: # 5% chance of a bad row
            data.append({
                'Order ID': '', 'Product': '', 'Quantity Ordered': '',
                'Price Each': '', 'Order Date': '', 'Purchase Address': ''
            })
            continue

        product_name = random.choice(list(PRODUCTS.keys()))
        # High-ticket items are usually bought in single quantity
        if any(cat in product_name for cat in ["Laptop", "Phone", "Monitor", "Grill", "Oven", "Machine"]):
            quantity = 1
        else:
            quantity = random.randint(1, 3)

        price = PRODUCTS[product_name]

        date = start_date + timedelta(days=random.randint(0, 364), hours=random.randint(0, 23), minutes=random.randint(0, 59))

        # Generate an Addis Ababa-specific address
        sub_city_name = random.choice(SUB_CITIES)
        street_name = random.choice(STREETS)
        address = f"{random.randint(1, 999)} {street_name}, {sub_city_name}, Addis Ababa, Ethiopia"

        data.append({
            'Order ID': order_id,
            'Product': product_name,
            'Quantity Ordered': quantity,
            'Price Each': price,
            'Order Date': date.strftime('%m/%d/%y %H:%M'),
            'Purchase Address': address
        })
        order_id += 1

    # Add a header row in the middle for more mess
    if num_rows > 20:
        header_row = {key: key for key in data[0].keys()}
        data.insert(20, header_row)

    return data

def main():
    """Main function to generate and save the data."""
    print("Generating sample sales data for Addis Ababa with prices in ETB...")
    sales_data = generate_data()
    df = pd.DataFrame(sales_data)

    # Ensure the 'data' directory exists
    if not os.path.exists('data'):
        os.makedirs('data')

    # Save to CSV
    file_path = 'data/sales_data.csv'
    df.to_csv(file_path, index=False)
    print(f"Successfully created '{file_path}' with {len(sales_data)} rows.")

if __name__ == '__main__':
    main()

