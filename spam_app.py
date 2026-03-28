import streamlit as st
import joblib
import numpy as np
import spacy

#load the trained model
model=joblib.load("spam_model.pkl")

#create main heading of the web age for the user interface
st.title("DEFAULT RISK PREDICTOR FOR BANKS")
user_input=st.text_area('Enter text to be analyzed: ')
if st.button("Analyze text"):
    if user_input:
        #text processing
        doc = nlp(user_input)

        st.subheader(":")
        for ent in doc.ents:
            st.write(f"{ent.text} ({ent.label_})")
    else:
        st.warning("Please enter some text.")