
# Import pandas library to work with CSV data
import pandas as pd

# Import joblib to save and load the trained model
import joblib

# import sqlite3 to work with the database
import sqlite3

# Import train_test_split to divide data into training and testing sets
from sklearn.model_selection import train_test_split

# Import CountVectorizer to convert text messages into numbers
from sklearn.feature_extraction.text import CountVectorizer

# Import MultinomialNB algorithm to classify messages
from sklearn.naive_bayes import MultinomialNB

# Import accuracy_score to calculate model accuracy
from sklearn.metrics import accuracy_score

# connect to the sQlite database
connection=sqlite3.connect("spam_database.db")

# creat a  cursor to execute sQl commands
cursor=connection.cursor()

# creat a table to store message and prediction result
cursor.execute(""" create table if not exists messages(id integer primary key,message text,result text) """)

# save database chnge
connection.commit()


# Read dataset from CSV file
data = pd.read_csv("message.csv")

# Display the total number of messages
print("Total messages:", len(data))

# Display the number of each message type
print(data["label"].value_counts())


# Remove duplicate rows from dataset
data = data.drop_duplicates()


# Separate input messages (X) and their labels (y)
X = data["message"]
y = data["label"]


# Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# Display the number of training and testing messages
print("Training messages:", len(X_train))
print("Testing messages:", len(X_test))

# Display the number of training and testing labels
print("Training labels:", len(y_train))
print("Testing labels:", len(y_test))


# Create a Naive Bayes classification model
model = MultinomialNB()

# Create a text vectorizer
vectorizer = CountVectorizer()


# Convert training messages into numerical data
x_train_vectorized = vectorizer.fit_transform(X_train)

# Train the model using numerical messages and their labels
model.fit(x_train_vectorized, y_train)

# save the trained model
joblib.dump(model,"spam_model.pkl")

# save the trained vectorizer
joblib.dump(vectorizer,"vectorizer.pkl")


# Convert testing messages using the same vocabulary
x_test_vectorized = vectorizer.transform(X_test)

# Predict the labels of testing messages
prediction = model.predict(x_test_vectorized)


# Display predicted labels
print("Predicted:", prediction)

# Display actual labels
print("Actual:", y_test.values)


# Calculate model accuracy
accuracy = accuracy_score(y_test, prediction)

# Display model accuracy
print("Accuracy:", accuracy)


# Get a new message from the user
user_message = input("Enter a message: ")

# Check if the user entered an empty message
if user_message == "":
    print("Please enter a message")

else:
    # Convert the user's message into numerical data
    user_message_vectorized = vectorizer.transform([user_message])

    # Predict whether the message is Spam or Normal
    result = model.predict(user_message_vectorized)

    # Display the prediction result
    print("Result:", result[0])
    # Save the user's message and prediction result
    cursor.execute("""
    INSERT INTO messages (message, result)
    VALUES (?, ?)
    """, (user_message, result[0]))

    # Save database changes
    connection.commit()

    print("Message saved successfully!")

# read all saved messages rom the database
#cursor.execute("""select*from messages """)

# get all rows from the database
#rows=cursor.fetchall()

# display saved message
#for row in rows:
#    print(row)
    
# read only spam message from the database
# Read only Normal messages from the database
cursor.execute("""
SELECT * FROM messages
WHERE result = 'Normal'
""")

# Get all Normal messages
normal_messages = cursor.fetchall()

# Display Normal messages
for row in normal_messages:
    print(row)
    
# Close the database connection
connection.close()