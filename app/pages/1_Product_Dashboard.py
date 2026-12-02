
import streamlit as st
import pandas as pd

from datetime import datetime
from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak
)

from utils.databricks_client import execute_query


# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.title("📊 Product Intelligence Dashboard")

st.write(
    "Retail product, inventory and customer review analytics "
    "powered by Databricks."
)

st.divider()


# --------------------------------------------------
# LOAD DATA FROM DATABRICKS
# --------------------------------------------------

@st.cache_data(ttl=60)
def load_dashboard_data():

    metrics_query = """
        SELECT
            COUNT(*) AS total_products,
            COALESCE(SUM(stock), 0) AS total_stock,
            COALESCE(AVG(rating), 0) AS average_rating,
            COALESCE(SUM(price * stock), 0) AS inventory_value
        FROM productpulse.rag.products
    """

    category_query = """
        SELECT
            category,
            COUNT(*) AS total_products,
            ROUND(AVG(price), 2) AS average_price,
            ROUND(AVG(rating), 2) AS average_rating,
            SUM(stock) AS total_stock
        FROM productpulse.rag.products
        GROUP BY category
        ORDER BY total_products DESC
    """

    review_query = """
        SELECT
            rating,
            COUNT(*) AS review_count
        FROM productpulse.rag.reviews
        GROUP BY rating
        ORDER BY rating
    """

    inventory_query = """
        SELECT
            product_id,
            product_name,
            category,
            brand,
            stock,
            price
        FROM productpulse.rag.products
        ORDER BY stock ASC
    """

    sentiment_query = """
        SELECT
            CASE
                WHEN rating >= 4 THEN 'Positive'
                WHEN rating = 3 THEN 'Neutral'
                ELSE 'Negative'
            END AS sentiment,
            COUNT(*) AS review_count
        FROM productpulse.rag.reviews
        GROUP BY
            CASE
                WHEN rating >= 4 THEN 'Positive'
                WHEN rating = 3 THEN 'Neutral'
                ELSE 'Negative'
            END
        ORDER BY sentiment
    """

    metrics = execute_query(metrics_query)
    categories = execute_query(category_query)
    reviews = execute_query(review_query)
    inventory = execute_query(inventory_query)
    sentiments = execute_query(sentiment_query)

    metrics_df = pd.DataFrame(
        metrics,
        columns=[
            "total_products",
            "total_stock",
            "average_rating",
            "inventory_value"
        ]
    )

    category_df = pd.DataFrame(
        categories,
        columns=[
            "category",
            "total_products",
            "average_price",
            "average_rating",
            "total_stock"
        ]
    )

    review_df = pd.DataFrame(
        reviews,
        columns=["rating", "review_count"]
    )

    inventory_df = pd.DataFrame(
        inventory,
        columns=[
            "product_id",
            "product_name",
            "category",
            "brand",
            "stock",
            "price"
        ]
    )

    sentiment_df = pd.DataFrame(
        sentiments,
        columns=["sentiment", "review_count"]
    )

    return (
        metrics_df,
        category_df,
        review_df,
        inventory_df,
        sentiment_df
    )


# --------------------------------------------------
# CREATE EXCEL REPORT
# --------------------------------------------------

def create_excel_report(inventory_df, low_stock_df):

    output = BytesIO()

    with pd.ExcelWriter(
        output,
        engine="openpyxl"
    ) as writer:

        inventory_df.to_excel(
            writer,
            sheet_name="Product Inventory",
            index=False
        )

        low_stock_df.to_excel(
            writer,
            sheet_name="Low Stock Products",
            index=False
        )

    output.seek(0)

    return output.getvalue()


# --------------------------------------------------
# CREATE PDF REPORT
# --------------------------------------------------

def create_pdf_report(
    inventory_df,
    low_stock_df,
    selected_category
):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=landscape(A4),
        rightMargin=25,
        leftMargin=25,
        topMargin=30,
        bottomMargin=30
    )

    styles = getSampleStyleSheet()

    elements = []

    # Report title

    elements.append(
        Paragraph(
            "ProductPulse AI - Inventory Report",
            styles["Title"]
        )
    )

    elements.append(Spacer(1, 12))

    # Report information

    generated_time = datetime.now().strftime(
        "%d-%m-%Y %H:%M:%S"
    )

    total_products = len(inventory_df)

    total_stock = (
        int(inventory_df["stock"].sum())
        if not inventory_df.empty
        else 0
    )

    low_stock_count = len(low_stock_df)

    elements.append(
        Paragraph(
            f"<b>Generated:</b> {generated_time}",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"<b>Category:</b> {selected_category}",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"<b>Total Products:</b> {total_products}",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"<b>Total Stock:</b> {total_stock}",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"<b>Low Stock Products:</b> {low_stock_count}",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 20))

    # Inventory table

    elements.append(
        Paragraph(
            "Product Inventory Details",
            styles["Heading2"]
        )
    )

    inventory_data = [
        [
            "Product ID",
            "Product Name",
            "Category",
            "Brand",
            "Stock",
            "Price (INR)"
        ]
    ]

    for _, row in inventory_df.iterrows():

        inventory_data.append([
            str(row["product_id"]),
            str(row["product_name"]),
            str(row["category"]),
            str(row["brand"]),
            str(row["stock"]),
            f"{float(row['price']):,.2f}"
        ])

    inventory_table = Table(
        inventory_data,
        repeatRows=1,
        colWidths=[
            65, 150, 85, 85, 55, 85
        ]
    )

    inventory_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1),
             [colors.white, colors.lightgrey]),
            ("ALIGN", (4, 1), (-1, -1), "RIGHT"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6)
        ])
    )

    elements.append(inventory_table)

    elements.append(Spacer(1, 25))

    # Low stock table

    elements.append(
        Paragraph(
            "Low Stock Products",
            styles["Heading2"]
        )
    )

    low_stock_data = [
        [
            "Product ID",
            "Product Name",
            "Category",
            "Brand",
            "Stock",
            "Price (INR)"
        ]
    ]

    for _, row in low_stock_df.iterrows():

        low_stock_data.append([
            str(row["product_id"]),
            str(row["product_name"]),
            str(row["category"]),
            str(row["brand"]),
            str(row["stock"]),
            f"{float(row['price']):,.2f}"
        ])

    if len(low_stock_data) == 1:

        low_stock_data.append([
            "-", "No low-stock products", "-", "-", "-", "-"
        ])

    low_stock_table = Table(
        low_stock_data,
        repeatRows=1,
        colWidths=[
            65, 150, 85, 85, 55, 85
        ]
    )

    low_stock_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.darkred),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1),
             [colors.white, colors.lightgrey]),
            ("ALIGN", (4, 1), (-1, -1), "RIGHT"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6)
        ])
    )

    elements.append(low_stock_table)

    document.build(elements)

    buffer.seek(0)

    return buffer.getvalue()


# --------------------------------------------------
# DASHBOARD DISPLAY
# --------------------------------------------------

try:

    (
        metrics_df,
        category_df,
        review_df,
        inventory_df,
        sentiment_df
    ) = load_dashboard_data()

    if metrics_df.empty:
        st.warning("No product data is available.")
        st.stop()

    metrics = metrics_df.iloc[0]

    # KEY PERFORMANCE INDICATORS

    st.subheader("Key Performance Indicators")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Products",
        f"{int(metrics['total_products']):,}"
    )

    col2.metric(
        "Total Stock",
        f"{int(metrics['total_stock']):,}"
    )

    col3.metric(
        "Average Rating",
        f"{metrics['average_rating']:.2f} / 5"
    )

    col4.metric(
        "Inventory Value",
        f"₹{metrics['inventory_value']:,.0f}"
    )

    st.divider()

    # CATEGORY FILTER

    st.subheader("Category Filter")

    categories = ["All Categories"] + sorted(
        category_df["category"].dropna().unique().tolist()
    )

    selected_category = st.selectbox(
        "Select Product Category",
        categories
    )

    if selected_category == "All Categories":

        filtered_category_df = category_df.copy()
        filtered_inventory_df = inventory_df.copy()

    else:

        filtered_category_df = category_df[
            category_df["category"] == selected_category
        ]

        filtered_inventory_df = inventory_df[
            inventory_df["category"] == selected_category
        ]

    # CATEGORY ANALYTICS

    st.subheader("Category-wise Product Analytics")

    left, right = st.columns(2)

    with left:

        st.write("Products by Category")

        st.bar_chart(
            filtered_category_df.set_index("category")[
                ["total_products"]
            ]
        )

    with right:

        st.write("Average Product Rating")

        st.bar_chart(
            filtered_category_df.set_index("category")[
                ["average_rating"]
            ]
        )

    st.write("Inventory by Category")

    st.bar_chart(
        filtered_category_df.set_index("category")[
            ["total_stock"]
        ]
    )

    st.dataframe(
        filtered_category_df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # LOW STOCK ALERTS

    st.subheader("⚠️ Low Stock Alerts")

    stock_threshold = st.slider(
        "Show products with stock at or below",
        min_value=1,
        max_value=100,
        value=20
    )

    low_stock_df = filtered_inventory_df[
        filtered_inventory_df["stock"] <= stock_threshold
    ].copy()

    if not low_stock_df.empty:

        st.warning(
            f"{len(low_stock_df)} product(s) need stock attention."
        )

        st.dataframe(
            low_stock_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.success(
            "No products are below the selected stock threshold."
        )

    st.divider()

    # PRODUCT INVENTORY DETAILS

    st.subheader("📦 Product-Level Inventory Details")

    st.write(
        "View product-level stock and pricing information. "
        "The selected category filter applies here too."
    )

    st.metric(
        "Products in Current Selection",
        len(filtered_inventory_df)
    )

    st.dataframe(
        filtered_inventory_df,
        use_container_width=True,
        hide_index=True
    )

    # CSV EXPORT

    inventory_csv = filtered_inventory_df.to_csv(
        index=False
    ).encode("utf-8")

    report_timestamp = datetime.now().strftime(
        "%Y-%m-%d_%H-%M-%S"
    )

    st.download_button(
        label="⬇️ Download Inventory CSV",
        data=inventory_csv,
        file_name=(
            f"productpulse_inventory_{report_timestamp}.csv"
        ),
        mime="text/csv"
    )

    # EXCEL EXPORT

    excel_data = create_excel_report(
        filtered_inventory_df,
        low_stock_df
    )

    st.download_button(
        label="📗 Download Inventory Excel Report",
        data=excel_data,
        file_name=(
            f"productpulse_inventory_{report_timestamp}.xlsx"
        ),
        mime=(
            "application/vnd.openxmlformats-officedocument."
            "spreadsheetml.sheet"
        )
    )

    # PDF EXPORT

    pdf_data = create_pdf_report(
        filtered_inventory_df,
        low_stock_df,
        selected_category
    )

    st.download_button(
        label="📄 Download Inventory PDF Report",
        data=pdf_data,
        file_name=(
            f"productpulse_inventory_{report_timestamp}.pdf"
        ),
        mime="application/pdf"
    )

    st.divider()

    # CUSTOMER REVIEW ANALYTICS

    st.subheader("⭐ Customer Review Analytics")

    left, right = st.columns(2)

    with left:

        st.write("Reviews by Rating")

        st.bar_chart(
            review_df.set_index("rating")[["review_count"]]
        )

    with right:

        st.write("Customer Sentiment Distribution")

        if not sentiment_df.empty:

            st.bar_chart(
                sentiment_df.set_index("sentiment")[
                    ["review_count"]
                ]
            )

            st.dataframe(
                sentiment_df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info("No sentiment data available.")

    st.caption(
        "Sentiment rule: ratings 4–5 = Positive, "
        "3 = Neutral, 1–2 = Negative."
    )

    st.divider()

    st.caption(
        "Data source: Databricks Unity Catalog | "
        "Catalog: productpulse | Schema: rag"
    )

except Exception as error:

    st.error("Unable to load dashboard data.")
    st.exception(error)
