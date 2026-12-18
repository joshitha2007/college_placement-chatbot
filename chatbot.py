import pandas as pd
import os
import google.generativeai as genai
from dotenv import load_dotenv
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    try:
        import streamlit as st
        api_key = st.secrets["GEMINI_API_KEY"]
    except Exception:
        pass

genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-flash-lite-latest')

df = pd.read_csv('intents.csv')
vectorizer = TfidfVectorizer(stop_words='english')
tfidf_matrix = vectorizer.fit_transform(df['question'])

def get_answer(user_input):
    user_vec = vectorizer.transform([user_input])
    similarity = cosine_similarity(user_vec, tfidf_matrix)
    best_match_index = similarity.argmax()
    best_score = similarity[0][best_match_index]

    if best_score > 0.5:
        return df.iloc[best_match_index]['answer']
    
    try:
        prompt = f"You are a helpful college placement assistant. Answer this student question in 2-3 simple lines: {user_input}"
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return "Sorry, I couldn't connect to AI right now. Please contact Placement Cell."