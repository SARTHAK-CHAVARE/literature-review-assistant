from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):          # the shape of the shared notebook
    question: str
    keywords: list
    answer: str

def make_keywords(state):
    words = state["question"].lower().split()
    return {"keywords": [w for w in words if len(w) > 4]}     # only the field this node fills

def make_answer(state):
    return {"answer": "Searching for: " + ", ".join(state["keywords"])}

graph = StateGraph(State)
graph.add_node("keywords", make_keywords)
graph.add_node("answer", make_answer)
graph.add_edge(START, "keywords")
graph.add_edge("keywords", "answer")   # arrow 1
graph.add_edge("answer", END)
workflow = graph.compile()

if __name__ == "__main__":
    result = workflow.invoke({"question": "How much speedup does speculative decoding achieve?"})
    print(result)