import pandas as pd
import numpy as np
import faiss
import pickle
import os

class SearchEngine:
    def __init__(self):
        # Load the saved artifacts
        print("Loading models and index...")
        self.index = faiss.read_index('models/product_index.faiss')
        
        with open('models/vectorizer.pkl', 'rb') as f:
            self.vectorizer = pickle.load(f)
            
        self.metadata = pd.read_pickle('models/product_metadata.pkl')
        print("Search Engine initialized.")
        
    def search(self, query, top_k=5):
        """
        Takes a text query and returns the top_k most similar products.
        """
        # 1. Convert user search query into vector
        query_vector = self.vectorizer.transform([query]).toarray().astype(np.float32)
        
        # 2. Search FAISS index for nearest neighbors
        # distances (similarity scores) and indices of the top matches
        scores, indices = self.index.search(query_vector, top_k)
        
        # 3. Retrieve metadata for the matched documents
        results = []
        for i, idx in enumerate(indices[0]):
            if idx == -1: # FAISS returns -1 if there are not enough items
                continue
                
            match = self.metadata.iloc[idx].to_dict()
            match['similarity_score'] = float(scores[0][i])
            results.append(match)
            
        return pd.DataFrame(results)

if __name__ == "__main__":
    # Test the search engine locally
    se = SearchEngine()
    
    while True:
        q = input("Enter search query (or 'quit' to exit): ")
        if q.lower() == 'quit':
            break
            
        results_df = se.search(q)
        print("\nTop Results:")
        for _, row in results_df.iterrows():
            print(f"- [{row['similarity_score']:.2f}] {row['title']} (Price: ${row['price']})")
        print("-" * 50)
