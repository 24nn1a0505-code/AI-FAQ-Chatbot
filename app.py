import streamlit as st

st.set_page_config(page_title="AI FAQ Chatbot")

st.title("AI-Powered FAQ Chatbot")
st.write("Ask  questions about AI, Machine Learning, Python, and Generative AI.")

question = st.text_input("Enter the question:")

if question:
    question = question.lower()

    if "what is ai" in question:
        answer = "Artificial Intelligence (AI) is the simulation of human intelligence by machines."

    elif "what is machine learning" in question:
        answer = "Machine Learning is a branch of AI that enables computers to learn from data."

    elif "what is python" in question:
        answer = "Python is a popular programming language used in web development, AI, and data science."

    elif "what is generative ai" in question:
        answer = "Generative AI creates new content such as text, images, and code."

    elif "what is deep learning" in question:
        answer = "Deep Learning is a subset of machine learning that uses neural networks."

    else:
        answer = "Sorry, I can only answer AI-related questions."

    st.success(answer)