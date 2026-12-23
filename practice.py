import joblib
from pathlib import Path

# Get the folder where this Python file is located
project_folder = Path(__file__).resolve().parent

# Load the saved model
model = joblib.load(project_folder / "spam_model.pkl")

# Load the saved vectorizer
vectorizer = joblib.load(project_folder / "vectorizer.pkl")
# Get a new message from the user
user_message = input("Enter a message: ")

# Check if the message is empty
if user_message == "":
    print("Please enter a message")

else:
    # Convert the message into numerical data
    user_message_vectorized = vectorizer.transform([user_message])

    # Predict whether the message is Spam or Normal
    result = model.predict(user_message_vectorized)

    # Display the prediction result
    print("Result:", result[0])
#import sqlite3 to work with databases
import sqlite3

#connect to database
connection=sqlite3.connect("spam_database.db")


# Create a cursor to execute SQL commands
cursor = connection.cursor()

# Create a table to store messages and their results
cursor.execute("""
CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY,
    message TEXT,
    result TEXT
)
""")

# Save database changes
connection.commit()

# Display confirmation
print("Table created successfully!")

# Save the user's message and prediction result
cursor.execute("""
INSERT INTO messages (message, result)
VALUES (?, ?)
""", (user_message, result[0]))

# Save changes to the database
connection.commit()

# Display confirmation
print("Message saved successfully!")



 # Read all messages from the database
cursor.execute("SELECT * FROM messages")

# Get all rows returned by the query = دریافت تمام نتایج
rows = cursor.fetchall()

# Display saved messages
for row in rows:
    print(row)

# Select only messages classified as Spam
cursor.execute("""
SELECT * FROM messages
WHERE result = 'Spam'
""")

# Get all matching rows
rows = cursor.fetchall()

# Display the results
for row in rows:
    print(row)
# Close the database connection
connection.close()