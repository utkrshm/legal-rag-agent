# Legal RAG Assistant

A Legal Question-Answering system powered by LLMWare and Groq, designed to provide intelligent responses to legal document queries using RAG (Retrieval Augmented Generation). This system uses the LLMWare library for document processing and embeddings, combined with Groq's LLaMA model for generating contextual responses to legal queries.

## Features

- Document Management with LLMWare Library for efficient document processing
- Semantic Search using FAISS vector database for accurate context retrieval
- High-performance responses using Groq's LLaMA 3.1 model
- Support for multiple document formats (txt, pdf)
- Persistent chat history with context management
- Configurable system prompts for customized behavior

## Project Structure

```tree
├── docs/                    # Document storage
│   └── ...                 # Documents to act as Knowledge base
├── main.py                # Main application entry point with RAG implementation
├── prompts.py            # System and user prompt templates
├── requirements.txt      # Project dependencies
└── .env.example         # Environment variable template
```

## Prerequisites

- Python 3.13
- [Groq API Key](https://console.groq.com/) for LLM access
- Internet connection for API calls

## Setup

1. Clone the repository:

    ```bash
    git clone https://github.com/utkrshm/legal-rag-agent.git
    cd legal-rag-agent
    ```

1. Install dependencies:

    ```bash
    pip install -r requirements.txt
    ```
    This will install:
    - `llmware` - For document processing and embeddings
    - `groq` - Groq API client for LLM interactions
    - `python-dotenv` - For environment variable management

1. Create a `.env` file based on `.env.example`:

    ```env
    GROQ_API_KEY = <YOUR_GROQ_API_KEY>
    LIBRARY_NAME = "legal_library"
    GROQ_MODEL = "llama-3.1-8b-instant"
    VECTOR_DB = "faiss"
    EMBEDDING_MODEL = "mini-lm-sbert"
    ```

## Usage

1. Run the main script:

    ```bash
    python main.py
    ```

1. When prompted, enter the path to your legal documents (defaults to ./docs/). The system will:
    - Create a new document library
    - Process and add your documents
    - Generate vector embeddings for efficient searching

1. Start asking questions about your legal documents. For example:
    - "What are the key terms in the NDA?"
    - "Summarize the main points of the agreement."
    - "What are the obligations mentioned in section 3?"

The assistant will:

- Search through the document library using semantic search
- Find relevant context from your documents
- Generate accurate, context-aware responses

## How It Works

### Document Processing

- Automatic document ingestion using LLMWare's Library system
- Support for multiple document formats (PDF, TXT)
- Efficient vector embeddings generation using mini-LM-SBERT

### Semantic Search

- FAISS vector database for fast similarity search
- Smart document chunking for context preservation
- Relevance-based context retrieval

### Response Generation

- High-performance response generation using Groq's LLaMA 3.1
- Context-aware answers based on document content
- Configurable system prompts for different use cases

## Configuration Options

The system can be configured through environment variables:

- `GROQ_API_KEY`: Your Groq API key
- `LIBRARY_NAME`: Custom name for your document library (default: "legal_library")
- `GROQ_MODEL`: LLaMA model version (default: "llama-3.1-8b-instant")
- `VECTOR_DB`: Vector database type (default: "faiss")
- `EMBEDDING_MODEL`: Embedding model (default: "mini-lm-sbert")

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request