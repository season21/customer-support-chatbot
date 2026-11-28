from flask import Flask, render_template, request
from chatbot import get_response

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    bot_reply = ""
    if request.method == "POST":
        user_msg = request.form.get("msg", "").strip()
        if user_msg:
            bot_reply = get_response(user_msg)
        else:
            bot_reply = "Please enter a message so I can help."

    return render_template("index.html", bot_reply=bot_reply)

if __name__ == "__main__":
    app.run(debug=False)
