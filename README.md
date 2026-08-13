# Project 2: Data Classification Using AI 🤖

## Description
A supervised learning project that builds a classification model using Python and scikit-learn. This project demonstrates the complete machine learning pipeline: data loading, splitting, training, evaluation, and prediction using the Iris dataset.

## Project Overview
**Goal:** Build a basic classification model using a small dataset.

This project transitions from rule-based logic (Project 1) to supervised learning, teaching you how machines can learn patterns from data and make intelligent classifications.

## Requirements ✅
- ✅ Load and understand a dataset (Iris Dataset)
- ✅ Split data into training and testing sets (80/20 split)
- ✅ Apply a simple classification algorithm (Random Forest)
- ✅ Evaluate model performance with multiple metrics
- ✅ Make predictions on new data

## Key Skills Learned 🎓
- **Data Handling:** Loading and exploring datasets with pandas/numpy
- **Supervised Learning Basics:** Understanding training and testing paradigms
- **Model Training:** Using scikit-learn to train classifiers
- **Model Evaluation:** Measuring accuracy, precision, recall, and F1-score
- **Pipeline Understanding:** Complete ML workflow from raw data to predictions

## Features
- **Dataset Loading:** Automatically loads the Iris dataset
- **Data Splitting:** Splits data into 80% training, 20% testing sets
- **Model Training:** Trains a Random Forest Classifier with 100 decision trees
- **Comprehensive Evaluation:**
  - Accuracy Score
  - Precision Score
  - Recall Score
  - F1-Score
  - Confusion Matrix
  - Classification Report
- **Predictions:** Make predictions on new samples with confidence scores
- **Detailed Output:** Step-by-step progress and results visualization

## Project Structure

### Necessary Files
- **chatbot.py** - Main Python script containing the DataClassifier and execution logic
- **requirements.txt** - Project dependencies (numpy, scikit-learn, pandas)
- **README.md** - Project documentation

## Installation Requirements

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Install Dependencies
```bash
pip install -r requirements.txt
```

## How to Run

```bash
python chatbot.py
```

## Expected Output Example

```
🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀
DECODELABS - PROJECT 2: DATA CLASSIFICATION USING AI
                 Supervised Learning Pipeline
🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀🚀

======================================================================
📊 LOADING DATASET
======================================================================

✅ Dataset loaded successfully!
📈 Number of samples: 150
📊 Number of features: 4
🎯 Number of classes: 3

🏷️  Features: sepal length, sepal width, petal length, petal width
🎯 Classes: setosa, versicolor, virginica

======================================================================
✂️  SPLITTING DATA
======================================================================

✅ Data split completed!
🏋️  Training set size: 120 samples (80%)
🧪 Testing set size: 30 samples (20%)

======================================================================
🤖 TRAINING MODEL
======================================================================

✅ Model training completed!
📚 Algorithm: Random Forest Classifier
🌲 Number of trees: 100

======================================================================
📈 MODEL EVALUATION
======================================================================

📊 Performance Metrics:
   • Accuracy:  1.0000 (100.00%)
   • Precision: 1.0000
   • Recall:    1.0000
   • F1-Score:  1.0000

🔍 Confusion Matrix:
[[10  0  0]
 [ 0  9  0]
 [ 0  0 11]]

📋 Classification Report:
              precision    recall  f1-score   support

      setosa       1.00      1.00      1.00        10
  versicolor       1.00      1.00      1.00         9
   virginica       1.00      1.00      1.00        11

    accuracy                           1.00        30
   macro avg       1.00      1.00      1.00        30
weighted avg       1.00      1.00      1.00        30

======================================================================
✨ PIPELINE COMPLETED SUCCESSFULLY!
======================================================================

🎓 You have successfully:
   ✅ Loaded and understood a dataset
   ✅ Split data into training and testing sets
   ✅ Applied a supervised learning algorithm
   ✅ Evaluated model performance
   ✅ Mastered the fundamental ML pipeline!

🏆 Model Accuracy: 100.00%
```

## Project Structure

```
decodelabs_tasks/
├── chatbot.py              # Main classification model implementation
├── requirements.txt        # Python dependencies
├── README.md              # This file
└── Artificial intelligence P2.pdf  # Project specifications
```

## Understanding the Code

### 1. **DataClassifier Class**
   - Core class that implements the complete ML pipeline
   - Handles data loading, splitting, training, evaluation, and prediction

### 2. **load_dataset()**
   - Loads the Iris dataset from scikit-learn
   - Displays dataset information and features

### 3. **split_data()**
   - Splits data into training (80%) and testing (20%) sets
   - Uses stratified splitting for balanced class distribution

### 4. **train_model()**
   - Trains a Random Forest Classifier with 100 decision trees
   - Random Forest is chosen for its accuracy and robustness

### 5. **evaluate_model()**
   - Calculates multiple performance metrics
   - Generates confusion matrix and classification report

### 6. **predict()**
   - Makes predictions on new data samples
   - Returns predicted class and confidence scores

## Key Metrics Explained

- **Accuracy:** Percentage of correct predictions
- **Precision:** Of positive predictions, how many were correct
- **Recall:** Of actual positives, how many were detected
- **F1-Score:** Harmonic mean of precision and recall

## Next Steps & Learning Opportunities

1. **Experiment with different algorithms:**
   - Try Decision Trees, KNN, SVM, Logistic Regression
   - Compare their performance metrics

2. **Use different datasets:**
   - Titanic dataset for survival prediction
   - Wine classification dataset
   - Diabetes prediction dataset

3. **Improve model performance:**
   - Tune hyperparameters
   - Feature engineering
   - Cross-validation

4. **Extend functionality:**
   - Save and load trained models
   - Visualize decision boundaries
   - Create a web interface

## Contact & Support

📞 **Phone:** +91 8933006408  
✉️ **Email:** decodelabs.tech@gmail.com  
🌐 **Website:** www.decodelabs.tech  
📍 **Location:** Greater Lucknow, India

## Conclusion

This project demonstrates that the true path to mastering Artificial Intelligence is through hands-on practice. By completing this supervised learning pipeline, you're building a real-world portfolio that showcases your skills to future employers. Experiment with different approaches, test with new data, and treat every result as a learning opportunity.

**Your journey to becoming a professional AI engineer starts here! 🚀**
