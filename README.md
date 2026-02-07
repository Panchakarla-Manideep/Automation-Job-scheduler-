A simple **full-stack Job Scheduler application** built using **Flask (Python)** for the backend and **HTML + Tailwind CSS + JavaScript** for the frontend.

This project allows users to:
- Create jobs with priority and payload
- View all jobs
- Run jobs manually
- Track job status (pending → running → completed)
- Send a webhook notification after job completion

- Technologies used in
- 1. Backend: Python
- Flask
- Flask-SQLAlchemy
- SQLite
- Flask-CORS
- Requests
- dotenv

- 2. frontend: HTML
- Tailwind CSS
- JavaScript (Fetch API)

- 3. Database: SQLite
 
  1. first created a folder app.py in backend and installed all packages cd backend,pip install flask flask-cors flask-sqlalchemy python-dotenv requests, python app.py. after the backend code will runs on:http://127.0.0.1:5000
after when runs that url in browser you will see :
{
  "message": "Job Scheduler Backend is running"
}

2. after that backend runs successfully.
3. now we have to go for frontend: The frontend is a lightweight dashboard UI built using HTML, Tailwind CSS, and JavaScript.
It communicates with the Flask backend through REST APIs using the browser’s Fetch API.
The frontend allows users to:
1.Create new jobs
2.View all jobs in a table
3.Run jobs manually
4.Track job status updates in real time

How to Run the Frontend: Open index.html directly in a browser OR
Use VS Code Live Server for better development experience. OR open the index file it just takes u yo the browser. and you can see a page:posting the jobs and a run button to complete the status of pending to completed.

“After a job is created from the frontend, the backend stores the job details in a SQLite database for persistent storage.”

