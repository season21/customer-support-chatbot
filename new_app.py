from flask import Flask, render_template, request
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

app = Flask(__name__)

print("⏳ Loading TinyLlama model...")

model_name = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

print("✅ Model loaded successfully!")


def generate_local_ai_response(user_input):
    user_input = (user_input or "").strip()
    if not user_input:
        return "Please enter a message so I can help."

    messages = f"User: {user_input}\nAssistant:"

    inputs = tokenizer(messages, return_tensors="pt")
    outputs = model.generate(
        **inputs,
        max_new_tokens=200,
        temperature=0.7,
        pad_token_id=tokenizer.eos_token_id
    )

    reply = tokenizer.decode(outputs[0], skip_special_tokens=True)
    
    # Clean output
    if "Assistant:" in reply:
        reply = reply.split("Assistant:")[-1].strip()

    return reply


@app.route("/", methods=["GET", "POST"])
def home():
    bot_reply = ""
    if request.method == "POST":
        bot_reply = generate_local_ai_response(request.form.get("msg", ""))
    return render_template("index.html", bot_reply=bot_reply)


if __name__ == "__main__":
    app.run(debug=False)
