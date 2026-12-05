# AttendX — AI-Based Smart Attendance System

## Overview

AttendX is an AI-powered smart attendance management system that automates classroom attendance using Face Recognition and Voice Recognition.
The system provides separate interfaces for teachers and students, allowing teachers to manage subjects, track attendance, and generate reports, while students can register, enroll in subjects, mark attendance, and view their attendance records.

## Key Features

- **Face Recognition:** Identifies registered students from classroom photographs using facial recognition.
- **Voice Recognition:** Provides an additional attendance verification method using voice profiles.
- **Student Registration:** Allows students to register and create their profiles.
- **Teacher Authentication:** Secure teacher login and authentication.
- **Subject Management:** Teachers can create subjects and manage student enrollment.
- **QR Code Enrollment:** Students can join subjects using QR codes or shared class links.
- **Automated Attendance:** Processes classroom photos and individual audio recordings to identify students.
- **Attendance Confirmation:** Allows teachers to review and confirm attendance records.
- **Attendance Reports:** Provides attendance statistics and reports for teachers and students.
- **Cloud Database:** Stores student profiles, subject details, and attendance records using Supabase.
  
## Technologies Used

- Python
- Streamlit
- Flask
- OpenCV
- Face Recognition
- Dlib
- Resemblyzer
- Librosa
- NumPy
- Pandas
- Supabase (PostgreSQL)
- Bcrypt
- Pillow

## How to Run

1. Clone the Repository - git clone https://github.com/Ranjith-28/AI-Attendance-System.git

2. Run the AttendX Application
 - Open a terminal and navigate to the AttendX directory.
 -   cd AI-Attendance-System/AttendX

 - Install the required dependencies using the project's requirements file.
 -   pip install -r requirements.txt

 - Start the Streamlit application:
 -   streamlit run app.py

3. Run the Frontend Application
 - Open another terminal and navigate to the frontend directory.
 -   cd AI-Attendance-System/AttendX-Frontend

 - Install its required dependencies, if a separate requirements file is provided.

 - Start the Flask application:
 -   python app.py

- The frontend landing page runs on port 5002, while the main Streamlit application runs on port 8501.

## Output

- The system provides:
- Student and teacher dashboards.
- Automated attendance identification using face and voice recognition.
- Subject enrollment and QR code-based joining.
- Attendance confirmation and tracking.
- Student attendance statistics and teacher reports.
