# FitTrack 🏋️‍♂️

FitTrack is a Flask-based web application that helps users calculate their daily calorie needs
and provides clear, actionable fitness guidance instead of just displaying numbers.

The project focuses on **guiding users step by step** toward healthier decisions by explaining
*why* certain calorie targets and workout plans matter.

🎥 **Demo Video:**  
https://youtu.be/B2Y0kSyMTpk

---

## Features

- 🧮 **Calorie Calculator**  
  Calculates daily calorie needs based on age, weight, height, and activity level.

- 📘 **Guided Plan Page**  
  Explains calorie results before showing recommended actions, helping users understand
  *why* they should follow a specific plan.

- 🔒 **Controlled User Flow**  
  The Plan page is inaccessible until the calorie calculation is completed, ensuring
  a logical step-by-step experience.

- 💪 **Home Workout Plans**  
  Simple Push / Pull / Legs routines designed for home workouts using dumbbells only.

---

## Tech Stack

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS, JavaScript
- **Templating:** Jinja2
- **Styling:** Custom CSS + adapted external styles

---

## Project Structure

fittrack/
│
├── app.py                 # Main Flask application and routes
│
├── templates/              # HTML templates
│   ├── layout.html         # Base layout (inspired by CS50 Finance)
│   ├── home.html           # Landing page
│   ├── calories.html       # Calorie calculator page
│   ├── plan.html           # Results and guidance page
│   └── exercises.html      # Workout plans page
│
├── static/                 # Static files
│   ├── style.css           # Custom CSS styles
│   └── style2.css          # Adapted UI/button styles
│
└── README.md               # Project documentation

---

## Design Decisions

- Flask was chosen for its simplicity and flexibility for small-to-medium web applications.
- Calculations are handled on the client side to keep the app lightweight and fast.
- The Plan page is locked until the calorie calculation is completed to prevent users
  from skipping important steps.
- JavaScript is embedded directly in HTML files for faster testing and iteration.

---

## Challenges & Lessons Learned

- Improved my understanding of CSS layout, positioning, and responsiveness.
- Gained hands-on experience connecting Flask routes and passing data between pages.
- Learned how user experience decisions can guide behavior, not just display information.

---

## Future Improvements

- User authentication and saved fitness plans
- Meal suggestions and nutrition tracking
- Mobile responsiveness
- Visual charts and progress tracking

---

## Personal Note

I built FitTrack as my final project for CS50x.
Without access to college, this project represents my journey into programming,
problem-solving, and building tools that help real people.

This is CS50.