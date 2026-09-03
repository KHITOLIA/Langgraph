from state import UPSCState
from model import structure_model


def evaluate_language(state : UPSCState):
    prompt = f"Evaluate the language quality of the following essay and provide a feedback and assign a score out of 10 \n {state['essay']}"
    output = structure_model.invoke(prompt)

    return {"language_feedback" : output.feedback, "individual_scores" : [output.score]}

def evaluate_analysis(state : UPSCState):
    prompt = f'Evaluate the depth of analysis of the following essay and provide a feedback and assign a score out of 10 \n {state["essay"]}'
    output = structure_model.invoke(prompt)

    return {"analysis_feedback" : output.feedback, "individual_scores" : [output.score]}

def evaluate_thoughts(state:UPSCState):
    prompt = f"Evaluate the clarity of thoughts of the following essay and provide a feedback and assign a score out of 10 \n {state["essay"]}"
    output = structure_model.invoke(prompt)

    return {"clarity_feedback" : output.feedback, "individual_scores" : [output.score]}


def final_evaluation(state: UPSCState):

    # summary feedback
    prompt = f'Based on the following feedbacks create a summarized feedback \n language feedback - {state["language_feedback"]} \n depth of analysis feedback - {state["analysis_feedback"]} \n clarity of thought feedback - {state["clarity_feedback"]}'
    overall_feedback = structure_model.invoke(prompt)

    # avg calculate
    avg_score = sum(state['individual_scores'])/len(state['individual_scores'])

    return {'overall_feedback': overall_feedback, 'avg_score': avg_score}