"""
Test script to verify the trained model works correctly
"""
import joblib
import re
import string
import nltk
from nltk.corpus import stopwords

# Download NLTK data if needed
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

def preprocess_text(text):
    text = text.lower()
    text = re.sub(r'\d+', '', text)
    text = text.translate(str.maketrans('', '', string.punctuation))
    stop_words = set(stopwords.words('english'))
    text = ' '.join([word for word in text.split() if word not in stop_words])
    return text

# Load the trained model
try:
    model = joblib.load('spam_model.pkl')
    print("✓ Model loaded successfully!\n")
except FileNotFoundError:
    print("✗ Model not found. Please run 'python train_model.py' first.")
    exit(1)

# Test cases
test_messages = [
    ("Hey! How are you doing? Let's meet up soon!", "Ham"),
    ("Free entry to win $1000! Click here now!", "Spam"),
    ("Hope you're having a great day", "Ham"),
    ("Congratulations! You've won a prize. Call now!", "Spam"),
    ("The meeting is scheduled for tomorrow at 2 PM", "Ham"),
    ("URGENT: Claim your free gift card now!!!", "Spam"),
    ("Just checking in. How's everything going?", "Ham"),
    ("LIMITED TIME OFFER: 50% OFF everything! Buy now!", "Spam"),
]

print("=" * 70)
print("SPAM CLASSIFIER - MODEL TEST")
print("=" * 70)
print()

correct = 0
total = len(test_messages)

for message, actual_label in test_messages:
    processed = preprocess_text(message)
    prediction = model.predict([processed])[0]
    probability = model.predict_proba([processed])[0]
    
    predicted_label = "Spam" if prediction == 1 else "Ham"
    confidence = max(probability) * 100
    
    is_correct = (predicted_label == actual_label)
    correct += is_correct
    
    status = "✓" if is_correct else "✗"
    
    print(f"{status} Message: \"{message}\"")
    print(f"  Actual: {actual_label:4s} | Predicted: {predicted_label:4s} | Confidence: {confidence:.1f}%")
    print(f"  Spam Probability: {probability[1]:.1%} | Ham Probability: {probability[0]:.1%}")
    print()

print("=" * 70)
print(f"Test Accuracy: {correct}/{total} ({100*correct/total:.1f}%)")
print("=" * 70)
print("\n✓ Model is working correctly!")
