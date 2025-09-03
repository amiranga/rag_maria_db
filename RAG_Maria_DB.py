import mysql.connector
import pandas as pd
from sentence_transformers import SentenceTransformer
import faiss
from transformers import pipeline

# ---------------------------
# 1. Connect to MariaDB and read USER table
# ---------------------------
connection = mysql.connector.connect(
    host="localhost",      # change as needed
    user="root",           # your DB username
    password="root",   # your DB password
    database="MBE"
)

query = "SELECT user_id, name, department, status FROM `USER`;"
df = pd.read_sql(query, connection)
connection.close()

print("✅ Data loaded from DB:")
print(df)

# ---------------------------
# 2. Create embeddings for retrieval
# ---------------------------
embedder = SentenceTransformer("all-MiniLM-L6-v2")  # small, fast model
corpus = df.astype(str).agg(" ".join, axis=1).tolist()
corpus_embeddings = embedder.encode(corpus, convert_to_numpy=True)

dimension = corpus_embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(corpus_embeddings)

# ---------------------------
# 3. Define retrieval function
# ---------------------------
def retrieve(query, top_k=2):
    query_embedding = embedder.encode([query], convert_to_numpy=True)
    distances, indices = index.search(query_embedding, top_k)
    return [corpus[i] for i in indices[0]]

# ---------------------------
# 4. Question Answering pipeline
# ---------------------------
# Instead of big Falcon, use a small QA model that works locally
qa_pipeline = pipeline("question-answering", model="deepset/roberta-base-squad2")

def rag_query(question):
    retrieved_docs = retrieve(question, top_k=3)
    context = "\n".join(retrieved_docs)
    answer = qa_pipeline(question=question, context=context)
    return answer["answer"]

# ---------------------------
# 5. Interactive loop
# ---------------------------
print("\n💬 Ask me questions about the USER table (type 'exit' to quit)\n")

while True:
    user_q = input("Your question: ")
    if user_q.lower() in ["exit", "quit", "q"]:
        print("👋 Goodbye!")
        break

    try:
        result = rag_query(user_q)
        print("👉 Answer:", result, "\n")
    except Exception as e:
        print("⚠️ Error:", e, "\n")
