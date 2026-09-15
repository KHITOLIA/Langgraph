from state import EvaluationSchema
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()

model = ChatGroq(model = "openai/gpt-oss-20b", temperature=0) # LLM
structure_model = model.with_structured_output(EvaluationSchema)
