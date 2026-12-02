# ProductPulse AI – Retail Product Intelligence & Support Copilot



An AI-powered retail product intelligence platform that combines Data Engineering, Databricks, Retrieval-Augmented Generation (RAG), and LLM-based tool planning to help customers explore products and understand product information.



## 1. Project Overview



Retail businesses manage large amounts of product information, customer reviews, inventory data, and product documentation.



Finding relevant products, comparing product performance, analyzing customer feedback, and answering product-related questions can be time-consuming.



**ProductPulse AI** addresses these challenges through a data engineering pipeline and an AI-powered customer support assistant.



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

&#x20;                RETAIL DATA SOURCES

&#x20;                        |

&#x20;            Products and Customer Reviews

&#x20;                        |

&#x20;                        v

&#x20;               DATA INGESTION

&#x20;                        |

&#x20;                        v

&#x20;                BRONZE LAYER

&#x20;             Raw Ingested Data

&#x20;                        |

&#x20;                        v

&#x20;                SILVER LAYER

&#x20;         Cleaning and Data Validation

&#x20;                        |

&#x20;                        v

&#x20;                 GOLD LAYER

&#x20;         Product and Category Analytics

&#x20;                        |

&#x20;                        v

&#x20;                 DATABRICKS

&#x20;             Unity Catalog + Delta

&#x20;                        |

&#x20;            +-----------+-----------+

&#x20;            |                       |

&#x20;            v                       v

&#x20;     STRUCTURED DATA          PDF DOCUMENTS

&#x20;            |                       |

&#x20;            |                 PDF Extraction

&#x20;            |                       |

&#x20;            |                 Text Chunking

&#x20;            |                       |

&#x20;            |                  Embeddings

&#x20;            |                       |

&#x20;            |                 Semantic Search

&#x20;            |                       |

&#x20;            +-----------+-----------+

&#x20;                        |

&#x20;                        v

&#x20;                 AI AGENT

&#x20;            LLM-Based Tool Planning

&#x20;                        |

&#x20;      +-----------------+-----------------+

&#x20;      |                 |                 |

&#x20;      v                 v                 v

&#x20; Product Search   Product Compare    Review Analysis

&#x20;      |

&#x20;      +-----------------+-----------------+

&#x20;                        |

&#x20;                        v

&#x20;               CATEGORY ANALYTICS

&#x20;                        |

&#x20;                        v

&#x20;                 STREAMLIT APP

&#x20;                /             \\

&#x20;               v               v

&#x20;          AI CHATBOT       DASHBOARD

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

- Checks data quality.



### Gold Layer

- Calculates product review statistics.

- Calculates average review ratings.

- Identifies positive and negative reviews.

- Generates category-wise product analytics.

- Produces analytics-ready datasets.



## 6. RAG Pipeline – Product Manual Question Answering



ProductPulse AI includes a Retrieval-Augmented Generation pipeline.



Processing steps:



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

- Show me Samsung mobile phones below â‚¹50,000.



**Product Comparison**

- Compare product P101 and product P102.



**Review Analysis**

- Show me all customer reviews for product P101.



**Category Analytics**

- Show me category-wise product analytics.



**Manual Question Answering**

- How should I take care of the Samsung Galaxy S24 battery?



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



## 9. Project Structure



```text

ProductPulse-AI/

|

â”œâ”€â”€ app/

â”‚   â”œâ”€â”€ app.py

â”‚   â”œâ”€â”€ pages/

â”‚   â”‚   â””â”€â”€ 1_Product_Dashboard.py

â”‚   â””â”€â”€ utils/

â”‚       â”œâ”€â”€ databricks_client.py

â”‚       â””â”€â”€ productpulse_agent.py

|

â”œâ”€â”€ data/

â”‚   â”œâ”€â”€ generate_data.py

â”‚   â”œâ”€â”€ products.csv

â”‚   â”œâ”€â”€ reviews.csv

â”‚   â”œâ”€â”€ bronze/

â”‚   â”œâ”€â”€ silver/

â”‚   â”œâ”€â”€ gold/

â”‚   â”œâ”€â”€ pdfs/

â”‚   â”œâ”€â”€ extracted/

â”‚   â”œâ”€â”€ chunks/

â”‚   â””â”€â”€ embeddings/

|

â”œâ”€â”€ notebooks/

|

â”œâ”€â”€ resources/

|

â”œâ”€â”€ src/

â”‚   â”œâ”€â”€ bronze/

â”‚   â”œâ”€â”€ silver/

â”‚   â”œâ”€â”€ gold/

â”‚   â”œâ”€â”€ documents/

â”‚   â””â”€â”€ rag/

|

â”œâ”€â”€ tests/

â”‚   â”œâ”€â”€ unit/

â”‚   â”‚   â”œâ”€â”€ test_databricks_client.py

â”‚   â”‚   â””â”€â”€ test_productpulse_agent.py

â”‚   â”œâ”€â”€ integration/

â”‚   â”‚   â””â”€â”€ test_databricks_tables.py

â”‚   â””â”€â”€ test-results.xml

|

â”œâ”€â”€ requirements.txt

â”œâ”€â”€ .gitignore

â””â”€â”€ README.md

```



## 10. Installation and Setup



### Prerequisites



- Python 3.11

- Databricks workspace

- Databricks SQL Warehouse

- Databricks access token with required permissions



### Step 1 – Clone the repository



```bash

git clone https://github.com/sushanthg2205/ProductPulse-AI.git



cd ProductPulse-AI

```



### Step 2 – Create a virtual environment



```bash

python -m venv venv

```



Activate it on Windows:



```powershell

.\venv\Scripts\Activate.ps1

```



### Step 3 – Install dependencies



```bash

python -m pip install -r requirements.txt

```



### Step 4 – Configure environment variables



Create a `.env` file in the project root.



Add your own Databricks connection details:



```env

DATABRICKS_SERVER_HOSTNAME=your-workspace-host

DATABRICKS_HTTP_PATH=your-sql-warehouse-http-path

DATABRICKS_TOKEN=your-access-token

```



Never commit `.env` or expose your Databricks access token.



### Step 5 – Run the application



```bash

python -m streamlit run app/app.py

```





