import streamlit as st
import json
import os
import random


# =========================
# 1. Page Configuration
# =========================

st.set_page_config(
    page_title="Idiom Explorer",
    page_icon="📚",
    layout="wide"
)


# =========================
# 2. Load Data
# =========================

# Get the directory where app.py is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Data folder path
DATA_DIR = os.path.join(BASE_DIR, "data")


@st.cache_data
def load_data(filename):

    path = os.path.join(DATA_DIR, filename)

    # Check whether the file exists
    if not os.path.isfile(path):
        st.error(
            f"Data file not found: {filename}. "
            "Please check your data folder."
        )
        st.stop()

    # Load JSON data
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

    except json.JSONDecodeError:
        st.error(
            f"Invalid JSON format in {filename}. "
            "Please check the file content."
        )
        st.stop()

    except Exception as e:
        st.error(f"Error loading {filename}: {e}")
        st.stop()

    # Check data format
    if not isinstance(data, list):
        st.error(
            f"{filename} must contain a JSON list."
        )
        st.stop()

    return data


# Load expression datasets
idioms = load_data("idioms.json")
slang = load_data("slang.json")


# =========================
# 3. Helper Functions
# =========================

def get_text(item, key):
    """
    Safely get text from a dictionary.
    """

    return str(item.get(key, ""))


def search_expression(item, keyword):
    """
    Search expressions by keyword.
    """

    search_text = " ".join([
        get_text(item, "expression"),
        get_text(item, "meaning"),
        get_text(item, "example"),
        get_text(item, "background")
    ])

    return keyword.lower() in search_text.lower()


def display_expression(item):
    """
    Display expression information.
    """

    st.markdown(
        f"**Meaning:** {get_text(item, 'meaning')}"
    )

    st.markdown(
        f"**Example:** {get_text(item, 'example')}"
    )

    st.markdown(
        f"**Cultural Background:** "
        f"{get_text(item, 'background')}"
    )


# =========================
# 4. Website Header
# =========================

st.title("📚 Idiom Explorer")

st.markdown(
    """
    ### Explore Language and Culture Through Expressions

    Discover idioms, proverbs and internet slang
    in Chinese, English and Japanese.
    """
)

st.divider()


# =========================
# 5. Sidebar Navigation
# =========================

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choose a section",
    [
        "Home",
        "Idioms & Proverbs",
        "Internet Slang",
        "Daily Expression"
    ]
)


# =========================
# 6. Home Page
# =========================

if page == "Home":

    st.header("Welcome to Idiom Explorer!")

    st.write(
        "This platform explores interesting expressions "
        "from different languages and cultures."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Idioms & Proverbs",
            len(idioms)
        )

    with col2:
        st.metric(
            "Internet Slang",
            len(slang)
        )

    with col3:
        st.metric(
            "Languages",
            3
        )

    st.divider()

    st.subheader("Explore Different Expressions")

    st.write(
        "🌍 Chinese | English | Japanese"
    )

    st.info(
        "Choose a section from the sidebar "
        "to start exploring!"
    )


# =========================
# 7. Idioms & Proverbs
# =========================

elif page == "Idioms & Proverbs":

    st.header("Idioms & Proverbs")

    language = st.selectbox(
        "Select Language",
        [
            "All",
            "English",
            "Chinese",
            "Japanese"
        ]
    )

    keyword = st.text_input(
        "Search for an idiom or proverb",
        placeholder="Enter an expression..."
    )

    results = []

    for item in idioms:

        if not isinstance(item, dict):
            continue

        # Language filter
        if (
            language != "All"
            and get_text(item, "language") != language
        ):
            continue

        # Keyword search
        if keyword and not search_expression(item, keyword):
            continue

        results.append(item)

    st.write(
        f"Found {len(results)} expressions."
    )

    if results:

        for item in results:

            expression = get_text(item, "expression")
            lang = get_text(item, "language")

            with st.expander(
                f"📖 {expression} | {lang}"
            ):

                display_expression(item)

    else:

        st.info(
            "No matching expressions found. "
            "Try another keyword or language."
        )


# =========================
# 8. Internet Slang
# =========================

elif page == "Internet Slang":

    st.header("Internet Slang")

    language = st.selectbox(
        "Select Language",
        [
            "All",
            "English",
            "Chinese",
            "Japanese"
        ]
    )

    keyword = st.text_input(
        "Search for internet slang",
        placeholder="Enter a keyword..."
    )

    results = []

    for item in slang:

        if not isinstance(item, dict):
            continue

        # Language filter
        if (
            language != "All"
            and get_text(item, "language") != language
        ):
            continue

        # Keyword search
        if keyword and not search_expression(item, keyword):
            continue

        results.append(item)

    st.write(
        f"Found {len(results)} expressions."
    )

    if results:

        for item in results:

            expression = get_text(item, "expression")
            lang = get_text(item, "language")

            with st.expander(
                f"💬 {expression} | {lang}"
            ):

                display_expression(item)

    else:

        st.info(
            "No matching expressions found. "
            "Try another keyword or language."
        )


# =========================
# 9. Daily Expression
# =========================

elif page == "Daily Expression":

    st.header("🌟 Daily Expression")

    all_expressions = idioms + slang

    # Remove invalid data entries
    all_expressions = [
        item for item in all_expressions
        if isinstance(item, dict)
        and item.get("expression")
    ]

    if all_expressions:

        if st.button("Discover an Expression"):

            item = random.choice(all_expressions)

            st.subheader(
                get_text(item, "expression")
            )

            st.write(
                f"**Language:** "
                f"{get_text(item, 'language')}"
            )

            display_expression(item)

        else:

            st.info(
                "Click the button to discover "
                "an interesting expression!"
            )

    else:

        st.warning(
            "No expressions available at the moment."
        )


# =========================
# 10. Footer
# =========================

st.divider()

st.caption(
    "Idiom Explorer | "
    "A Multilingual Exploration of Language and Culture"
)
