# FlowTrack – Workflow Bottleneck Detection and Delay Risk Prediction System

## About the Project

FlowTrack is a workflow management system designed to track tasks, monitor their progress, identify workflow bottlenecks, and predict possible delays. It helps users manage tasks efficiently and understand which tasks need attention.

## Features

- Add and manage workflow tasks.
- Assign tasks to employees.
- Track task status and progress.
- Set expected completion dates.
- Identify delayed tasks.
- Categorize tasks into Low, Medium, and High delay risk.
- View dashboard summaries.
- Display stages with frequently delayed tasks.

## Technologies Used

- **Frontend:** HTML, CSS
- **Backend:** Python Flask
- **Database:** SQLite
- **Tools:** Visual Studio Code, Git, GitHub

## Project Structure

```text
FlowTrack/
│
├── app.py
├── requirements.txt
├── flowtrack.db
│
├── templates/
│   ├── base.html
│   ├── index.html
│   └── add_task.html
│
└── static/
    └── style.css
```

## Installation and Setup

1. Clone or download this repository.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Install the required package:

```bash
pip install -r requirements.txt
```

5. Run the application:

```bash
python app.py
```

6. Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Future Enhancements

- User login and authentication.
- Detailed stage-wise processing time analysis.
- Advanced bottleneck detection.
- Improved delay prediction using machine learning.
- Interactive charts and detailed reports.

## Objective

The main objective of FlowTrack is to improve workflow efficiency by helping users monitor tasks, recognize delays, and make better decisions through workflow insights.

---

**Project Name:** FlowTrack  
**Domain:** Workflow Management and Delay Prediction  
**Developed using:** Python Flask and SQLite