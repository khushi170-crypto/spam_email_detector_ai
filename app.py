import streamlit as st
import pickle 
with open('vectorizer.pkl','rb') as vec_file:
  vectorizer = pickle.load(vec_file)
with open('spam_model.pkl','rb') as model_file:
  model = pickle.load(model_file)

st.set_page_config(page_title = "AI Email Guard" , page_icon = "📧") 
st.title("📧 Spam Email Detector AI")
st.write("Welcome! This AI app uses a Machine Learning Model trained with 97.03% accuracy to protect you from fradulent emails.")
user_email = st.text_area("Paste the email text below to analyze:",placeholder = "type or paste your email here...")
submit_button = st.button("Analyze Email")
if submit_button:
  if user_email.strip() != "":
    email_features = vectorizer.transform([user_email])
    prediction = model.predict(email_features)[0]
    st.subheader("Result:")
    if prediction == 1:
      st.error("This is a  SPAM email ")
    else:
      st.success("This is a HAM email")
  else:
    st.warning("Please type or paste some email text before analyzing")
    