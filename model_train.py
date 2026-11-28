from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pickle
from training_data import training_data

# Prepare data
sentences = []
labels = []

for intent, texts in training_data.items():
    for t in texts:
        sentences.append(t)
        labels.append(intent)

# Vectorize
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(sentences)

# Train model
model = LogisticRegression()
model.fit(X, labels)

# Save files
pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))

print("Model trained successfully! Saved as model.pkl and vectorizer.pkl")
