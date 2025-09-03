# RAG with MariaDB Demo

This project demonstrates how to build a **Retrieval-Augmented Generation (RAG)** pipeline using:
- **MariaDB** for structured data storage  
- **FAISS** for semantic search  
- **Hugging Face Transformers** for local LLM/Q&A models (no API keys required)

The pipeline connects to a MariaDB database, retrieves rows from a `USER` table, builds embeddings, and allows you to ask natural language questions about the data.

---

## 📂 Setup

### 1. Create the Database & Table

Run the following SQL commands in MariaDB:

```sql
CREATE DATABASE MBE;

USE MBE;

CREATE TABLE `USER` (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    department VARCHAR(100),
    status ENUM('Y', 'N') NOT NULL DEFAULT 'Y'
);

INSERT INTO `USER` (name, department, status) VALUES
('Alice Johnson', 'Finance', 'Y'),
('Bob Smith', 'IT', 'N'),
('Charlie Brown', 'HR', 'Y'),
('Diana Prince', 'Marketing', 'Y'),
('Ethan Hunt', 'Operations', 'N');
