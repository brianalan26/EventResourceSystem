# Event Scheduling & Resource Allocation System

## Overview

The Event Scheduling System is a Flask-based application designed to help organizations manage their events and shared resources—such as rooms, instructors, and equipment—effectively and without conflict.

I built this project to solve the common problem of "double-booking" resources. The system enforces strict backend validation to ensure that resources are available before they are assigned, while also providing clear visibility into schedule overlaps and utilization metrics.

The codebase follows a clean, modular architecture using Flask Blueprints, making it easy to maintain and extend.

## Key Features

### Core Scheduling
*   **Event Management**: Create and track events with precise start and end times.
*   **Resource Allocation**: Assign multiple resources (rooms, equipment, or staff) to events.
*   **Conflict Detection**: The system automatically checks for overlap, nested intervals, or partial conflicts before saving any allocation.

### Insights & Reporting
*   **Dashboard**: A high-level view of current activity, including total events and upcoming bookings.
*   **Timeline View**: A chronological list of events to visualize the day's schedule.
*   **Utilization Reports**: Calculate exactly how many hours each resource is being used over a specific period.

### User Experience
*   **Modern UI**: Built with Bootstrap 5 for a clean, responsive layout.
*   **Feedback**: Clear error messages when conflicts occur, and confirmation prompts for destructive actions.

## Tech Stack

*   **Backend**: Python, Flask (with Blueprints)
*   **Database**: SQLite (default configuration), compatible with MySQL via SQLAlchemy.
*   **Frontend**: Jinja2 Templates, Bootstrap 5, Custom CSS.
*   **Forms**: Flask-WTF for validation.

## Project Structure

```text
event-resource-system/
├── app/
│   ├── models.py              # Database models
│   ├── routes/                # Blueprint definitions
│   ├── templates/             # HTML templates
│   ├── static/                # CSS and assets
│   └── utils/
│       └── conflict_checker.py # Core validation logic
├── instance/
├── run.py                     # Entry point
├── seed.py                    # Data population script
├── requirements.txt
└── .gitignore
```

## Setup Instructions

1.  **Navigate to the project directory**:
    ```bash
    cd event-resource-system
    ```

2.  **Install dependencies**:
    Make sure you have Python 3.8 or newer installed.
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure environment**:
    A `.env` file is provided for local development. You can update the `SECRET_KEY` if needed.

4.  **Seed the database**:
    Initialize the app with sample data to test the conflict logic immediately.
    ```bash
    python seed.py
    ```

5.  **Run the server**:
    ```bash
    python run.py
    ```
    Access the application at `http://127.0.0.1:5000`.

## Video Walkthrough

I've recorded a short video explaining the architectural decisions and demonstrating the conflict detection in action:

👉 **[View Project Demo](https://drive.google.com/drive/folders/10JzIFeq3-4sqJPYFE3ulWVRQievBJ30R?usp=sharing)**

## Design Decisions & Trade-offs

I intentionally skipped user authentication for this version to focus purely on the scheduling logic and resource validation, as per the assignment scope.

Time handling currently uses server-local time. For a production environment, I would refactor this to store all timestamps in UTC and handle timezone conversion on the client side.

## Future Plans

*   **Calendar Integration**: Adding a drag-and-drop calendar library (like FullCalendar) would significantly improve the user experience.
*   **Notifications**: Sending email or Slack alerts when a resource is booked.
*   **Access Control**: Implementing role-based permissions (e.g., separating Admin and Viewer roles).

---

**Brian Alan**
