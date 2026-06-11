import traceback
import re

import streamlit as st


st.set_page_config(
    page_title="Mini Database Assistant",
    layout="wide"
)

st.markdown(
    """
    <style>
        .block-container {
            max-width: 1180px;
            padding-top: 2rem;
        }

        html, body, [class*="css"], .stApp {
            font-family: Verdana, Geneva, sans-serif !important;
        }

        h1 {
            font-family: Verdana, Geneva, sans-serif !important;
            font-size: 3rem !important;
            font-weight: 700 !important;
            letter-spacing: 0 !important;
        }

        p, li {
            font-family: Verdana, Geneva, sans-serif !important;
            font-size: 1.22rem !important;
            line-height: 1.6;
        }

        div[data-testid="stMarkdownContainer"] {
            font-family: Verdana, Geneva, sans-serif !important;
            font-size: 1.22rem;
        }

        div[data-testid="stChatMessage"] p {
            font-family: Verdana, Geneva, sans-serif !important;
            font-size: 1.2rem !important;
            line-height: 1.6;
        }

        .stChatInput textarea {
            font-family: Verdana, Geneva, sans-serif !important;
            font-size: 1.18rem !important;
        }

        .stCodeBlock pre {
            font-size: 1.05rem !important;
        }
    </style>
    """,
    unsafe_allow_html=True
)


@st.cache_resource(show_spinner="Loading models and connecting to MySQL...")
def get_vanna_instance():
    from model_loader import NativeQuantizedVanna

    class MySQLSQLBot(NativeQuantizedVanna):
        def __init__(self, config=None):
            super().__init__(config=config)

    vn = MySQLSQLBot()

    vn.connect_to_mysql(
        host="localhost",
        dbname="Company",
        user="root",
        password="user123",
        port=3306
    )

    return vn


GREETING_WORDS = {
    "hi",
    "hello",
    "hey",
    "good morning",
    "good afternoon",
    "good evening"
}

DATABASE_KEYWORDS = {
    "employee",
    "employees",
    "department",
    "departments",
    "audit",
    "audits",
    "report",
    "reports",
    "reporting",
    "reportee",
    "reportees",
    "hierarchy",
    "manager",
    "managers",
    "company",
    "database",
    "table",
    "tables",
    "record",
    "records",
    "count",
    "counts",
    "list",
    "show",
    "display",
    "details"
}


def normalize_prompt(prompt):
    return re.sub(r"\s+", " ", prompt.strip().lower())


def is_greeting(prompt):
    normalized_prompt = normalize_prompt(prompt)
    normalized_prompt = re.sub(r"[^\w\s]", "", normalized_prompt)
    return normalized_prompt in GREETING_WORDS


def is_database_question(prompt):
    words = set(re.findall(r"[a-zA-Z_]+", prompt.lower()))
    return bool(words.intersection(DATABASE_KEYWORDS))


vn = get_vanna_instance()

st.title("Mini Database Assistant")
st.markdown("Ask questions about your MySQL database and view the generated SQL with results.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if "sql" in message:
            st.code(message["sql"], language="sql")

        if "df" in message:
            st.dataframe(
                message["df"],
                use_container_width=True
            )


if prompt := st.chat_input("Ask a question about your database..."):
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            if is_greeting(prompt):
                response = "Hello! Please ask a question related to the Company database."
                st.markdown(response)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": response
                    }
                )

            elif not is_database_question(prompt):
                response = (
                    "Sorry, the question asked is not related to the database. "
                    "Please ask a question about the available database details."
                )
                st.markdown(response)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": response
                    }
                )

            else:
                with st.spinner("Generating SQL..."):
                    sql = vn.generate_sql(prompt)

                st.code(sql, language="sql")

                with st.spinner("Running query..."):
                    df = vn.run_sql(sql)

                st.dataframe(
                    df,
                    use_container_width=True
                )

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": "Query results",
                        "sql": sql,
                        "df": df
                    }
                )

        except Exception as e:
            print(traceback.format_exc())

            response = (
                "Sorry, something went wrong while processing your database "
                "question. Please check the backend terminal for details."
            )
            st.error(response)

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": response
                }
            )
