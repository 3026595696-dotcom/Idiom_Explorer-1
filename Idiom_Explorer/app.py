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

@st.cache_data
def load_data(filename):

    path = os.path.join("data", filename)

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


idioms = load_data("idioms.json")
slang = load_data("slang.json")


# =========================
# 3. Website Header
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
# 4. Sidebar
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
# 5. Home Page
# =========================

if page == "Home":

    st.header("Welcome to Idiom Explorer!")

    st.write(
        "This platform explores interesting expressions "
        "from different languages and cultures."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Idioms & Proverbs", len(idioms))

    with col2:
        st.metric("Internet Slang", len(slang))

    with col3:
        st.metric("Languages", 3)

    st.divider()

    st.subheader("Explore Different Expressions")

    st.write("🌍 Chinese | English | Japanese")

    st.info(
        "Choose a section from the sidebar "
        "to start exploring!"
    )


# =========================
# 6. Idioms & Proverbs
# =========================

elif page == "Idioms & Proverbs":

    st.header("Idioms & Proverbs")

    language = st.selectbox(
        "Select Language",
        ["All", "English", "Chinese", "Japanese"]
    )

    keyword = st.text_input(
        "Search for an idiom or proverb",
        placeholder="Enter an expression..."
    )

    results = []

    for item in idioms:

        if language != "All" and item["language"] != language:
            continue

        if keyword:

            search_text = (
                item["expression"]
                + item["meaning"]
                + item["example"]
                + item["background"]
            ).lower()

            if keyword.lower() not in search_text:
                continue

        results.append(item)

    st.write(f"Found {len(results)} expressions.")

    for item in results:

        with st.expander(
            f"📖 {item['expression']} | {item['language']}"
        ):

            st.markdown(f"**Meaning:** {item['meaning']}")

            st.markdown(f"**Example:** {item['example']}")

            st.markdown(
                f"**Cultural Background:** {item['background']}"
            )


# =========================
# 7. Internet Slang
# =========================

elif page == "Internet Slang":

    st.header("Internet Slang")

    language = st.selectbox(
        "Select Language",
        ["All", "English", "Chinese", "Japanese"]
    )

    keyword = st.text_input(
        "Search for internet slang",
        placeholder="Enter a keyword..."
    )

    results = []

    for item in slang:

        if language != "All" and item["language"] != language:
            continue

        if keyword:

            search_text = (
                item["expression"]
                + item["meaning"]
                + item["example"]
                + item["background"]
            ).lower()

            if keyword.lower() not in search_text:
                continue

        results.append(item)

    st.write(f"Found {len(results)} expressions.")

    for item in results:

        with st.expander(
            f"💬 {item['expression']} | {item['language']}"
        ):

            st.markdown(f"**Meaning:** {item['meaning']}")

            st.markdown(f"**Example:** {item['example']}")

            st.markdown(
                f"**Cultural Background:** {item['background']}"
            )


# =========================
# 8. Daily Expression
# =========================

elif page == "Daily Expression":

    st.header("🌟 Daily Expression")

    all_expressions = idioms + slang

    if st.button("Discover an Expression"):

        item = random.choice(all_expressions)

        st.subheader(item["expression"])

        st.write(f"Language: {item['language']}")

        st.write(f"Meaning: {item['meaning']}")

        st.write(f"Example: {item['example']}")

        st.write(f"Background: {item['background']}")

    else:

        st.info(
            "Click the button to discover an interesting expression!"
        )


# =========================
# 9. Footer
# =========================

st.divider()

st.caption(
    "Idiom Explorer | A Multilingual Exploration of Language and Culture"
)