# 🚗 Toyota Vehicle Specifications - AI Assistant

An intelligent Streamlit-based RAG (Retrieval Augmented Generation) application for querying and comparing Toyota vehicle specifications using natural language.

## Overview

This application provides an intuitive interface to interact with Toyota vehicle specification PDFs through AI-powered natural language queries. Built with Streamlit and Google Vertex AI, it combines document processing, vector search, and large language models to deliver accurate, citation-backed responses.

## Features

### 📁 Data Processing
- Upload and process Toyota PDF specifications
- Automatic text extraction and intelligent chunking
- Generate embeddings using Google Vertex AI (text-embedding-004, text-embedding-005)
- Store vectors in ChromaDB for efficient retrieval

### 💬 AI Assistant
- Natural language chat interface
- RAG-powered responses using Vertex AI LLMs (Gemini, Llama)
- Source citation from original PDF documents
- Multiple model selection options
- Chat history and session management

### 📊 Monitoring Dashboard
- Real-time query metrics and analytics
- Response quality assessment
- Latency and performance tracking
- Integration with evaluation framework (15 test cases)
- Cost monitoring and error tracking

## Prerequisites

- **Python**: 3.11 or higher
- **Google Cloud Platform**: Active GCP account with Vertex AI enabled
- **API Access**: Vertex AI API credentials

## Installation

### 1. Clone the Repository

```bash
cd /Users/itversity/Projects/cba_demo
```

### 2. Set Up Virtual Environment

```bash
# Create virtual environment (if not already created)
python3.11 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
.\venv\Scripts\activate   # On Windows
```

### 3. Install Dependencies

```bash
pip install -r streamlit_app/requirements.txt
```

## Configuration

### Environment Variables

Create a `.env` file in the `streamlit_app/` directory with the following variables:

```bash
# Google Cloud Project Configuration
GCP_PROJECT=your-gcp-project-id
GCP_REGION=us-central1

# Google Cloud Authentication
GOOGLE_APPLICATION_CREDENTIALS=/path/to/your/service-account-key.json

# Optional: LangSmith for Monitoring
LANGSMITH_API_KEY=your-langsmith-api-key
LANGSMITH_PROJECT=toyota-rag-assistant
```

### Model Configuration

The application uses the models defined in `config/models.json`:

- **Embedding Models**: text-embedding-004, text-embedding-005
- **LLM Models**: gemini-2.0-flash-exp, meta/llama-3.3-70b-instruct-maas
- **Defaults**: text-embedding-005 (embeddings), gemini-2.0-flash-exp (LLM)

You can modify these settings in `streamlit_app/config/models.json`.

## Running the Application

### Start the Streamlit App

```bash
streamlit run streamlit_app/Home.py
```

The application will be available at `http://localhost:8501`

### Navigation

The app uses Streamlit's multi-page structure. Navigate using the sidebar:

1. **Home** - Landing page with overview and quick stats
2. **📁 Process Data** - Upload and process Toyota PDFs
3. **💬 AI Assistant** - Chat interface for queries
4. **📊 Monitoring** - Performance metrics and analytics

## Project Structure

```
streamlit_app/
├── Home.py                           # Main landing page
├── pages/
│   ├── 1_📁_Process_Data.py         # Data processing interface
│   ├── 2_💬_AI_Assistant.py         # Chat interface
│   └── 3_📊_Monitoring.py           # Monitoring dashboard
├── config/
│   └── models.json                   # Model configuration
├── utils/
│   └── __init__.py                  # Utility functions
├── .streamlit/
│   └── config.toml                  # Streamlit theme (Toyota red)
├── requirements.txt                  # Python dependencies
└── README.md                        # This file
```

## Data

The application works with Toyota vehicle specification PDFs located in:

```
data/toyota-specs/
├── Introduction_to_Toyota_Car_Sales.pdf
├── Toyota_bZ4X_Specifications.pdf
├── Toyota_Camry_Specifications.pdf
├── Toyota_Corolla_Specifications.pdf
├── Toyota_Highlander_Specifications.pdf
├── Toyota_Prius_Specifications.pdf
├── Toyota_RAV4_Specifications.pdf
└── Toyota_Tacoma_Specifications.pdf
```

## Evaluation Framework

The project includes a comprehensive evaluation framework in the `evals/` directory:

- **15 ground truth test cases** covering various query types
- **Automated accuracy evaluation** with fuzzy matching
- **Citation quality assessment**
- **Detailed scoring and explanations**

Run evaluations:

```bash
cd evals
python run_eval.py --rag-function your_rag_function
```

See `evals/README.md` for detailed documentation.

## Development

### Adding New Features

1. **Utils Functions**: Add helper functions to `streamlit_app/utils/__init__.py`
2. **New Pages**: Create new pages in `streamlit_app/pages/` following the naming convention `N_emoji_PageName.py`
3. **Configuration**: Update `streamlit_app/config/models.json` for new models

### Styling

The app uses Toyota's brand color (#EB0A1E) as the primary color. Theme settings are in `.streamlit/config.toml`.

## Troubleshooting

### Common Issues

**Import Errors**
- Ensure all dependencies are installed: `pip install -r streamlit_app/requirements.txt`
- Verify virtual environment is activated

**GCP Authentication Errors**
- Check that `GOOGLE_APPLICATION_CREDENTIALS` points to a valid service account key
- Verify Vertex AI API is enabled in your GCP project
- Ensure the service account has necessary permissions (Vertex AI User)

**ChromaDB Issues**
- If ChromaDB fails to initialize, try: `pip install --upgrade chromadb`
- Check that you have write permissions in the app directory

## Next Steps

1. **Implement Data Processing**: Build PDF upload and embedding generation in `pages/1_📁_Process_Data.py`
2. **Build RAG Pipeline**: Implement retrieval and generation logic in `pages/2_💬_AI_Assistant.py`
3. **Add Monitoring**: Integrate LangSmith and display metrics in `pages/3_📊_Monitoring.py`
4. **Run Evaluations**: Test the system using the evaluation framework
5. **Optimize Performance**: Fine-tune chunking strategies and retrieval parameters

## Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [Google Vertex AI](https://cloud.google.com/vertex-ai/docs)
- [LangChain](https://python.langchain.com/docs/get_started/introduction)
- [ChromaDB](https://docs.trychroma.com/)

## License

This project is for educational and demonstration purposes.

## Support

For issues or questions, please refer to the project documentation or contact the development team.

---

**Built with ❤️ using Streamlit & Google Vertex AI**

