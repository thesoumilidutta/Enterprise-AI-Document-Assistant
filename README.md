# 📄 Enterprise AI Document Assistant

> **Chat with your documents. Get answers, not endless searching.**

An AI-powered **Retrieval-Augmented Generation (RAG)** application that allows users to upload PDF documents and ask questions about their content using semantic search and Gemini AI.

## ✨ Features

* 📤 Upload and process PDF documents
* 📖 Extract text from PDF files
* ✂️ Split documents into manageable text chunks
* 🧠 Generate semantic embeddings using Sentence Transformers
* 🔎 Perform similarity search using ChromaDB
* 🤖 Generate context-aware answers using Google Gemini AI
* 📚 Display relevant document sources
* 🔐 Secure Gemini API-key configuration using environment variables
* 💻 Simple and interactive Streamlit interface

## 🖼️ Application Preview

![Enterprise AI Document Assistant](screenshots/application.png)

The application allows users to upload a PDF, process its contents, ask questions about the document, and receive AI-generated answers along with the relevant retrieved document sections.

## 🧠 How It Works

```text
                PDF Upload
                    │
                    ▼
             Text Extraction
                    │
                    ▼
              Text Chunking
                    │
                    ▼
          Embedding Generation
          (Sentence Transformers)
                    │
                    ▼
             ChromaDB Storage
                    │
                    │
             User Question
                    │
                    ▼
          Question Embedding
                    │
                    ▼
          Semantic Similarity Search
                    │
                    ▼
          Relevant Document Chunks
                    │
                    ▼
              Gemini AI
                    │
                    ▼
          AI Answer + Sources
```

## 🏗️ Project Structure

```text
Enterprise-AI-Document-Assistant/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
├── screenshots/
│   └── application.png
│
└── utils/
    ├── embeddings.py
    ├── llm.py
    ├── pdf_loader.py
    ├── retriever.py
    ├── text_splitter.py
    └── vector_store.py
```

## 🛠️ Tech Stack

| Technology                | Purpose                               |
| ------------------------- | ------------------------------------- |
| **Python**                | Core programming language             |
| **Streamlit**             | Web application interface             |
| **Google Gemini AI**      | AI answer generation                  |
| **ChromaDB**              | Vector database and similarity search |
| **Sentence Transformers** | Semantic text embeddings              |
| **PyPDF**                 | PDF text extraction                   |
| **python-dotenv**         | Environment variable management       |

## 🧩 RAG Architecture

This project uses **Retrieval-Augmented Generation (RAG)** to provide answers based on the content of uploaded documents.

Instead of sending an entire document directly to the AI model, the application follows these steps:

1. The user uploads a PDF.
2. Text is extracted from the document.
3. The extracted text is divided into smaller chunks.
4. Each chunk is converted into a vector embedding using `all-MiniLM-L6-v2`.
5. The embeddings are stored in ChromaDB.
6. The user's question is converted into an embedding.
7. ChromaDB searches for the most relevant document chunks.
8. The retrieved context is passed to Gemini AI.
9. Gemini generates an answer based on the retrieved document content.
10. The application displays the answer and relevant source sections.

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/thesoumilidutta/Enterprise-AI-Document-Assistant.git
```

### 2. Navigate to the Project

```bash
cd Enterprise-AI-Document-Assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Gemini API Key

Create a `.env` file in the project root directory.

Use `.env.example` as a template:

```text
GEMINI_API_KEY=your_gemini_api_key_here
```

Replace `your_gemini_api_key_here` with your actual Gemini API key.

⚠️ **Never upload your `.env` file or expose your API key publicly.**

The `.env` file is excluded from Git using `.gitignore`.

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 💬 Example Questions

After uploading and processing a document, users can ask questions such as:

```text
What is this document about?
```

```text
What are the main topics discussed?
```

```text
What are the key features mentioned?
```

```text
Explain the difference between a group and a team.
```

```text
Summarize the important points of this document.
```

## 📚 Example Workflow

For example, after uploading a document about **Team Building**, a user can ask:

> **What are the characteristics of a team?**

The system retrieves the most relevant sections from the uploaded document and uses Gemini AI to generate a concise answer.

The application also displays the retrieved document sections so users can see the information used to generate the response.

## 🔐 Security

The project uses environment variables to protect the Gemini API key.

The repository contains:

```text
.env.example
```

which provides a safe template without exposing any secret credentials.

The actual:

```text
.env
```

file is ignored by Git and should **never** be committed to the repository.

## 🎯 Use Cases

The Enterprise AI Document Assistant can be used for:

* 📚 Academic document analysis
* 🏢 Enterprise knowledge retrieval
* 📄 Technical documentation
* 📋 Project reports
* 🔬 Research papers
* 📝 Study materials
* 📖 Internal document search

## 🌟 Key Highlights

* **Semantic Search** instead of simple keyword matching
* **Context-aware AI responses**
* **Source-aware answers**
* **Persistent vector storage**
* **PDF-based knowledge retrieval**
* **Simple and user-friendly interface**
* **Secure API-key handling**

## 🔮 Future Improvements

Possible future enhancements include:

* 📑 Support for multiple document formats
* 💬 Conversation history
* 👥 Multi-user document management
* 🔐 Authentication and access control
* ☁️ Cloud deployment
* 📊 Document analytics
* 🗂️ Multiple document collections
* ⚡ Improved response caching

## 👩‍💻 Author

**Soumili Dutta**

GitHub: https://github.com/thesoumilidutta

## ⭐ Project

If you find this project useful, consider giving it a ⭐ on GitHub.

---

**Enterprise AI Document Assistant — Turn documents into conversations.**
