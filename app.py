import streamlit as st
import pandas as pd
import sys
import os

# Add src directory to path so we can import our modules
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
from search_engine import SearchEngine

st.set_page_config(page_title="Search IQ Engine", page_icon="🔍", layout="wide")

# Custom CSS for rich aesthetics and premium design
st.markdown("""
<style>
    .stApp {
        background-color: #0e1117;
        color: #e0e0e0;
        font-family: 'Inter', sans-serif;
    }
    .main-title {
        text-align: center;
        background: linear-gradient(90deg, #00C9FF 0%, #92FE9D 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        font-size: 3.5rem;
        padding-bottom: 0.5rem;
    }
    .sub-title {
        text-align: center;
        color: #a0aab2;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    .search-result-card {
        background-color: #1a1e24;
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        border-left: 5px solid #00C9FF;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
        transition: transform 0.2s ease-in-out;
    }
    .search-result-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 12px rgba(0,0,0,0.5);
    }
    .product-title {
        color: #ffffff;
        font-size: 1.4rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }
    .product-category {
        color: #92FE9D;
        font-size: 0.9rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 1rem;
    }
    .product-desc {
        color: #b0bec5;
        font-size: 1rem;
        margin-bottom: 1rem;
        line-height: 1.5;
    }
    .metrics-container {
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-top: 1px solid #2d333b;
        padding-top: 1rem;
    }
    .metric-item {
        display: flex;
        flex-direction: column;
    }
    .metric-label {
        font-size: 0.8rem;
        color: #78909c;
        text-transform: uppercase;
    }
    .metric-value {
        font-size: 1.2rem;
        color: #ffffff;
        font-weight: bold;
    }
    .sim-score {
        color: #00C9FF;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_engine():
    try:
        return SearchEngine()
    except Exception as e:
        st.error(f"Error loading search engine: {e}")
        st.info("Make sure you have run `data_generator.py` and `indexer.py` first.")
        return None

def main():
    st.markdown("<h1 class='main-title'>Search IQ</h1>", unsafe_allow_html=True)
    st.markdown("<p class='sub-title'>ML-Powered Similarity Search Engine</p>", unsafe_allow_html=True)
    
    engine = load_engine()
    
    if not engine:
        return
        
    # Search Bar
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        query = st.text_input("", placeholder="Try 'wireless noise cancelling headphones'...", key="search_bar")
        
        # Options
        with st.expander("Search Settings"):
            top_k = st.slider("Number of results", min_value=1, max_value=20, value=5)
    
    # Results Area
    if query:
        with st.spinner("Searching knowledge base..."):
            results_df = engine.search(query, top_k=top_k)
            
            if results_df.empty:
                st.warning("No relevant results found.")
            else:
                st.markdown(f"### Top {len(results_df)} Results for '{query}'")
                
                for _, row in results_df.iterrows():
                    # Format the similarity score as a percentage or just 2 decimal places
                    sim_score = f"{row['similarity_score']:.3f}"
                    
                    st.markdown(f"""
                    <div class="search-result-card">
                        <div class="product-title">{row['title']}</div>
                        <div class="product-category">{row['category']} &bull; {row['brand']}</div>
                        <div class="product-desc">{row['description']}</div>
                        <div class="metrics-container">
                            <div class="metric-item">
                                <span class="metric-label">Price</span>
                                <span class="metric-value">${row['price']:.2f}</span>
                            </div>
                            <div class="metric-item">
                                <span class="metric-label">Rating</span>
                                <span class="metric-value">⭐ {row['rating']}/5.0</span>
                            </div>
                            <div class="metric-item">
                                <span class="metric-label">Relevance Score</span>
                                <span class="metric-value sim-score">{sim_score}</span>
                            </div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
