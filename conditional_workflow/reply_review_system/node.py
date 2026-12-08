from state import ReviewState
from typing import Literal
from model import sentiment_model, diagonisis_model, groq_model


def find_sentiment(state : ReviewState):
    prompt = f'For the following review find out the sentiment \n {state['review']}'
    sentiment = sentiment_model.invoke(prompt).sentiment
    return {"sentiment" : sentiment}

def check_sentiment(state: ReviewState) -> Literal['positive_response', 'run_diagnosis']:
    if state['sentiment'] == 'positive':
        return "positive_response"
    else:
        return "run_diagnosis"

def positive_response(state : ReviewState):
    prompt = f"""Write a warm thank your message in response to this review\n\ng
    {state['review']}\n
    also , kindly ask the user to leave feedback on our website."""
    response = groq_model.invoke(prompt).content
    return {"response" : response}

def run_diagnosis(state : ReviewState):
    prompt = f"""Diagnose this negative review \n\ng{state['review']}
    Return issue_type, tone, and urgency"""
    response = diagonisis_model.invoke(prompt)
    return {"diagnosis" : response.model_dump()}

def negative_response(state : ReviewState):
    diagnosis = state['diagnosis']

    prompt = f"""You are a support assistant.
    The user had a '{diagnosis['issue_type']}' issue, sounding '{diagnosis['tone']}', and marked urgency as '{diagnosis['urgency']}'.
    Write an empathetic, helpful resolution message."""
    response = groq_model.invoke(prompt).content
    return {"response" : response}