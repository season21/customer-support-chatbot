import pickle
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

with (BASE_DIR / "model.pkl").open("rb") as model_file:
    model = pickle.load(model_file)
with (BASE_DIR / "vectorizer.pkl").open("rb") as vectorizer_file:
    vectorizer = pickle.load(vectorizer_file)

# Predefined responses for each intent
responses = {
    "order_status": "Sure! Please share your order ID. I will check the status.",
    "refund": "Refunds generally take 5–7 business days. Let me help you with the steps.",
    "account_help": "No worries! You can reset your password using 'Forgot Password' option.",
    "contact_agent": "Connecting you to a support agent. Please wait...",
}

def get_response(text):
    text = (text or "").strip()
    if not text:
        return "Please enter a message so I can help."

    features = vectorizer.transform([text])
    scores = model.predict_proba(features)[0]
    best_index = scores.argmax()
    if scores[best_index] < 0.30:
        return "I’m not sure I understood. You can ask about an order, a refund, account help, or contacting an agent."

    intent = model.classes_[best_index]
    return responses.get(intent, "I’m not sure I understood. Please try asking in another way.")
