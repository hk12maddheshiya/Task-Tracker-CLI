#Task Manager (CLI-Based)

A simple and powerful Command Line Task Manager built with Python. You can add, list, delete, and mark tasks as complete — all from the terminal. Task data is stored in tasks.json, so everything is saved permanently.

🛠️ Prerequisites

Before running the project, make sure you have Python installed.

Open Command Prompt (CMD).

Type the following command and press Enter:

   python

If you see a version number (e.g., Python 3.10.x), you are good to go!
![alt text](image-3.png)

📦 Installation & Usage
Follow these steps to run the application on your computer.

1️⃣ Download & Setup
Download the project ZIP and Extract All to a folder.

2️⃣ Navigate to Project Folder
Open your Command Prompt (CMD) and go to the folder where you extracted the files:

cd C:\Users\YourName\Desktop\task_manager
(Note: Replace the path above with your actual folder path)

3️⃣ Run the Application
Run the CLI tool using Python:

python main.py

When you run the application, the menu will look like this:

![alt text](image-2.png)


🔹 Core Features
✅ Add Tasks – Create tasks with title, description, and due date.

📋 List Tasks – Display all tasks neatly.

❌ Delete Tasks – Remove tasks by ID.

✔️ Mark Tasks as Complete – Update task status.

💾 Persistent Storage – All tasks are saved in tasks.json.

🔢 Auto-Incrementing IDs – Uses max_id + 1 so IDs are unique and persistent.

🎁 Bonus Features (Completed)
⭐ 1. Due Date Support
Accepts due dates in YYYY-MM-DD format.

User input is validated.

Invalid or empty dates are allowed but handled safely.

⭐ 2. Sort Tasks by Due Date
Tasks are sorted chronologically based on the due date.

Sorting is done using the string format YYYY-MM-DD, which naturally sorts in correct date order.

Tasks with empty or invalid dates are placed at the end.

Dates are stored as strings in JSON for readability.

🧠 Challenges Faced

Since my primary programming language is C++, I am more used to implementing logic manually rather than using Python-specific built-ins.

Because of this, I had to refer to Python documentation for things like JSON handling, list filtering, and sorting.

This project helped me understand how to implement features the "Python way" while adapting from a C++ mindset.

