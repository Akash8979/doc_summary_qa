# -- CREATE TABLE documents (
# --     id SERIAL PRIMARY KEY,
# --     filename TEXT,
# --     file_path TEXT,
# --     uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
# -- );

# -- CREATE TABLE document_chunks (
# --     id SERIAL PRIMARY KEY,
# --     document_id INTEGER,
# --     content TEXT,
# --     embedding VECTOR(768),
# --     page INTEGER,
# --     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
# -- );