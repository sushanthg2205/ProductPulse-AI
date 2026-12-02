import json
import os
import numpy as np
import requests

from utils.databricks_client import (
    get_databricks_connection,
    execute_query
)

# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

LLM_MODEL = "system.ai.qwen3-next-80b-a3b-instruct"
EMBEDDING_MODEL = "system.ai.gte-large-en"


# --------------------------------------------------
# SQL HELPERS
# --------------------------------------------------

def sql_string(value):
    """Safely escape a value used as a SQL string literal."""
    return "'" + str(value).replace("'", "''") + "'"


def query_as_dicts(query):
    """Execute SQL and return records as dictionaries."""

    with get_databricks_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query)

            columns = [
                item[0] for item in cursor.description
            ]

            return [
                dict(zip(columns, row))
                for row in cursor.fetchall()
            ]


# --------------------------------------------------
# AI MODEL HELPER
# --------------------------------------------------


def call_ai(model_name, prompt):
    """Call Databricks models through the AI Gateway."""

    host = os.getenv("DATABRICKS_SERVER_HOSTNAME")
    token = os.getenv("DATABRICKS_TOKEN")

    if not host or not token:
        raise ValueError("Databricks AI Gateway credentials are missing.")

    base_url = f"https://{host}/ai-gateway/mlflow/v1"

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    # GTE Large: generate embeddings
    if model_name == EMBEDDING_MODEL:

        response = requests.post(
            f"{base_url}/embeddings",
            headers=headers,
            json={
                "model": model_name,
                "input": prompt
            },
            timeout=60
        )

        if response.status_code != 200:
            raise RuntimeError(
                f"Embedding API error {response.status_code}: "
                f"{response.text[:1000]}"
            )

        embedding = response.json()["data"][0]["embedding"]

        # Preserve the JSON string format expected by search_manual()
        return json.dumps(embedding)

    # Qwen: generate text
    response = requests.post(
        f"{base_url}/chat/completions",
        headers=headers,
        json={
            "model": model_name,
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "max_tokens": 2048
        },
        timeout=60
    )

    if response.status_code != 200:
        raise RuntimeError(
            f"Chat API error {response.status_code}: "
            f"{response.text[:1000]}"
        )

    answer = response.json()["choices"][0]["message"]["content"]

    if not answer:
        raise RuntimeError("AI model returned an empty response.")

    return answer



# --------------------------------------------------
# CATEGORY NORMALIZATION
# --------------------------------------------------

def normalize_category(category):

    if not category:
        return None

    mapping = {
        "mobile phones": "Mobile",
        "mobiles": "Mobile",
        "mobile": "Mobile",
        "laptops": "Laptop",
        "laptop": "Laptop",
        "cameras": "Camera",
        "camera": "Camera",
        "televisions": "Television",
        "television": "Television",
        "tv": "Television",
        "headphones": "Headphones",
        "headphone": "Headphones"
    }

    value = category.strip().lower()

    return mapping.get(value, value.title())


# --------------------------------------------------
# TOOL SELECTION
# --------------------------------------------------

def select_agent_tool(question):

    prompt = f"""
    Select exactly one tool for this retail assistant.

    Available tools:
    search_products
    compare_products_by_id
    get_product_reviews
    get_category_analytics
    search_manual

    Rules:
    - Product search: search_products
    - Compare two products: compare_products_by_id
    - Customer review questions: get_product_reviews
    - Category statistics: get_category_analytics
    - Product manual or usage questions: search_manual

    Return only the tool name.

    Customer question: {question}
    """

    response = call_ai(LLM_MODEL, prompt).strip().lower()

    allowed_tools = [
        "search_products",
        "compare_products_by_id",
        "get_product_reviews",
        "get_category_analytics",
        "search_manual"
    ]

    if response not in allowed_tools:
        raise ValueError("AI selected an unsupported tool.")

    return response


# --------------------------------------------------
# PARAMETER EXTRACTION
# --------------------------------------------------

def extract_parameters(question):

    prompt = f"""
    Extract information from this retail customer question.

    Return only valid JSON with these keys:
    brand, category, max_price, min_rating,
    product_id_1, product_id_2

    Use null if a value is unavailable.
    Numeric values must be numbers or null.

    Customer question: {question}
    """

    response = call_ai(LLM_MODEL, prompt)

    response = (
        response
        .replace("```json", "")
        .replace("```", "")
        .strip()
    )

    parameters = json.loads(response)

    parameters["category"] = normalize_category(
        parameters.get("category")
    )

    return parameters


# --------------------------------------------------
# TOOL 1: PRODUCT SEARCH
# --------------------------------------------------

def search_products(params):

    conditions = []

    brand = params.get("brand")
    category = params.get("category")
    max_price = params.get("max_price")
    min_rating = params.get("min_rating")

    if brand:
        conditions.append(
            f"LOWER(brand) = LOWER({sql_string(brand)})"
        )

    if category:
        conditions.append(
            f"LOWER(category) = LOWER({sql_string(category)})"
        )

    if max_price is not None:
        conditions.append(
            f"price <= {float(max_price)}"
        )

    if min_rating is not None:
        conditions.append(
            f"rating >= {float(min_rating)}"
        )

    where_clause = ""

    if conditions:
        where_clause = "WHERE " + " AND ".join(conditions)

    query = f"""
        SELECT
            product_id,
            product_name,
            category,
            brand,
            price,
            rating,
            stock,
            warranty,
            review_count,
            average_review_rating,
            positive_reviews,
            negative_reviews
        FROM productpulse.rag.products
        {where_clause}
        ORDER BY rating DESC
    """

    return query_as_dicts(query)


# --------------------------------------------------
# TOOL 2: PRODUCT COMPARISON
# --------------------------------------------------

def compare_products_by_id(params):

    id1 = params.get("product_id_1")
    id2 = params.get("product_id_2")

    if not id1 or not id2:
        raise ValueError(
            "Please provide two product IDs to compare."
        )

    query = f"""
        SELECT
            product_id,
            product_name,
            brand,
            category,
            price,
            rating,
            stock,
            warranty,
            review_count,
            average_review_rating,
            positive_reviews,
            negative_reviews
        FROM productpulse.rag.products
        WHERE product_id IN (
            {sql_string(id1)},
            {sql_string(id2)}
        )
    """

    return query_as_dicts(query)


# --------------------------------------------------
# TOOL 3: CUSTOMER REVIEWS
# --------------------------------------------------

def get_product_reviews(params):

    product_id = params.get("product_id_1")

    if not product_id:
        raise ValueError(
            "Please provide a product ID to retrieve reviews."
        )

    query = f"""
        SELECT
            review_id,
            product_id,
            rating,
            review
        FROM productpulse.rag.reviews
        WHERE product_id = {sql_string(product_id)}
        ORDER BY review_id
    """

    reviews = query_as_dicts(query)

    summary_query = f"""
        SELECT
            COUNT(*) AS total_reviews,
            AVG(rating) AS average_rating,
            SUM(CASE WHEN rating >= 4 THEN 1 ELSE 0 END)
                AS positive_reviews,
            SUM(CASE WHEN rating <= 2 THEN 1 ELSE 0 END)
                AS negative_reviews
        FROM productpulse.rag.reviews
        WHERE product_id = {sql_string(product_id)}
    """

    summary = query_as_dicts(summary_query)

    return {
        "product_id": product_id,
        "customer_reviews": reviews,
        "review_summary": summary[0]
    }


# --------------------------------------------------
# TOOL 4: CATEGORY ANALYTICS
# --------------------------------------------------

def get_category_analytics():

    query = """
        SELECT
            category,
            COUNT(*) AS total_products,
            ROUND(AVG(price), 2) AS average_product_price,
            ROUND(AVG(rating), 2) AS average_product_rating,
            SUM(stock) AS total_stock,
            SUM(review_count) AS total_reviews
        FROM productpulse.rag.products
        GROUP BY category
        ORDER BY average_product_price DESC
    """

    return query_as_dicts(query)


# --------------------------------------------------
# TOOL 5: MANUAL SEARCH / RAG
# --------------------------------------------------

def search_manual(question, top_k=2):

    query_embedding = np.array(
        json.loads(
            call_ai(EMBEDDING_MODEL, question)
        )
    ).reshape(1, -1)

    chunks = query_as_dicts("""
        SELECT
            chunk_id,
            source_file,
            chunk_text,
            embedding
        FROM productpulse.rag.manual_chunks
    """)

    results = []

    for chunk in chunks:

        chunk_embedding = np.array(
            chunk["embedding"]
        ).reshape(1, -1)

        denominator = (
            np.linalg.norm(query_embedding)
            * np.linalg.norm(chunk_embedding)
        )

        if denominator == 0:
            continue

        similarity = float(
            np.dot(
                query_embedding,
                chunk_embedding.T
            )[0][0] / denominator
        )

        results.append({
            "chunk_id": chunk["chunk_id"],
            "source_file": chunk["source_file"],
            "chunk_text": chunk["chunk_text"],
            "similarity": similarity
        })

    results.sort(
        key=lambda item: item["similarity"],
        reverse=True
    )

    return results[:top_k]


# --------------------------------------------------
# TOOL EXECUTION
# --------------------------------------------------

def execute_agent_tool(tool_name, params, question):

    if tool_name == "search_products":
        return search_products(params)

    elif tool_name == "compare_products_by_id":
        return compare_products_by_id(params)

    elif tool_name == "get_product_reviews":
        return get_product_reviews(params)

    elif tool_name == "get_category_analytics":
        return get_category_analytics()

    elif tool_name == "search_manual":
        return search_manual(question)

    raise ValueError("Unsupported agent tool.")


# --------------------------------------------------
# CUSTOMER ANSWER GENERATION
# --------------------------------------------------



    
# CUSTOMER ANSWER GENERATION
def generate_customer_answer(question, tool_result):

    context = json.dumps(
        tool_result,
        ensure_ascii=True,
        default=str
    )

    prompt = f"""
    You are ProductPulse AI, a helpful retail shopping assistant.

    Answer the customer's question using only the supplied data.

    Rules:
    - Do not invent product details.
    - Use Indian Rupees for prices.
    - Show product names and IDs when available.
    - Explain review information accurately.
    - For manual questions, use the retrieved manual text.
    - The product manual in this project is a synthetic sample
      document created for demonstration and testing.
    - Never describe this sample document as an official
      Samsung manual or official manufacturer documentation.
    - When answering manual questions, refer to it as
      the sample product manual.
    - If no matching information exists, say so clearly.
    - Keep the response simple and customer-friendly.

    Customer question:
    {question}

    Retrieved data:
    {context}
    """

    return call_ai(LLM_MODEL, prompt)
# --------------------------------------------------
# MAIN PRODUCTPULSE AI AGENT
# --------------------------------------------------

def productpulse_agent(question):

    try:

        tool_name = select_agent_tool(question)

        params = extract_parameters(question)

        tool_result = execute_agent_tool(
            tool_name,
            params,
            question
        )

        answer = generate_customer_answer(
            question,
            tool_result
        )

        return answer

    except Exception as error:

        print("PRODUCTPULSE AGENT ERROR:", str(error))

        return (
            "Sorry, I could not process your question. "
            "Please try again."
        )
