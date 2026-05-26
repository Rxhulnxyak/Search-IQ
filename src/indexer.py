import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
import faiss
import pickle
import os

def build_index():
    print("Loading product data...")
    df = pd.read_csv('data/products.csv')
    
    # Combine title, category, description, and features into a single text block
    # This will be the document that we index and search against.
    df['combined_text'] = df['title'] + " " + df['category'] + " " + df['description']
    
    # Initialize TF-IDF Vectorizer
    print("Vectorizing text using TF-IDF...")
    # Using a max_features to keep the dimension manageable, or leave default
    vectorizer = TfidfVectorizer(stop_words='english', max_features=5000)
    
    # Fit and transform
    X = vectorizer.fit_transform(df['combined_text']).toarray().astype(np.float32)
    
    dimension = X.shape[1]
    print(f"Vector dimension: {dimension}")
    
    # Initialize FAISS Index (L2 distance is standard, though Inner Product is often used for TF-IDF if normalized)
    # Since TF-IDF vectors from sklearn are L2-normalized by default, Inner Product (IndexFlatIP) equates to Cosine Similarity
    print("Building FAISS index...")
    index = faiss.IndexFlatIP(dimension)
    
    # Add vectors to index
    index.add(X)
    
    print(f"Total documents indexed: {index.ntotal}")
    
    # Ensure models directory exists
    os.makedirs('models', exist_ok=True)
    
    # Save index, vectorizer, and the dataframe
    print("Saving models and metadata...")
    faiss.write_index(index, 'models/product_index.faiss')
    
    with open('models/vectorizer.pkl', 'wb') as f:
        pickle.dump(vectorizer, f)
        
    df.to_pickle('models/product_metadata.pkl')
    
    print("Indexing complete! Models saved in 'models/' directory.")

if __name__ == "__main__":
    build_index()
