#!/usr/bin/env python
"""
Verify that all required dependencies are installed and the environment is ready
"""
import sys
import subprocess

def check_imports():
    """Check if all required modules can be imported"""
    required_modules = {
        'streamlit': 'Streamlit (Web UI)',
        'pandas': 'Pandas (Data manipulation)',
        'numpy': 'NumPy (Numerical computing)',
        'sklearn': 'Scikit-learn (Machine Learning)',
        'nltk': 'NLTK (Natural Language Processing)',
        'matplotlib': 'Matplotlib (Plotting)',
        'seaborn': 'Seaborn (Statistical visualization)',
        'joblib': 'Joblib (Model serialization)',
        'requests': 'Requests (HTTP library)',
    }
    
    print("=" * 70)
    print("DEPENDENCY CHECK")
    print("=" * 70)
    print()
    
    all_good = True
    for module_name, description in required_modules.items():
        try:
            __import__(module_name)
            print(f"✓ {description:40} {module_name}")
        except ImportError:
            print(f"✗ {description:40} {module_name} - NOT INSTALLED")
            all_good = False
    
    print()
    return all_good

def check_model():
    """Check if the trained model exists"""
    import os
    
    print("=" * 70)
    print("MODEL CHECK")
    print("=" * 70)
    print()
    
    if os.path.exists('spam_model.pkl'):
        file_size = os.path.getsize('spam_model.pkl')
        print(f"✓ Model file found: spam_model.pkl ({file_size / 1024 / 1024:.1f} MB)")
        return True
    else:
        print("✗ Model file not found: spam_model.pkl")
        print("  Run: python train_model.py")
        return False

def check_nltk_data():
    """Check if NLTK data is available"""
    import nltk
    
    print()
    print("=" * 70)
    print("NLTK DATA CHECK")
    print("=" * 70)
    print()
    
    try:
        nltk.data.find('tokenizers/punkt')
        print("✓ NLTK Punkt tokenizer found")
    except LookupError:
        print("✗ NLTK Punkt tokenizer not found")
        return False
    
    try:
        nltk.data.find('corpora/stopwords')
        print("✓ NLTK Stopwords found")
    except LookupError:
        print("✗ NLTK Stopwords not found")
        return False
    
    return True

def main():
    print()
    print("╔" + "=" * 68 + "╗")
    print("║" + " " * 68 + "║")
    print("║" + "SMS SPAM CLASSIFIER - ENVIRONMENT VERIFICATION".center(68) + "║")
    print("║" + " " * 68 + "║")
    print("╚" + "=" * 68 + "╝")
    print()
    
    # Run checks
    imports_ok = check_imports()
    print()
    model_ok = check_model()
    print()
    nltk_ok = check_nltk_data()
    
    print()
    print("=" * 70)
    print("SUMMARY")
    print("=" * 70)
    print()
    
    all_ok = imports_ok and model_ok and nltk_ok
    
    if imports_ok:
        print("✓ All required packages are installed")
    else:
        print("✗ Some packages are missing. Run:")
        print("  pip install -r requirements.txt")
    
    if model_ok:
        print("✓ Trained model is available")
    else:
        print("✗ Model needs to be trained. Run:")
        print("  python train_model.py")
    
    if nltk_ok:
        print("✓ NLTK data is available")
    else:
        print("✗ NLTK data needs to be downloaded (will happen automatically)")
    
    print()
    print("=" * 70)
    
    if all_ok and imports_ok and model_ok:
        print("✓ Environment is ready! You can run:")
        print("  streamlit run spam_classifer.py")
    else:
        print("✗ Please fix the issues above before running the application")
    
    print("=" * 70)
    print()

if __name__ == '__main__':
    main()
