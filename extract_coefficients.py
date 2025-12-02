"""
Extract Model Coefficients Script
==================================
This script trains a Logistic Regression model and extracts the coefficients.
The output can be copied directly into index.html.

How to use:
    1. Run: python extract_coefficients.py
    2. Copy the printed code into index.html
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import json
import sys

def load_data():
    """Step 1: Load the CSV file and prepare it for training"""
    # Read the CSV file
    data = pd.read_csv('Modified_DNA_Dataset_with_Integer_Gender.csv')
    print(f"✓ Loaded {data.shape[0]} rows and {data.shape[1]} columns")
    
    # Remove the target column (Class) to get features
    features = data.drop(['Class'], axis=1, errors='ignore')
    
    # Remove non-gene columns if they exist
    columns_to_remove = ['Gender', 'Blood_Group']
    for col in columns_to_remove:
        if col in features.columns:
            features = features.drop(col, axis=1)
            print(f"✓ Removed '{col}' column")
    
    # Get the target column (Class)
    target = data['Class']
    print(f"✓ Found {len(features.columns)} gene features")
    
    return features, target

def train_model(features_train, target_train):
    """Step 2: Train the machine learning model"""
    print("✓ Training model...")
    model = LogisticRegression(class_weight='balanced', random_state=42, max_iter=1000)
    model.fit(features_train, target_train)
    return model

def print_results(model, all_features, features_train, features_test, target_train, target_test):
    """Step 3: Extract coefficients and print them in JavaScript format"""
    # Get the model's coefficients (weights for each gene)
    coefficients = model.coef_[0].tolist()
    intercept = model.intercept_[0]
    gene_names = list(all_features.columns)
    
    # Find the 10 most important genes (by absolute coefficient value)
    gene_importance = []
    for i, gene_name in enumerate(gene_names):
        importance = abs(coefficients[i])
        gene_importance.append((gene_name, importance, i))
    
    # Sort by importance (highest first) and take top 10
    gene_importance.sort(key=lambda x: x[1], reverse=True)
    top_10_genes = gene_importance[:10]
    
    # Print accuracy scores
    train_accuracy = model.score(features_train, target_train)
    test_accuracy = model.score(features_test, target_test)
    print(f"\n✓ Training accuracy: {train_accuracy:.4f}")
    print(f"✓ Test accuracy: {test_accuracy:.4f}")
    
    # Print JavaScript code to copy
    print("\n" + "="*80)
    print("COPY THE FOLLOWING CODE INTO index.html")
    print("="*80 + "\n")
    print("// Replace MODEL_COEFFICIENTS in index.html with:")
    print(f"const MODEL_COEFFICIENTS = {json.dumps(coefficients, indent=2)};")
    print("\n// Replace MODEL_INTERCEPT in index.html with:")
    print(f"const MODEL_INTERCEPT = {intercept};")
    print("\n// Top 10 most important genes:")
    for i, (gene_name, importance, gene_index) in enumerate(top_10_genes, 1):
        coefficient_value = coefficients[gene_index]
        print(f"// {i}. {gene_name} (coefficient: {coefficient_value:.6f})")
    print("\n" + "="*80)

# Main program - runs all steps in order
if __name__ == "__main__":
    try:
        # Step 1: Load the data
        print("Step 1: Loading dataset...")
        features, target = load_data()
        
        # Step 2: Split data into training and testing sets
        print("\nStep 2: Splitting data...")
        features_train, features_test, target_train, target_test = train_test_split(
            features, target, test_size=0.2, random_state=42
        )
        print(f"✓ Training set: {features_train.shape[0]} samples")
        print(f"✓ Test set: {features_test.shape[0]} samples")
        
        # Step 3: Train the model
        print("\nStep 3: Training model...")
        model = train_model(features_train, target_train)
        print("✓ Model trained successfully!")
        
        # Step 4: Print results
        print("\nStep 4: Extracting coefficients...")
        print_results(model, features, features_train, features_test, target_train, target_test)
        
    except FileNotFoundError:
        print("\n✗ Error: Could not find 'Modified_DNA_Dataset_with_Integer_Gender.csv'")
        print("   Make sure the CSV file is in the same folder as this script.")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

