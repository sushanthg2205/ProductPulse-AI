# ProductPulse AI – Retail Product Intelligence & Support Copilot

An AI-powered retail product intelligence platform that combines Data Engineering, Databricks, Retrieval-Augmented Generation (RAG), and LLM-based tool planning to help customers explore products and understand product information.

## 1. Project Overview

Retail businesses manage large amounts of product information, customer reviews, inventory data, and product documentation.

Finding relevant products, comparing product performance, analyzing customer feedback, and answering product-related questions can be time-consuming.

ProductPulse AI addresses these challenges through a data engineering pipeline and an AI-powered customer support assistant.

The platform provides:

- Product search using natural-language questions.
- Product comparison.
- Customer review analysis.
- Category-wise product analytics.
- Product manual question answering using RAG.
- Interactive inventory and analytics dashboard.
- CSV, Excel, and PDF dashboard exports.

## 2. Business Problem

Retailers need a unified way to understand product performance and provide quick, accurate answers to customer questions.

Traditional approaches often require customers or employees to search multiple tables, reports, and documents manually.

ProductPulse AI combines structured retail data and unstructured product documentation into one application.

## 3. Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy, PySpark |
| Data Platform | Databricks |
| Data Storage | Delta Lake |
| Data Organization | Unity Catalog |
| Querying | Databricks SQL |
| LLM | Qwen3 Next 80B A3B Instruct |
| Embeddings | GTE Large EN |
| RAG | PDF extraction, text chunking, embeddings, semantic retrieval |
| AI Integration | Databricks AI Gateway |
| Frontend | Streamlit |
| Database Connectivity | Databricks SQL Connector |
| Testing | Pytest |
| Reporting | CSV, Excel, PDF |

## 4. Architecture

```text
                 RETAIL DATA SOURCES
                         |
             Products and Customer Reviews
                         |
                         v
                  DATA INGESTION
                         |
                         v
                   BRONZE LAYER
                  Raw Ingested Data
                         |
                         v
                   SILVER LAYER
             Cleaning and Data Validation
                         |
                         v
                    GOLD LAYER
             Product and Category Analytics
                         |
                         v
                    DATABRICKS
                Unity Catalog + Delta
                         |
             +-----------+-----------+
             |                       |
             v                       v
       STRUCTURED DATA          PDF DOCUMENTS
             |                       |
             |                 PDF Extraction
             |                       |
             |                  Text Chunking
             |                       |
             |                   Embeddings
             |                       |
             |                 Semantic Search
             |                       |
             +-----------+-----------+
                         |
                         v
                    AI AGENT
              LLM-Based Tool Planning
                         |
       +-----------------+-----------------+
       |                 |                 |
       v                 v                 v
  Product Search   Product Compare   Review Analysis
       |
       +-----------------+-----------------+
                         |
                         v
                CATEGORY ANALYTICS
                         |
                         v
                   STREAMLIT APP
                  /             \
                 v               v
            AI CHATBOT       DASHBOARD
```

**Implementation note:** The local CSV-based Bronze, Silver, and Gold pipeline demonstrates data processing. The Databricks environment contains the Delta product, review, and manual chunk tables used by the connected application.

## 5. Data Engineering Pipeline

The project uses a Bronze–Silver–Gold data processing approach.

### Bronze Layer

- Ingests product and customer review data.
- Adds ingestion timestamps.
- Stores raw ingested records.

### Silver Layer

- Removes duplicate records.
- Validates mandatory fields.
- Checks product prices and stock quantities.
- Validates review ratings.
- Performs data quality checks.

### Gold Layer

- Calculates product review statistics.
- Calculates average review ratings.
- Identifies positive and negative reviews.
- Generates category-wise product analytics.
- Produces analytics-ready datasets.

## 6. RAG Pipeline – Product Manual Question Answering

ProductPulse AI includes a Retrieval-Augmented Generation pipeline.

### Processing Steps

1. Load a product manual PDF.
2. Extract text using PyPDF.
3. Split the extracted text into smaller chunks.
4. Generate embeddings for the chunks.
5. Store embeddings and chunk information in a Databricks Delta table.
6. Convert the customer question into an embedding.
7. Retrieve relevant chunks using cosine similarity.
8. Pass retrieved context to the LLM.
9. Generate a customer-friendly answer.

**Embedding model:** `system.ai.gte-large-en`

**LLM:** `system.ai.qwen3-next-80b-a3b-instruct`

The project uses a synthetic Samsung Galaxy S24 sample manual created for demonstration and testing. It is not official Samsung manufacturer documentation.

## 7. AI Agent Capabilities

The AI agent uses LLM-based tool planning to select the appropriate function based on the customer's question.

| Agent Tool | Purpose |
|---|---|
| Product Search | Finds products using filters such as brand, category, price, and rating |
| Product Comparison | Compares two products using their attributes and review information |
| Review Analysis | Retrieves customer reviews and calculates review statistics |
| Category Analytics | Provides category-wise product performance metrics |
| Manual Search | Retrieves relevant product manual information using RAG |

### Example Customer Questions

**Product Search**

Show me Samsung mobile phones below INR 50,000.

**Product Comparison**

Compare product P101 and product P102.

**Review Analysis**

Show me all customer reviews for product P101.

**Category Analytics**

Show me category-wise product analytics.

**Manual Question Answering**

How should I take care of the Samsung Galaxy S24 battery?

## 8. Streamlit Application

The application provides two main interfaces.

### AI Chatbot

- Natural-language product questions.
- AI-powered product search.
- Product comparisons.
- Customer review summaries.
- Category analytics.
- Manual-based question answering.
- Chat history and error handling.

### Product Dashboard

- Total products.
- Total stock.
- Average product rating.
- Inventory value.
- Category-wise analytics.
- Low-stock monitoring.
- Customer review ratings.
- Customer sentiment analysis.
- Product inventory table.

### Report Downloads

The dashboard supports:

- CSV export.
- Excel export.
- PDF report generation.

## 9. Testing

The project includes unit and integration tests using Pytest.

### Unit Tests

- Validate Databricks connection configuration.
- Test AI response generation.
- Verify that synthetic manual information is correctly identified.

### Integration Tests

- Verify product table record count.
- Verify review table record count.
- Verify manual chunk table record count.

**Latest test result:** 7 tests passed.

Run the tests from the project root:

```powershell
python -m pytest .\tests -v --tb=short
```

To generate a test report:

```powershell
python -m pytest .\tests -v --tb=short --junitxml=.\tests\test-results.xml
```

Note: Integration tests require valid Databricks credentials and access to the configured SQL Warehouse.

## 10. Project Structure

```text
ProductPulse-AI/
|
|-- app/
|   |-- app.py
|   |-- pages/
|   |   `-- 1_Product_Dashboard.py
|   `-- utils/
|       |-- databricks_client.py
|       `-- productpulse_agent.py
|
|-- data/
|   |-- generate_data.py
|   |-- products.csv
|   |-- reviews.csv
|   |-- bronze/
|   |-- silver/
|   |-- gold/
|   |-- pdfs/
|   |-- extracted/
|   |-- chunks/
|   `-- embeddings/
|
|-- notebooks/
|
|-- resources/
|
|-- src/
|   |-- bronze/
|   |-- silver/
|   |-- gold/
|   |-- documents/
|   `-- rag/
|
|-- tests/
|   |-- unit/
|   |   |-- test_databricks_client.py
|   |   `-- test_productpulse_agent.py
|   |-- integration/
|   |   `-- test_databricks_tables.py
|   `-- test-results.xml
|
|-- requirements.txt
|-- .gitignore
`-- README.md
```

## 11. Installation and Setup

### Prerequisites

- Python 3.11
- Databricks workspace
- Databricks SQL Warehouse
- Databricks access token with required permissions

### Step 1 – Clone the Repository

```powershell
git clone https://github.com/sushanthg2205/ProductPulse-AI.git

cd ProductPulse-AI
```

### Step 2 – Create a Virtual Environment

```powershell
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3 – Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### Step 4 – Configure Environment Variables

Create a `.env` file in the project root.

Add your own Databricks connection details:

```text
DATABRICKS_SERVER_HOSTNAME=your-workspace-host
DATABRICKS_HTTP_PATH=your-sql-warehouse-http-path
DATABRICKS_TOKEN=your-access-token
```

Never commit `.env` or expose your Databricks access token.

### Step 5 – Run the Application

```powershell
python -m streamlit run app/app.py
```

The application will open in your browser.


## 📸 Project Screenshots

### 1. Product Search
![Product Search](screenshots/1.Product_Search.png)

### 2. Product Comparison
![Product Comparison](screenshots/02_Product_Comparison.png)

### 3. Customer Review Analysis
![Customer Review Analysis](screenshots/03_Customer_Review_Analysis.png.png)

### 4. Category Analytics
![Category Analytics](screenshots/04_Category_Analytics.png)

### 5. RAG Manual Search
![RAG Manual Search](screenshots/05_RAG_Manual_Search.png)

### 6. Product Dashboard
![Product Dashboard](screenshots/06_Product_Dashboard.png.png)

### 7. Databricks Products Table
![Products Table](screenshots/08a_Databricks_Products_Table.png)

### 8. Databricks Reviews Table
![Reviews Table](screenshots/08b_Databricks_Reviews_Table.png)

### 9. Databricks Manual Chunks Table
![Manual Chunks Table](screenshots/8c_Databricks_Manual_Chunks_Table.png)

---

## GitHub Repository

[ProductPulse AI – GitHub](https://github.com/sushanthg2205/ProductPulse-AI)

## Author

**Sushanth Gundati**

Data Engineering | Python | SQL | Databricks | PySpark | GenAI
