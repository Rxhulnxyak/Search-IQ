<div align="center">
  <img src="https://img.icons8.com/color/128/000000/search-property.png" alt="Search IQ Logo" width="100"/>
  <h1>Search IQ: AI-Powered Search Ranking Engine 🔍</h1>
  <p>
    <i>An Enterprise-Grade, Machine Learning-Powered Similarity Search Platform</i>
  </p>
  
  <p>
    <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
    <img src="https://img.shields.io/badge/scikit_learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" alt="Scikit-learn" />
    <img src="https://img.shields.io/badge/FAISS-0467DF?style=for-the-badge&logo=meta&logoColor=white" alt="FAISS" />
    <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white" alt="Streamlit" />
  </p>
</div>

---

## 📖 Overview

**Search IQ** is a "Mini Industry Version" of a modern search engine, designed to showcase how leading e-commerce and content platforms rank results. Moving beyond primitive exact-keyword matching, this platform leverages **Natural Language Processing (NLP)** and **Vector Similarity** to understand the *meaning* behind a user's query and instantly retrieve the most relevant items from a database.

### The Problem It Solves
Traditional SQL queries fail when a user types "good noise cancelling headset" but the product is listed as "premium wireless headphones". **Search IQ** bridges this gap by mapping both queries and documents into a high-dimensional mathematical space, ensuring intent-based search retrieval.

---

## ✨ Key Features

- **🧠 Semantic Understanding**: Uses `TF-IDF Vectorization` to convert textual metadata (titles, categories, descriptions) into dense mathematical vectors.
- **⚡ Lightning-Fast Retrieval**: Powered by Meta's **FAISS** (Facebook AI Similarity Search), allowing the engine to instantly compute cosine similarity across thousands of vectors.
- **📊 Real-Time Ranking**: Dynamically calculates and displays the Relevance Score for every search result.
- **🎨 Premium UI**: A highly polished, responsive, and glassmorphic frontend built with Streamlit to simulate a production environment.
- **📦 End-to-End Pipeline**: Includes a complete data generation script, an ML indexing module, and a frontend application.

---

## 🏗️ Architecture Flow

1. **User Query Input**: The user types a natural language query in the Streamlit interface.
2. **Vector Transformation**: The query is transformed using the pre-trained `TfidfVectorizer`.
3. **Nearest Neighbor Search**: The query vector is passed to the **FAISS Index**.
4. **Rank & Display**: FAISS computes the mathematical distance between the query and all products, returning the Top K nearest neighbors.

---

## 🚀 How to Run Locally

### 1. Clone the Repository
```bash
git clone https://github.com/Rxhulnxyak/Search-IQ.git
cd Search-IQ
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Generate Data & Build the ML Index
*(Note: If the `data/` and `models/` folders are already in the repo, you can skip this step!)*
```bash
python src/data_generator.py
python src/indexer.py
```

### 4. Launch the Platform
```bash
streamlit run app.py
```

---

## 💼 Why This Stands Out (For Recruiters)

This portfolio project highlights proficiency in critical, high-demand areas of Data Science and Machine Learning Engineering:
- **Search & Recommendation Logic**: Demonstrates an understanding of how massive systems like Google or Amazon rank documents.
- **Machine Learning Engineering**: Successfully saving, loading, and deploying `scikit-learn` and `faiss` artifacts into a live application.
- **Product Sensibility**: Building a tool that directly ties ML capability (similarity search) to a business metric (user experience and product discovery).

---
<div align="center">
  <i>Built with ❤️ by Rahul Nayak</i>
</div>
