# Customer Support Chatbot

A small Flask project with two customer-support chatbot versions. The default version uses a lightweight intent classifier with preset replies. A second version uses the TinyLlama language model to generate replies locally.

## Features

The intent-based chatbot recognizes four support topics:

- **Order status** — asks the customer to share an order ID. It does not connect to a real order system.
- **Refunds** — gives a general refund timing message; it does not process refunds.
- **Account help** — suggests using the password reset option.
- **Contact an agent** — displays a sample connection message; it does not connect to a real agent.

Blank messages receive a prompt to enter text. Messages the classifier does not recognize receive a clarification prompt.

## Project files

| File | Purpose |
|---|---|
| `app.py` | Flask web app for the intent-based chatbot |
| `chatbot.py` | Loads the saved classifier and returns a reply |
| `training_data.py` | Example messages grouped by support topic |
| `model_train.py` | Trains the classifier and saves its model files |
| `model.pkl` | Saved logistic regression classifier |
| `vectorizer.pkl` | Saved TF-IDF text vectorizer |
| `new_app.py` | Alternate Flask app using TinyLlama |
| `templates/index.html` | Chat form shared by both versions |
| `requirements.txt` | Python dependencies |

## Setup

Use Python 3.10 or newer. From the project folder, create and activate a virtual environment, then install the dependencies:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

The project includes existing `model.pkl` and `vectorizer.pkl` files, so the intent-based chatbot can run without retraining. To rebuild them after changing the training examples, run:

```powershell
python model_train.py
```

## Run the intent-based chatbot

```powershell
python app.py
```

Open <http://127.0.0.1:5000> in a browser. If port 5000 is already in use, stop the other app or choose another port by running:

```powershell
python -c "from app import app; app.run(port=5050, debug=False)"
```

Then open <http://127.0.0.1:5050>.

## Run the TinyLlama version

```powershell
python new_app.py
```

This version downloads `TinyLlama/TinyLlama-1.1B-Chat-v1.0` the first time it starts. Model download time and memory use depend on your computer and connection.

## Example questions

- “Where is my order?”
- “How do I get a refund?”
- “I forgot my password.”
- “Can I talk to a person?”

The intent-based version is a learning demo. It only returns preset text and cannot access real customer accounts, orders, refunds, or support agents.
