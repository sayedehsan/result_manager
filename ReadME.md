Student Result Manager (Static)
This is a simple, command-line-based Student Result Management System built with Python. It allows users to manage student records by adding names, roll numbers, and marks, and then evaluating their pass/fail status.

🚀 Project Overview
This project was developed to practice core Python programming concepts without the complexity of a Graphical User Interface (GUI). It focuses on:

Dictionary Data Structures: Using roll_number as a unique key to store nested student data.

Infinite Loops: Utilizing while True to keep the application running until the user chooses to exit.

Conditional Logic: Using if-elif-else blocks to handle menu navigation and grade calculation.

Input Handling: Capturing and casting user data (strings and floats).

🛠 Features
Add Student: Input name, roll number, and marks.

View Students: Display a list of all recorded students.

Check Result: Search by roll number to see if a student passed (50+ marks) or failed.

Data Integrity: Uses unique roll numbers to ensure records are organized.

💻 Tech Stack
Language: Python 3.x

UI: Terminal / Command Prompt (CLI)

📋 Prerequisites
Python installed on your machine.

🏃 How to Run
Open your terminal or command prompt.

Navigate to the folder where your script is saved.

Run the script using:

Bash
python student_result_manager.py
Follow the on-screen menu instructions:

Plaintext
Student Result Management System
1. Add Student
2. View Student
3. Check Result
4. Exit
📝 Example Usage
To Add: Select 1, enter "John Doe", Roll "101", and Mark "75".

To Check Result: Select 3, enter "101". The system will output: John Doe has passed with 75.0 marks.