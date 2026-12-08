from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from state import SentimentSchema, DiagnosisSchema
from dotenv import load_dotenv
load_dotenv()


google_model = ChatGoogleGenerativeAI(model = 'gemini-3.6-flash', temperature=0)
groq_model = ChatGroq(model = 'openai/gpt-oss-20b', temperature=0)

sentiment_model = google_model.with_structured_output(SentimentSchema)
diagonisis_model = google_model.with_structured_output(DiagnosisSchema)