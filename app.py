
import streamlit as st
import joblib

data = joblib.load("spam_detector.pkl")
model = data["model"]
tfidf = data["vectorizer"]

st.title("AI Message Detector")
st.write("Detect Spam and Suspicious Messages")

message = st.text_area("Enter your message")

if st.button("Detect Message"):

    if message.strip() == "":
        st.warning("Please enter a message")

    else:
        msg_tfidf = tfidf.transform([message])
        prediction = model.predict(msg_tfidf)[0]

        if prediction == 1:
            st.error("SPAM - Suspicious Message")
        else:
            st.success("HAM - Likely Legitimate")

st.caption("AI prediction is not a guarantee of message safety.")
