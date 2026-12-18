# RAG Project – Python & Gemini

## About the Project
This project is based on Retrieval-Augmented Generation (RAG) using Python and Google's Gemini API.

The main goal is to understand how documents are converted into embeddings, how relevant information is retrieved using cosine similarity, and how an LLM generates answers based on the retrieved context.

## Technologies Used
- Python
- Google Gemini API
- NumPy
- Gemini Embedding Model
- VS Code
- Git & GitHub

## Project Features
- Text document processing
- Text embeddings generation
- Question embeddings generation
- Cosine similarity calculation
- Relevant document retrieval
- AI-generated answers using Gemini

## Project Structure

```text
LLM eng/
│
├── RAG/
│   ├── chunking.py
│   ├── emb.py
│   ├── emb1.py
│   ├── emb_with_num.py
│   ├── mutiple.py
│   ├── project.py
│   └── retr1.py
│
├── data.text
├── error_h.py
├── gemini_test.py
├── stream_test.py
└── README.md
```

## How It Works

1. Load text documents.
2. Generate embeddings using Gemini.
3. Convert documents into numerical vectors.
4. Generate an embedding for the user question.
5. Calculate cosine similarity.
6. Retrieve the most relevant document.
7. Generate the final answer using Gemini.

## Installation

Install the required libraries:

```bash
pip install google-genai numpy python-dotenv
```

## API Key Setup

Create a `.env` file in the project folder:

```env
GEMINI_API_KEY=your_api_key_here
```

Load the API key securely using Python.

Never upload your API key to GitHub.

## Run the Project

```bash
python RAG/project.py
```

## Learning Objectives

- Understanding RAG architecture
- Learning text embeddings
- Understanding vector similarity
- Learning document retrieval
- Working with Large Language Models (LLMs)

## Author

Ruchit Dhangar

GitHub: https://github.com/Ruchit182005

## Project Status

Learning and Development 🚀
