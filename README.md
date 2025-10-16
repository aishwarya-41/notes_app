# Notes App
A basic note-taking application built with HTML, CSS, and JavaScript for the frontend, and a Flask (Python) backend with a SQL database for persistent note storage and management.

# Table of Contents
- Overview
- Features
- Screenshots & Demo
- Tech Stack
- Setup Instructions
- Usage
- Contributing
- License

# Overview
This Notes App helps users to quickly write, save, update, and delete notes. The interface is clean and responsive, and all notes are stored securely on a SQL backend, making your information accessible across sessions.

# Features
- Create Notes: Add new notes easily from the web interface
- View Notes: Browse all your existing notes
- Delete Notes: Remove notes you no longer need
- Persistent Storage: All notes are stored in a SQL database, not just in local storage


# Screenshots & Demo
<img width="2980" height="1592" alt="image" src="https://github.com/user-attachments/assets/381ddcc2-546e-4a8f-8fb8-fe390f454056" />
<img width="2986" height="1608" alt="image" src="https://github.com/user-attachments/assets/d970ae3a-c870-41a6-9f5e-cc788c85e5ad" />


# Tech Stack
- Frontend: HTML, CSS, JavaScript
- Backend: Python (Flask), MySQL 

# Setup Instructions
- Clone the Repository: <br>
bash <br>
git clone https://github.com/aishwarya-41/notes_app.git <br>
cd notes_app <br>

- Install Python Dependencies: <br>
bash <br>
Manually install Flask and a SQL library

- Initialize the Database: <br>
The app should create the SQL database automatically on first run, or follow project instructions if a setup script is present.

- Run the Flask App: <br>
bash <br>
python server.py

- Access the App: <br>
Open your browser and navigate to http://localhost:5000 (or the configured port).

# Usage
- Click “Add Note” to create new notes.
- Click on the button in the note to delete them.
- All changes are saved to the SQL database via the Flask backend.

# Contributing
Contributions, suggestions, and bug fixes are welcome! Please open issues or make a pull request to help improve the application.

# License
Distributed under the MIT License.
