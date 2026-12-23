# AI Spam Message Detection

A simple machine learning project that detects whether a text message is Spam or Normal.

## Project Description

This project uses Python and the Naive Bayes algorithm to classify text messages.

It also saves user messages and prediction results in an SQLite database.

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Joblib
- SQLite
- Git and GitHub

## Installation and Usage

1. Clone the repository:

   git clone https://github.com/mohammadloserbad/AI_platform-.git

2. Install the required libraries:

   pip install pandas scikit-learn joblib

3. Run the project:

   python read_data.py

## How It Works

1. The dataset is loaded from a CSV file.
2. Duplicate messages are removed.
3. The dataset is divided into training and testing sets.
4. CountVectorizer converts text messages into numerical features.
5. The Naive Bayes model is trained using the training data.
6. The model predicts whether messages are Spam or Normal.
7. The model's accuracy is calculated.
8. User messages and prediction results are stored in SQLite.

## Project Structure

- message.csv: Dataset
- read_data.py: Main project code
- practice.py: Python and SQL practice
- spam_database.db: SQLite database (generated locally)
- spam_model.pkl: Trained model (generated locally)
- vectorizer.pkl: Saved text vectorizer (generated locally)

## Author

Mohammad Rasool Noroozi