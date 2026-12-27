# InsightBot - AI Data Analyst Assistant
**Live App:** https://insightbot-anish-ranjan.streamlit.app

I built InsightBot for a common problem in data analytics. We spend a lot of time searching inside long PDF reports to find one answer. This app lets you upload a PDF or CSV file and ask questions in plain English. For PDF files, it answers only from the document and also tells the page number, so you can verify the answer yourself.

This project combines my Data Analyst experience with Generative AI. Instead of using AI only for chatting, I used it for a real analytics task: finding answers from documents quickly, with proof.

## Key Features

- Upload PDF and CSV files from a simple web interface
- Ask questions in natural language, no SQL or code needed
- Retrieval-Augmented Generation (RAG) based answers, grounded in the uploaded document
- Page number citation with every answer for verification
- Hallucination control: if the answer is not present in the document, the app clearly says so instead of guessing
- CSV preview with row count, column count and first rows using Pandas

## Tech Stack

| Area | Technology |
| :--- | :--- |
| Language | Python |
| Web Interface | Streamlit |
| RAG Framework | LangChain |
| LLM | Groq API (openai/gpt-oss-20b) |
| Embeddings | HuggingFace sentence-transformers (all-MiniLM-L6-v2, 384 dimensions) |
| Vector Database | FAISS |
| PDF Processing | pypdf |
| Data Handling | Pandas |

## How It Works

1. User uploads a PDF file through the Streamlit interface.
2. Text is extracted page by page using pypdf, and the page number is stored with every page.
3. The text is split into chunks of 500 characters with 50 characters overlap using RecursiveCharacterTextSplitter.
4. Each chunk is converted into a 384-dimension embedding using the all-MiniLM-L6-v2 model.
5. Embeddings are stored in a FAISS vector index along with page number metadata.
6. When the user asks a question, the question is converted into an embedding and the top 3 most similar chunks are retrieved.
7. Retrieved chunks are passed to the LLM with a strict instruction to answer only from the given text.
8. The final answer is displayed with the source page number.

## Design Decisions

- **Chunk size 500 with 50 overlap:** Small enough for accurate retrieval, and overlap ensures that a sentence broken at the chunk boundary is not lost.
- **Top 3 chunks (k=3):** Enough context for a correct answer while keeping token usage and response time low.
- **Page metadata stored with every chunk:** This is what makes citation possible. Without metadata, the answer would have no proof.
- **Temperature 0:** Keeps answers stable and factual instead of creative, which is important for business documents.
- **Strict prompt instruction:** The model is told to answer only from the retrieved text. This reduces hallucination, which is the biggest risk in enterprise AI use.
- **API key in .env file:** The Groq API key is loaded from environment variables and is never pushed to 【entity-GitHub¦canonical_name=GitHub】.

## Project Structure

InsightBot-AI-Data-Analyst-Assistant/
- app.py - Main Streamlit application and RAG pipeline
- requirements.txt - Python dependencies
- README.md - Project documentation
- .gitignore - Files excluded from Git, including .env

## How to Run Locally

1. Clone this repository:

   git clone https://github.com/CodeWithPrince637/InsightBot-AI-Data-Analyst-Assistant.git

2. Move into the project folder:

   cd InsightBot-AI-Data-Analyst-Assistant

3. Install the dependencies:

   pip install -r requirements.txt

4. Create a .env file in the project folder and add your Groq API key:

   GROQ_API_KEY=your_api_key_here

5. Run the application:

   streamlit run app.py

6. Open the local URL shown in the terminal, upload a PDF or CSV file, and ask your question.

## Example

Question: Why are you leaving your current job?

Answer: I want to learn new work and grow my skills. (Page 9)

## What I Learned

- How a complete RAG pipeline works end to end, from document loading to answer generation
- Why chunking strategy and metadata directly affect answer quality
- How embeddings and vector search find meaning, not just matching keywords
- How prompt design controls hallucination in business use cases
- How to build and share a working AI application using Streamlit, Git and GitHub

## Future Improvements

- Excel file support along with PDF and CSV
- Question answering on CSV data using Pandas agent
- Automation for daily report generation and summary emails
- Scheduled data refresh using GitHub Actions
- Agent tools for SQL generation and data analysis tasks
- Deployment on Streamlit Community Cloud with a public link

## Author

**Anish Ranjan**
Data Analyst | SQL, Python, Pandas, Power BI, Excel, Generative AI

LinkedIn: linkedin.com/in/anish-ranjan-549829233
【entity-GitHub¦canonical_name=GitHub】: 【entity-github¦canonical_name=GitHub】.com/CodeWithPrince637
