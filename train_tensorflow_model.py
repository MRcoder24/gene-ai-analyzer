"""
Train TensorFlow Neural Network Model
======================================
This script trains a neural network to predict cancer risk from gene expression data.

How to use:
    python train_tensorflow_model.py
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')
import tensorflow as tf
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score, classification_report
from tensorflow.keras.utils import to_categorical

def load_data():
    """Step 1: Load the dataset from CSV file"""
    # Try different possible filenames
    possible_files = ['DNA_Dataset_Normalized.csv', 'Modified_DNA_Dataset_with_Integer_Gender.csv']
    
    for filename in possible_files:
        try:
            data = pd.read_csv(filename)
            print(f"✓ Loaded {filename}: {data.shape[0]} rows, {data.shape[1]} columns")
            
            # Remove non-gene columns if they exist
            columns_to_remove = ['Gender', 'Blood_Group']
            for col in columns_to_remove:
                if col in data.columns:
                    data = data.drop(col, axis=1)
                    print(f"✓ Removed '{col}' column")
            
            return data
        except FileNotFoundError:
            continue
    
    # If we get here, no file was found
    raise FileNotFoundError("Could not find dataset CSV file")

def prepare_data(data):
    """Step 2: Prepare the data for training"""
    # Separate features (genes) and target (Class)
    features = data.drop('Class', axis=1)
    target = data['Class']
    
    # Split into training and testing sets (80% train, 20% test)
    features_train, features_test, target_train, target_test = train_test_split(
        features, target, test_size=0.2, random_state=42
    )
    
    # Scale the features (normalize to mean=0, std=1)
    scaler = StandardScaler()
    features_train_scaled = scaler.fit_transform(features_train)
    features_test_scaled = scaler.transform(features_test)
    
    # Encode labels to numbers (0, 1, 2, etc.)
    label_encoder = LabelEncoder()
    target_train_encoded = label_encoder.fit_transform(target_train)
    target_test_encoded = label_encoder.transform(target_test)
    num_classes = len(np.unique(target_train_encoded))
    
    # Convert labels to one-hot encoding (required for neural network)
    target_train_categorical = to_categorical(target_train_encoded, num_classes=num_classes)
    target_test_categorical = to_categorical(target_test_encoded, num_classes=num_classes)
    
    return (features_train_scaled, features_test_scaled, 
            target_train_categorical, target_test_categorical,
            target_train, target_test, label_encoder, num_classes)

def build_model(num_features, num_classes):
    """Step 3: Build the neural network model"""
    # Create a sequential model (layers stacked one after another)
    model = tf.keras.Sequential([
        # First hidden layer: 128 neurons with ReLU activation
        tf.keras.layers.Dense(128, activation='relu', input_shape=(num_features,)),
        # Dropout: randomly turn off 20% of neurons to prevent overfitting
        tf.keras.layers.Dropout(0.2),
        # Second hidden layer: 64 neurons with ReLU activation
        tf.keras.layers.Dense(64, activation='relu'),
        # Output layer: one neuron per class with softmax activation
        tf.keras.layers.Dense(num_classes, activation='softmax')
    ])
    
    # Compile the model: set optimizer, loss function, and metrics
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=0.0007),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    
    return model

def plot_training_history(history):
    """Step 4: Create plots showing training progress"""
    plt.figure(figsize=(10, 4))
    
    # Plot 1: Accuracy over time
    plt.subplot(1, 2, 1)
    plt.plot(history.history['accuracy'], label='Training Accuracy')
    plt.plot(history.history['val_accuracy'], label='Validation Accuracy')
    plt.title('Model Accuracy Over Time')
    plt.xlabel('Epoch (training iteration)')
    plt.ylabel('Accuracy')
    plt.legend()
    
    # Plot 2: Loss over time
    plt.subplot(1, 2, 2)
    plt.plot(history.history['loss'], label='Training Loss')
    plt.plot(history.history['val_loss'], label='Validation Loss')
    plt.title('Model Loss Over Time')
    plt.xlabel('Epoch (training iteration)')
    plt.ylabel('Loss')
    plt.legend()
    
    plt.tight_layout()
    plt.savefig('training_history.png', dpi=150, bbox_inches='tight')
    print("✓ Saved plot as 'training_history.png'")
    plt.show()

# Main program - runs all steps in order
if __name__ == "__main__":
    # Step 1: Load the data
    print("Step 1: Loading dataset...")
    data = load_data()
    
    # Step 2: Prepare the data
    print("\nStep 2: Preparing data...")
    (features_train_scaled, features_test_scaled,
     target_train_categorical, target_test_categorical,
     target_train, target_test, label_encoder, num_classes) = prepare_data(data)
    
    print(f"✓ Training samples: {features_train_scaled.shape[0]}")
    print(f"✓ Test samples: {features_test_scaled.shape[0]}")
    print(f"✓ Number of classes: {num_classes}")
    
    # Step 3: Build the model
    print("\nStep 3: Building neural network...")
    model = build_model(features_train_scaled.shape[1], num_classes)
    print("✓ Model built successfully!")
    
    # Step 4: Train the model
    print("\nStep 4: Training model (this may take a few minutes)...")
    callbacks = [
        # Stop early if model stops improving
        tf.keras.callbacks.EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True),
        # Reduce learning rate if model stops improving
        tf.keras.callbacks.ReduceLROnPlateau(monitor='val_loss', factor=0.5, patience=3, verbose=1)
    ]
    
    history = model.fit(
        features_train_scaled, target_train_categorical,
        validation_split=0.2,  # Use 20% of training data for validation
        epochs=80,               # Maximum number of training iterations
        batch_size=32,          # Number of samples per training step
        callbacks=callbacks,
        verbose=1
    )
    print("✓ Training completed!")
    
    # Step 5: Make predictions on test set
    print("\nStep 5: Making predictions...")
    predictions_encoded = np.argmax(model.predict(features_test_scaled), axis=1)
    predictions_original = label_encoder.inverse_transform(predictions_encoded)
    
    # Step 6: Evaluate the model
    print("\n" + "="*60)
    print("MODEL EVALUATION RESULTS")
    print("="*60)
    test_accuracy = accuracy_score(target_test, predictions_original)
    print(f"✓ Test Accuracy: {test_accuracy:.4f} ({test_accuracy*100:.2f}%)")
    print("\nDetailed Classification Report:")
    print(classification_report(target_test, predictions_original))
    
    # Step 7: Create visualization plots
    print("\nStep 6: Creating visualization plots...")
    plot_training_history(history)
    
    print("\n" + "="*60)
    print("✓ All done! Training completed successfully!")
    print("="*60)

