"""
Data Classification Using AI - Project 2
DecodeLabs Industrial Training Kit
Supervised Learning: Building a Classification Model
"""

import sys

import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, classification_report
import pandas as pd


def configure_output_encoding():
    """Ensure Unicode characters display correctly on Windows terminals."""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass

class DataClassifier:
    """
    A machine learning classifier that demonstrates supervised learning
    using the Iris dataset with RandomForest algorithm
    """
    
    def __init__(self, test_size=0.2, random_state=42):
        """Initialize the classifier with training parameters"""
        self.test_size = test_size
        self.random_state = random_state
        self.model = None
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
        self.dataset = None
        self.feature_names = None
        self.target_names = None
        
    def load_dataset(self):
        """Load the Iris dataset for classification"""
        print("\n" + "=" * 70)
        print("📊 LOADING DATASET")
        print("=" * 70)
        
        self.dataset = load_iris()
        self.feature_names = self.dataset.feature_names
        self.target_names = self.dataset.target_names
        
        print(f"\n✅ Dataset loaded successfully!")
        print(f"📈 Number of samples: {len(self.dataset.data)}")
        print(f"📊 Number of features: {len(self.feature_names)}")
        print(f"🎯 Number of classes: {len(self.target_names)}")
        print(f"\n🏷️  Features: {', '.join(self.feature_names)}")
        print(f"🎯 Classes: {', '.join(self.target_names)}")
        
        return self.dataset
    
    def split_data(self):
        """Split the dataset into training and testing sets"""
        print("\n" + "=" * 70)
        print("✂️  SPLITTING DATA")
        print("=" * 70)
        
        X = self.dataset.data
        y = self.dataset.target
        
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X, y, test_size=self.test_size, random_state=self.random_state
        )
        
        print(f"\n✅ Data split completed!")
        print(f"🏋️  Training set size: {len(self.X_train)} samples ({100-int(self.test_size*100)}%)")
        print(f"🧪 Testing set size: {len(self.X_test)} samples ({int(self.test_size*100)}%)")
        
        return self.X_train, self.X_test, self.y_train, self.y_test
    
    def train_model(self):
        """Train the Random Forest classification model"""
        print("\n" + "=" * 70)
        print("🤖 TRAINING MODEL")
        print("=" * 70)
        
        self.model = RandomForestClassifier(n_estimators=100, random_state=self.random_state)
        self.model.fit(self.X_train, self.y_train)
        
        print("\n✅ Model training completed!")
        print(f"📚 Algorithm: Random Forest Classifier")
        print(f"🌲 Number of trees: 100")
        
        return self.model
    
    def evaluate_model(self):
        """Evaluate the trained model on test data"""
        print("\n" + "=" * 70)
        print("📈 MODEL EVALUATION")
        print("=" * 70)
        
        y_pred = self.model.predict(self.X_test)
        
        accuracy = accuracy_score(self.y_test, y_pred)
        precision = precision_score(self.y_test, y_pred, average='weighted')
        recall = recall_score(self.y_test, y_pred, average='weighted')
        f1 = f1_score(self.y_test, y_pred, average='weighted')
        
        print(f"\n📊 Performance Metrics:")
        print(f"   • Accuracy:  {accuracy:.4f} ({accuracy*100:.2f}%)")
        print(f"   • Precision: {precision:.4f}")
        print(f"   • Recall:    {recall:.4f}")
        print(f"   • F1-Score:  {f1:.4f}")
        
        print(f"\n🔍 Confusion Matrix:")
        cm = confusion_matrix(self.y_test, y_pred)
        print(cm)
        
        print(f"\n📋 Classification Report:")
        print(classification_report(self.y_test, y_pred, target_names=self.target_names))
        
        return {
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1_score': f1
        }
    
    def predict(self, features):
        """Predict class for new samples"""
        if self.model is None:
            print("❌ Model not trained yet! Please train the model first.")
            return None
        
        prediction = self.model.predict([features])
        probability = self.model.predict_proba([features])
        
        return {
            'predicted_class': self.target_names[prediction[0]],
            'probability': probability[0]
        }
    
    def run_pipeline(self):
        """Execute the complete ML pipeline"""
        print("\n" + "🚀" * 35)
        print("DECODELABS - PROJECT 2: DATA CLASSIFICATION USING AI".center(70))
        print("Supervised Learning Pipeline".center(70))
        print("🚀" * 35)
        
        # Execute the complete pipeline
        self.load_dataset()
        self.split_data()
        self.train_model()
        metrics = self.evaluate_model()
        
        print("\n" + "=" * 70)
        print("✨ PIPELINE COMPLETED SUCCESSFULLY!")
        print("=" * 70)
        print(f"\n🎓 You have successfully:")
        print(f"   ✅ Loaded and understood a dataset")
        print(f"   ✅ Split data into training and testing sets")
        print(f"   ✅ Applied a supervised learning algorithm")
        print(f"   ✅ Evaluated model performance")
        print(f"   ✅ Mastered the fundamental ML pipeline!")
        print(f"\n🏆 Model Accuracy: {metrics['accuracy']*100:.2f}%\n")
        
        # Example predictions
        print("=" * 70)
        print("🔮 MAKING PREDICTIONS ON NEW DATA")
        print("=" * 70)
        
        # Test with first few samples from test set
        print("\nExample predictions:")
        for i in range(min(3, len(self.X_test))):
            sample = self.X_test[i]
            result = self.predict(sample)
            print(f"\n📌 Sample {i+1}:")
            print(f"   Features: {sample}")
            print(f"   Predicted Class: {result['predicted_class']}")
            print(f"   Confidence: {result['probability'].max()*100:.2f}%")

def main():
    """Main entry point for the classification pipeline"""
    configure_output_encoding()
    try:
        # Create classifier instance
        classifier = DataClassifier(test_size=0.2, random_state=42)
        
        # Run the complete ML pipeline
        classifier.run_pipeline()
        
        print("\n" + "=" * 70)
        print("📞 DecodeLabs Contact Information")
        print("=" * 70)
        print("   📱 Phone: +91 8933006408")
        print("   ✉️  Email: decodelabs.tech@gmail.com")
        print("   🌐 Website: www.decodelabs.tech")
        print("   📍 Location: Greater Lucknow, India")
        print("=" * 70 + "\n")
        
    except Exception as e:
        print(f"❌ Error occurred: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
