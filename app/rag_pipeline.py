import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_postgres import PGVector
from langchain_core.documents import Document
from app.connection import get_connection
from app.env import CONNECTION_STRING,MODEL,EMBEDDING_MODEL,COLLECTION_NAME
from langchain_ollama import OllamaEmbeddings

# embeddings model (using Ollama)
model_ = MODEL
embedding_model = EMBEDDING_MODEL
embedding_function = OllamaEmbeddings(
    model=embedding_model
)

# store chunks in postgres vector db
vector_store = PGVector(
    connection=CONNECTION_STRING,
    embeddings=embedding_function,
    collection_name=COLLECTION_NAME
)

print("Document successfully indexed")


def process_pdf(file_path):
    conn = get_connection()
    cursor = conn.cursor()

    # Save document in 'documents' table
    filename = os.path.basename(file_path)
    cursor.execute(
        "INSERT INTO documents (filename,file_path) VALUES (%s,%s) RETURNING id",
        (filename,file_path)
    )
    document_id = cursor.fetchone()[0]
    conn.commit()
    # Load PDF
    loader = PyPDFLoader(file_path)
    pdf_docs = loader.load()
    # Check the number of pages
    # print("Number of pages in the PDF:",len(pdf_docs))

    # print(pdf_docs[2].page_content)

    # Split into chunks
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    chunks = splitter.split_documents(pdf_docs)

    # Prepare chunks with metadata
    lc_chunks = []
    for i, chunk in enumerate(chunks):
        lc_chunks.append(
            Document(
                page_content=chunk.page_content,
                metadata={"document_id": document_id, "page": i+1, "filename": filename}
            )
        )

    # Add to vector store (embeddings generated internally)
    ids = vector_store.add_documents(lc_chunks)
    print("Inserted IDs:", ids)