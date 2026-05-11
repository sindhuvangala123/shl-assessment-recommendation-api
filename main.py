from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Dict
import json

app = FastAPI()

# --------------------------------
# LOAD CATALOG
# --------------------------------

with open("data/shl_catalog.json", "r") as f:
    catalog = json.load(f)

# --------------------------------
# MEMORY (FOR REFINEMENT)
# --------------------------------

conversation_memory = {}

# --------------------------------
# REQUEST MODELS
# --------------------------------

class Message(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    messages: List[Message]

# --------------------------------
# HEALTH CHECK
# --------------------------------

@app.get("/health")
def health():
    return {"status": "ok"}

# --------------------------------
# COMPARISON FUNCTION
# --------------------------------

def compare_assessments(a, b):
    return {
        "comparison": f"{a['name']} focuses on {a['test_type']} skills, while {b['name']} targets different competencies.",
        "recommendation": a["name"] if a.get("score", 0) > b.get("score", 0) else b["name"]
    }

# --------------------------------
# CHAT ENDPOINT
# --------------------------------

@app.post("/chat")
def chat(request: ChatRequest):

    latest_message = request.messages[-1].content.lower()

    user_id = "default_user"

    if user_id not in conversation_memory:
        conversation_memory[user_id] = []

    conversation_memory[user_id].append(latest_message)

    # --------------------------------
    # OFF TOPIC FILTER
    # --------------------------------

    off_topic_words = ["weather", "movie", "sports", "politics"]

    if any(word in latest_message for word in off_topic_words):
        return {
            "reply": "I can only help with SHL assessment recommendations.",
            "recommendations": [],
            "end_of_conversation": False
        }

    # --------------------------------
    # REFINEMENT LOGIC (IMPORTANT)
    # --------------------------------

    if "more senior" in latest_message:
        latest_message += " manager leadership senior"

    if "more technical" in latest_message:
        latest_message += " developer engineer coding"

    # --------------------------------
    # CLARIFICATION LOGIC
    # --------------------------------

    required_keywords = ["developer", "engineer", "manager", "sales", "role", "job"]

    if not any(word in latest_message for word in required_keywords):
        return {
            "reply": "Can you please specify the job role (e.g., Developer, Manager, Sales)?",
            "recommendations": [],
            "end_of_conversation": False
        }

    # --------------------------------
    # RECOMMENDATION LOGIC (RANKED)
    # --------------------------------

    recommendations = []

    for item in catalog:

        text = (item["name"] + " " + item["description"]).lower()

        score = 0
        for word in latest_message.split():
            if word in text:
                score += 1

        if score > 0:
            item["score"] = score
            recommendations.append(item)

    recommendations = sorted(recommendations, key=lambda x: x["score"], reverse=True)

    if len(recommendations) == 0:
        recommendations = catalog[:2]

    # --------------------------------
    # COMPARISON (OPTIONAL OUTPUT)
    # --------------------------------

    comparison = None
    if len(recommendations) >= 2:
        comparison = compare_assessments(recommendations[0], recommendations[1])

    # --------------------------------
    # FINAL RESPONSE
    # --------------------------------

    return {
        "reply": "Here are recommended SHL assessments.",
        "recommendations": recommendations,
        "comparison": comparison,
        "conversation_history": conversation_memory[user_id],
        "end_of_conversation": True
    }