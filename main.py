
import streamlit as st

st.set_page_config(
    page_title="AI Tutor",
    page_icon="🎓"
)

st.title("🎓 AI Tutor Chatbot")
st.write("Welcome! I am your study assistant.")

question = st.text_input("Ask your question:")

if st.button("Get Answer"):
    if question:
        q = question.lower()

        if "python" in q:
            st.success("Python is a popular programming language.")

        elif "array" in q:
            st.success("An array stores multiple values of the same type.")

        elif "binary search" in q:
            st.success("Binary Search finds an element in a sorted array by repeatedly dividing the search range in half.")

        elif "computer" in q:
            st.success("A computer is an electronic device that processes data.")

        elif "ai" in q or "artificial intelligence" in q:
            st.success("Artificial Intelligence enables machines to perform tasks that usually require human intelligence.")

        elif "programming" in q:
            st.success("Programming is the process of writing instructions for a computer.")

        elif "algorithm" in q:
            st.success("An algorithm is a step-by-step procedure for solving a problem.")

        elif "hello" in q or "hi" in q:
            st.success("Hello! How can I help you?")

        else:
            st.info("Sorry, I don't know this answer yet.")

    else:
        st.warning("Please enter a question.")
