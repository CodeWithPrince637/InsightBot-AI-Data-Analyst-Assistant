# InsightBot - AI Data Analyst Assistant

I built InsightBot to solve a simple problem. In daily data work, we spend a lot of time searching inside long PDF reports. This app lets you upload a PDF or CSV file and ask questions in simple English. For PDF files, it answers only from the document and also tells the page number, so you can verify the answer yourself.

## Features

- Upload PDF and CSV files
- Ask questions in simple English
- Answers generated only from the uploaded document
- Page number citation with every answer
- If the answer is not in the document, the app clearly says so
- CSV preview with row and column count

## Tech Stack

- Python
- Streamlit for the web interface
- LangChain for the RAG pipeline
- Groq LLM (openai/gpt-oss-20b) for answer generation
- HuggingFace Embeddings (all-MiniLM-L6-v2, 384 dimensions)
- FAISS vector database for similarity search
- pypdf for PDF reading
- Pandas for CSV reading

## How It Works

1. User uploads a PDF file.
2. Text is extracted page by page, along with page numbers.
3. Text is split into chunks of 500 characters with 50 character overlap.
4. Chunks are converted into embeddings.
5. Embeddings are stored in the FAISS vector database.
6. The user question is converted into an embedding and the top 3 similar chunks are retrieved.
7. Retrieved chunks are given to the LLM with a strict instruction to answer only from the text.
8. The answer is shown with the page number as citation.

## How to Run

1. Clone this repository.
2. Install the dependencies:

   pip install -r requirements.txt

3. Create a .env file and add your Groq API key:

   GROQ_API_KEY=your_api_key_here

4. Run the app:

   streamlit run app.py

## Future Improvements

- Excel file support
- Automation for daily report generation
- Scheduled refresh using GitHub Actions
- Agent tools for SQL and data analysis tasks

## Author

Anish Ranjan
Data Analyst | SQL, Python, Pandas, Power BI, Excel, Generative AI