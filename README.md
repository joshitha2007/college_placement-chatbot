# College Placement Chatbot

A hybrid chatbot that answers college placement queries instantly from a local dataset, and uses Gemini AI for general questions.

## Features
- Instant answers for eligibility, companies, packages, and placement process using TF-IDF matching
- Gemini Flash Lite API fallback for general career and interview questions
- Simple and fast Streamlit chat interface

## Tech Stack
- Python
- Streamlit
- Pandas
- Scikit-learn (TF-IDF + Cosine Similarity)
- Google Gemini API

## How to Run
1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Create a `.env` file and add your key: `GEMINI_API_KEY=your_key_here`
4. Run: `streamlit run app.py`



**Live Demo:** https://college-placement-chatbot.streamlit.app/   
