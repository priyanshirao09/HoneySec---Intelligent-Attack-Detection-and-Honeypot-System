"""
SQL Injection Detection Model Training Script
This script trains a machine learning classifier to detect SQL injection attacks
"""

import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
import joblib
import re

# SQL Injection patterns dataset
def create_training_dataset():
    """Create a comprehensive training dataset with normal and malicious queries"""
    
    # Normal legitimate queries
    normal_queries = [
        "admin",
        "user123",
        "john_doe",
        "password123",
        "mypassword",
        "welcome",
        "test@example.com",
        "user@domain.com",
        "securepass",
        "demo_user",
        "alice",
        "bob",
        "charlie",
        "test_user",
        "admin@company.com",
        "password",
        "12345678",
        "qwerty",
        "letmein",
        "welcome123",
        "user",
        "guest",
        "test",
        "demo",
        "sample_user",
        "john",
        "jane",
        "smith",
        "david",
        "sarah",
        "michael",
        "jennifer",
        "robert",
        "mary",
        "william"
    ]
    
    # Malicious SQL injection queries
    malicious_queries = [
        "' OR '1'='1",
        "admin' --",
        "admin' #",
        "' OR 1=1--",
        "1' OR '1'='1",
        "admin'/*",
        "' OR 'x'='x",
        "'; DROP TABLE users--",
        "' UNION SELECT NULL--",
        "admin' OR '1'='1'--",
        "1' AND '1'='1",
        "' OR ''='",
        "'; EXEC sp_executesql--",
        "' UNION ALL SELECT NULL,NULL--",
        "admin' AND 1=1--",
        "' OR 1=1#",
        "1' OR 1=1 UNION SELECT NULL,NULL--",
        "' UNION SELECT username, password FROM users--",
        "admin'--",
        "' OR 'a'='a",
        "1' UNION SELECT NULL, table_name FROM information_schema.tables--",
        "'; UPDATE users SET password='hacked'--",
        "admin' OR 1=1#",
        "' OR EXISTS(SELECT * FROM users)--",
        "1' AND (SELECT COUNT(*) FROM users) > 0--",
        "' UNION SELECT 1,2,3,4,5--",
        "admin' OR '1'='1' /*",
        "'; INSERT INTO users VALUES('hacker','pass')--",
        "' OR SLEEP(5)--",
        "1' AND 1=2 UNION SELECT NULL, NULL--",
        "admin' UNION SELECT NULL, version()--",
        "' OR 'x'='x' AND '1'='1",
        "'; DELETE FROM users WHERE 'a'='a'--",
        "1' OR '1'='1' ORDER BY 1--",
        "admin' AND '1'='2' UNION SELECT * FROM users--",
        "' UNION SELECT NULL, CONCAT(username,':',password) FROM users--",
        "1' AND ASCII(SUBSTRING((SELECT database()),1,1))>64--",
        "admin' OR 1=1; DROP TABLE users--",
        "' UNION ALL SELECT table_schema,table_name FROM information_schema.tables--",
        "1' OR BENCHMARK(10000000,MD5('test'))--",
        "admin' AND (SELECT * FROM (SELECT(SLEEP(5)))a)--",
        "' OR '1'='1' LIMIT 1--",
        "1' UNION SELECT NULL, LOAD_FILE('/etc/passwd')--",
        "admin' AND updatexml(1,concat(0x7e,(SELECT @@version)),1)--",
        "' OR 1=1 INTO OUTFILE '/tmp/result'--"
    ]
    
    # Create dataframe
    data = []
    
    # Add normal queries (label 0)
    for query in normal_queries:
        data.append({'query': query, 'label': 0})
    
    # Add malicious queries (label 1)
    for query in malicious_queries:
        data.append({'query': query, 'label': 1})
    
    df = pd.DataFrame(data)
    return df


def extract_features(query):
    """Extract additional features from query"""
    features = []
    
    # Special SQL keywords and characters
    sql_keywords = ['SELECT', 'UNION', 'INSERT', 'UPDATE', 'DELETE', 'DROP', 
                    'CREATE', 'ALTER', 'EXEC', 'EXECUTE', 'SCRIPT', 'JAVASCRIPT',
                    'BENCHMARK', 'SLEEP', 'LOAD_FILE', 'OUTFILE']
    
    query_upper = query.upper()
    
    # Count SQL keywords
    keyword_count = sum(1 for keyword in sql_keywords if keyword in query_upper)
    features.append(keyword_count)
    
    # Count special characters
    features.append(query.count("'"))  # Single quotes
    features.append(query.count('"'))  # Double quotes
    features.append(query.count('--'))  # SQL comments
    features.append(query.count('#'))   # MySQL comments
    features.append(query.count(';'))   # Statement separator
    features.append(query.count('='))   # Equality operator
    features.append(query.count('OR'))  # OR operator
    features.append(query.count('AND')) # AND operator
    
    # Length of query
    features.append(len(query))
    
    return features


def train_model():
    """Train the SQL injection detection model"""
    
    print("Creating training dataset...")
    df = create_training_dataset()
    
    print(f"Dataset size: {len(df)} samples")
    print(f"Normal queries: {len(df[df['label']==0])}")
    print(f"Malicious queries: {len(df[df['label']==1])}")
    
    # Prepare features
    X = df['query'].values
    y = df['label'].values
    
    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Create TF-IDF vectorizer
    print("\nCreating TF-IDF features...")
    vectorizer = TfidfVectorizer(
        analyzer='char',
        ngram_range=(1, 3),
        max_features=500
    )
    
    X_train_tfidf = vectorizer.fit_transform(X_train)
    X_test_tfidf = vectorizer.transform(X_test)
    
    # Train Random Forest classifier
    print("Training Random Forest model...")
    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        random_state=42
    )
    
    model.fit(X_train_tfidf, y_train)
    
    # Evaluate model
    print("\nModel Evaluation:")
    y_pred = model.predict(X_test_tfidf)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Accuracy: {accuracy * 100:.2f}%")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, 
                                target_names=['Normal', 'SQL Injection']))
    
    # Save model and vectorizer
    print("\nSaving model and vectorizer...")
    joblib.dump(model, 'models/sql_injection_model.pkl')
    joblib.dump(vectorizer, 'models/vectorizer.pkl')
    print("Model saved successfully!")
    
    # Test some examples
    print("\n" + "="*60)
    print("Testing Model with Examples:")
    print("="*60)
    
    test_examples = [
        ("admin", "Normal"),
        ("' OR '1'='1", "SQL Injection"),
        ("user123", "Normal"),
        ("admin' --", "SQL Injection"),
        ("password", "Normal"),
        ("'; DROP TABLE users--", "SQL Injection")
    ]
    
    for query, expected in test_examples:
        query_tfidf = vectorizer.transform([query])
        prediction = model.predict(query_tfidf)[0]
        prob = model.predict_proba(query_tfidf)[0]
        
        result = "SQL Injection" if prediction == 1 else "Normal"
        confidence = prob[prediction] * 100
        
        status = "✓" if result == expected else "✗"
        print(f"{status} Query: '{query}'")
        print(f"  Prediction: {result} (Confidence: {confidence:.2f}%)")
        print(f"  Expected: {expected}\n")
    
    return model, vectorizer


if __name__ == "__main__":
    print("SQL Injection Detection Model Training")
    print("=" * 60)
    model, vectorizer = train_model()
    print("\nTraining completed successfully!")
