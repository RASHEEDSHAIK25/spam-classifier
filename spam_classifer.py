"""
SMS Spam Classifier - Streamlit Web Application
A real-time machine learning application for detecting spam messages
"""

import streamlit as st

# ⚠️ CRITICAL: set_page_config MUST be the first Streamlit command
st.set_page_config(
    page_title="SMS Spam Classifier",
    page_icon="📧",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "About": "SMS Spam Classifier v1.0 - Machine Learning Spam Detection"
    }
)

# Standard imports
import pandas as pd
import numpy as np
import re
import string
import joblib
import warnings

warnings.filterwarnings('ignore')

# NLP imports
import nltk
from nltk.corpus import stopwords

# Download NLTK data if needed
@st.cache_resource
def download_nltk_data():
    try:
        nltk.data.find('tokenizers/punkt')
        nltk.data.find('corpora/stopwords')
    except LookupError:
        nltk.download('punkt', quiet=True)
        nltk.download('stopwords', quiet=True)

download_nltk_data()


# Text preprocessing function
def preprocess_text(text):
    """Preprocess text: lowercase, remove numbers, remove punctuation, remove stopwords"""
    text = text.lower()
    text = re.sub(r'\d+', '', text)  # Remove numbers
    text = text.translate(str.maketrans('', '', string.punctuation))  # Remove punctuation
    stop_words = set(stopwords.words('english'))
    text = ' '.join([word for word in text.split() if word not in stop_words])  # Remove stopwords
    return text


# Load the pre-trained model
@st.cache_resource
def load_model():
    """Load the pre-trained spam classification model"""
    try:
        model = joblib.load('spam_model.pkl')
        return model, True, None
    except FileNotFoundError:
        return None, False, "Model file 'spam_model.pkl' not found. Please run: python train_model.py"
    except Exception as e:
        return None, False, f"Error loading model: {str(e)}"


# ============================================================================
# MAIN APPLICATION INTERFACE
# ============================================================================

# Load model
model, model_loaded, error_msg = load_model()

if not model_loaded:
    st.error(f"❌ {error_msg}")
    st.info("To train the model, run: `python train_model.py`")
    st.stop()

# Header
st.title("📧 SMS Spam Classifier")
st.markdown("""
### Real-time Spam Detection using Machine Learning
*Powered by Logistic Regression + TF-IDF*
""")

# ============================================================================
# SIDEBAR - Information & About
# ============================================================================

with st.sidebar:
    st.header("ℹ️ About This App")
    
    st.markdown("""
    **SMS Spam Classifier** is an AI-powered application that detects 
    whether an SMS message is spam or legitimate.
    """)
    
    st.divider()
    
    st.subheader("📊 Model Performance")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Accuracy", "96.59%", "✓")
        st.metric("Precision", "100%", "✓")
    with col2:
        st.metric("Recall", "74.50%", "")
        st.metric("F1-Score", "85.38%", "")
    
    st.divider()
    
    st.subheader("🧠 Technical Details")
    st.markdown("""
    - **Algorithm**: Logistic Regression
    - **Feature**: TF-IDF Vectorization
    - **Max Features**: 5,000
    - **Dataset**: UCI SMS Spam Collection
    - **Messages**: 5,572 (87% Ham, 13% Spam)
    - **Model Size**: 198 KB
    """)
    
    st.divider()
    
    st.subheader("🔧 How It Works")
    st.markdown("""
    1. **Preprocessing**: Converts text to lowercase, removes numbers, 
       punctuation, and stopwords
    2. **Vectorization**: Uses TF-IDF to convert text to numerical features
    3. **Classification**: Logistic Regression predicts spam/ham
    4. **Output**: Returns prediction with confidence score
    """)


# ============================================================================
# MAIN CONTENT AREA
# ============================================================================

# Display model metrics
st.subheader("📈 Model Performance Metrics")

metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)

with metric_col1:
    st.metric(
        label="📊 Accuracy",
        value="96.59%",
        delta="Excellent",
        delta_color="off"
    )

with metric_col2:
    st.metric(
        label="🎯 Precision",
        value="100%",
        delta="Perfect",
        delta_color="off"
    )

with metric_col3:
    st.metric(
        label="🔍 Recall",
        value="74.50%",
        delta="Good",
        delta_color="off"
    )

with metric_col4:
    st.metric(
        label="⚡ F1-Score",
        value="85.38%",
        delta="Strong",
        delta_color="off"
    )

st.divider()

# ============================================================================
# PREDICTION SECTION
# ============================================================================

st.subheader("🔮 Classify Your Message")
st.markdown("Enter an SMS message below and let the AI determine if it's spam or legitimate:")

# Input area
user_input = st.text_area(
    label="Enter SMS message:",
    height=120,
    placeholder="E.g., 'Free entry to win $1000!' or 'Hey, how are you?'",
    label_visibility="collapsed"
)

# Prediction button
predict_button = st.button(
    "🔍 Classify Message",
    type="primary",
    use_container_width=True,
    key="predict_btn"
)

# Process prediction
if predict_button:
    if not user_input.strip():
        st.warning("⚠️ Please enter a message to classify!")
    else:
        # Preprocess input
        processed_text = preprocess_text(user_input)
        
        # Make prediction
        prediction = model.predict([processed_text])[0]
        probabilities = model.predict_proba([processed_text])[0]
        
        spam_probability = probabilities[1] * 100
        ham_probability = probabilities[0] * 100
        
        # Display result
        st.divider()
        st.subheader("📋 Prediction Result")
        
        if prediction == 1:  # SPAM
            st.error("### 🔴 SPAM DETECTED")
            result_type = "SPAM"
            confidence = spam_probability
            result_color = "red"
        else:  # HAM
            st.success("### 🟢 LEGITIMATE MESSAGE (HAM)")
            result_type = "LEGITIMATE"
            confidence = ham_probability
            result_color = "green"
        
        # Display metrics
        st.write("")
        
        result_col1, result_col2, result_col3 = st.columns(3)
        
        with result_col1:
            st.metric(
                label="🎯 Prediction",
                value=result_type,
                delta=f"{confidence:.1f}% Confidence"
            )
        
        with result_col2:
            st.metric(
                label="📧 Ham Probability",
                value=f"{ham_probability:.2f}%"
            )
        
        with result_col3:
            st.metric(
                label="⚠️ Spam Probability",
                value=f"{spam_probability:.2f}%"
            )
        
        # Visualization
        st.write("")
        st.write("**Probability Distribution:**")
        
        prob_data = {
            'Classification': ['Ham (Legitimate)', 'Spam'],
            'Probability (%)': [ham_probability, spam_probability]
        }
        prob_df = pd.DataFrame(prob_data)
        
        st.bar_chart(prob_df.set_index('Classification'), use_container_width=True)
        
        # Original message display
        st.write("")
        with st.expander("📝 View Original Message"):
            st.write(f"**Original**: {user_input}")
            st.write(f"**Processed**: {processed_text}")

st.divider()

# ============================================================================
# EXAMPLES & HELP SECTION
# ============================================================================

st.subheader("📚 Example Messages to Try")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### ✅ Legitimate (Ham)")
    examples_ham = [
        "Hey, how are you?",
        "Call me when you're free",
        "Meeting scheduled for 2 PM",
        "Thanks for your help!",
        "See you tomorrow"
    ]
    for example in examples_ham:
        st.write(f"• {example}")

with col2:
    st.markdown("### ⚠️ Spam")
    examples_spam = [
        "Free money! Click here now!",
        "You've won a prize!",
        "Limited time offer - 50% off!",
        "Claim your free gift card",
        "Congratulations! You're a winner!"
    ]
    for example in examples_spam:
        st.write(f"• {example}")

st.divider()

# ============================================================================
# FOOTER
# ============================================================================

st.markdown("""
---
### 📞 Support & Information

**Model Status**: ✅ Ready and Running

**Dataset**: UCI SMS Spam Collection (5,572 messages)

**Training Data**: 4,457 messages | **Test Data**: 1,115 messages

**Classes**: Legitimate Messages (87%) | Spam Messages (13%)

---

*SMS Spam Classifier v1.0* | Built with Streamlit | Powered by Scikit-learn
""")
