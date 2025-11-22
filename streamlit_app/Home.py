"""
Toyota Vehicle Specifications - AI Assistant Landing Page

This is the main entry point for the multi-page Streamlit application.
"""

import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Toyota AI Assistant",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
    }
    .feature-box {
        padding: 1.5rem;
        border-radius: 0.5rem;
        background-color: #f0f2f6;
        height: 100%;
    }
    .feature-icon {
        font-size: 3rem;
        text-align: center;
        margin-bottom: 1rem;
    }
    .feature-title {
        font-size: 1.2rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .feature-desc {
        text-align: center;
        color: #666;
    }
    .stat-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #f0f2f6;
        text-align: center;
    }
    .stat-number {
        font-size: 2rem;
        font-weight: bold;
        color: #EB0A1E;
    }
    .stat-label {
        color: #666;
        font-size: 0.9rem;
    }
    </style>
""", unsafe_allow_html=True)

# Header Section
st.markdown("<div class='main-header'>", unsafe_allow_html=True)
st.title("🚗 Toyota Vehicle Specifications - AI Assistant")
st.markdown("### *Intelligent search and comparison of Toyota vehicle specifications*")
st.markdown("</div>", unsafe_allow_html=True)

st.divider()

# Features Overview Section
st.header("Features")
st.write("")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
        <div class='feature-box'>
            <div class='feature-icon'>📁</div>
            <div class='feature-title'>Data Processing</div>
            <div class='feature-desc'>Upload and process Toyota PDF specifications</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class='feature-box'>
            <div class='feature-icon'>💬</div>
            <div class='feature-title'>AI Assistant</div>
            <div class='feature-desc'>Ask questions about Toyota vehicles in natural language</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
        <div class='feature-box'>
            <div class='feature-icon'>📊</div>
            <div class='feature-title'>Monitoring</div>
            <div class='feature-desc'>Track application performance and quality metrics</div>
        </div>
    """, unsafe_allow_html=True)

st.write("")
st.divider()

# Quick Stats Section
st.header("Quick Stats")
st.write("")

stat_col1, stat_col2, stat_col3, stat_col4 = st.columns(4)

with stat_col1:
    st.markdown("""
        <div class='stat-box'>
            <div class='stat-number'>8</div>
            <div class='stat-label'>Toyota Models</div>
        </div>
    """, unsafe_allow_html=True)

with stat_col2:
    st.markdown("""
        <div class='stat-box'>
            <div class='stat-number'>-</div>
            <div class='stat-label'>Embeddings Stored</div>
        </div>
    """, unsafe_allow_html=True)

with stat_col3:
    st.markdown("""
        <div class='stat-box'>
            <div class='stat-number'>2</div>
            <div class='stat-label'>LLM Models Available</div>
        </div>
    """, unsafe_allow_html=True)

with stat_col4:
    st.markdown("""
        <div class='stat-box'>
            <div class='stat-number'>15</div>
            <div class='stat-label'>Evaluation Test Cases</div>
        </div>
    """, unsafe_allow_html=True)

st.write("")
st.divider()

# Getting Started Section
st.header("Getting Started")
st.write("")

st.info("""
**📋 Follow these steps to begin:**

1. **Process Data**: Navigate to the **Data Processing** page to upload and process Toyota PDF specifications
2. **Ask Questions**: Use the **AI Assistant** page to query vehicle information
3. **Monitor Performance**: Check the **Monitoring** page to view quality metrics and application insights

Use the sidebar navigation menu to access different sections of the application.
""")

# Footer
st.write("")
st.write("")
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #666; font-size: 0.9rem;'>
        <p>Toyota Vehicle Specifications AI Assistant | Built with Streamlit & Google Vertex AI</p>
    </div>
""", unsafe_allow_html=True)

