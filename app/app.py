
import streamlit as st

from utils.productpulse_agent import productpulse_agent


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="ProductPulse AI",
    page_icon="🛍️",
    layout="wide"
)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.title("🛍️ ProductPulse AI")

st.subheader(
    "Retail Product Intelligence & Support Copilot"
)

st.write(
    "Ask questions about products, compare products, "
    "analyze customer reviews, explore category analytics, "
    "and search product manuals using AI."
)

st.divider()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.title("🛍️ ProductPulse AI")

    st.write("AI-powered retail product assistant.")

    st.divider()

    st.subheader("Available Features")

    st.markdown("""
    1. 🔍 Product Search
    2. ⚖️ Product Comparison
    3. ⭐ Customer Review Analysis
    4. 📊 Category Analytics
    5. 📖 Product Manual Search (RAG)
    """)

    st.divider()

    st.subheader("Chat Controls")

    if st.button(
        "🗑️ Clear Chat",
        use_container_width=True
    ):

        st.session_state.messages = []

        st.rerun()

    st.divider()

    st.caption(
        "Powered by Databricks, PySpark, "
        "Qwen LLM and RAG."
    )


# --------------------------------------------------
# DISPLAY CHAT HISTORY
# --------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# --------------------------------------------------
# CHAT INPUT
# --------------------------------------------------

user_question = st.chat_input(
    "Ask anything about retail products..."
)


# --------------------------------------------------
# PROCESS CUSTOMER QUESTION
# --------------------------------------------------

if user_question is not None:

    user_question = user_question.strip()

    # EMPTY QUESTION VALIDATION

    if not user_question:

        st.warning(
            "Please enter a question before submitting."
        )

    else:

        # SAVE USER MESSAGE

        st.session_state.messages.append({
            "role": "user",
            "content": user_question
        })

        # DISPLAY USER MESSAGE

        with st.chat_message("user"):

            st.markdown(user_question)

        # GENERATE AI RESPONSE

        with st.chat_message("assistant"):

            assistant_response = ""

            try:

                with st.spinner(
                    "ProductPulse AI is analyzing your question..."
                ):

                    response = productpulse_agent(
                        user_question
                    )

                # VALIDATE AI RESPONSE

                if isinstance(response, str):

                    assistant_response = response.strip()

                else:

                    assistant_response = ""

                if not assistant_response:

                    assistant_response = (
                        "I couldn't generate a valid answer "
                        "for your question. Please try asking "
                        "in a different way."
                    )

                    st.warning(
                        "The AI agent returned an empty or "
                        "unexpected response."
                    )

                st.markdown(assistant_response)

            # HANDLE CONNECTION AND AI ERRORS

            except Exception as error:

                assistant_response = (
                    "Sorry, I couldn't process your question "
                    "because an application or AI service error "
                    "occurred. Please try again."
                )

                st.error(assistant_response)

                with st.expander(
                    "View technical error details"
                ):

                    st.code(
                        f"{type(error).__name__}: {error}"
                    )

            # SAVE ASSISTANT RESPONSE

            st.session_state.messages.append({
                "role": "assistant",
                "content": assistant_response
            })


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "ProductPulse AI | Retail Product Intelligence "
    "& Support Copilot | Built with Databricks and Streamlit"
)
