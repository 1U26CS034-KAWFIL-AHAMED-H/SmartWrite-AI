
import streamlit as st

st.set_page_config(page_title="SmartWrite AI", page_icon="✍️")

st.title("✍️ SMARTWRITE AI")
st.write("Welcome to SmartWrite AI!")

choice = st.selectbox(
    "Choose option:",
    ["Text Summarizer", "Grammar Checker"]
)

text = st.text_area("Enter your text:")

if st.button("Submit"):

    if text.strip() == "":
        st.warning("Please enter your text.")

    elif choice == "Text Summarizer":

        words = text.split()
        summary = " ".join(words[:10])

        st.subheader("Your Summary:")
        st.success(summary)

    elif choice == "Grammar Checker":

        corrections = {
            "i is happy": "I am happy",
            "he go to school": "He goes to school",
            "she are good": "She is good"
        }

        corrected = corrections.get(text.lower(), text)

        st.subheader("Corrected Sentence:")
        st.success(corrected)

