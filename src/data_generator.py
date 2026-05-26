import pandas as pd
import numpy as np
import os
import random

def generate_product_data(num_samples=1000):
    """Generates a synthetic product dataset for search indexing."""
    
    categories = ['Electronics', 'Home & Kitchen', 'Clothing', 'Books', 'Toys', 'Sports']
    
    adjectives = ['Premium', 'Wireless', 'Smart', 'Ergonomic', 'Portable', 'Durable', 'Compact', 'Classic', 'Modern', 'Eco-friendly']
    nouns = ['Laptop', 'Headphones', 'Mouse', 'Keyboard', 'Monitor', 'Blender', 'Coffee Maker', 'Desk', 'Chair', 'Backpack', 'Shoes', 'Watch', 'Camera', 'Speaker', 'Tablet']
    features = ['with Bluetooth', 'Noise Cancelling', 'Waterproof', 'USB-C', '4K Resolution', 'Stainless Steel', 'Lightweight', 'Heavy Duty', 'Rechargeable']
    
    products = []
    
    for i in range(num_samples):
        product_id = f"PROD_{i:04d}"
        category = random.choice(categories)
        
        adj = random.choice(adjectives)
        noun = random.choice(nouns)
        feat = random.choice(features)
        
        title = f"{adj} {noun} {feat}"
        
        # Generate some description
        brand = random.choice(['TechPro', 'HomeMax', 'GearUp', 'Luma', 'Aura', 'Nexus'])
        price = round(random.uniform(19.99, 1499.99), 2)
        rating = round(random.uniform(3.0, 5.0), 1)
        
        description = f"Experience the best with our {adj.lower()} {noun.lower()}. "
        description += f"Brought to you by {brand}, this product features {feat.lower()} technology. "
        description += f"Perfect for your everyday needs in the {category.lower()} category. "
        description += f"Highly rated at {rating} stars by our customers."
        
        products.append({
            'product_id': product_id,
            'title': title,
            'description': description,
            'category': category,
            'brand': brand,
            'price': price,
            'rating': rating
        })
        
    df = pd.DataFrame(products)
    
    # Ensure data directory exists
    os.makedirs('data', exist_ok=True)
    
    # Save to CSV
    output_path = 'data/products.csv'
    df.to_csv(output_path, index=False)
    print(f"Successfully generated {num_samples} products and saved to {output_path}")

if __name__ == "__main__":
    generate_product_data(1000)
