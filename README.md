# CyberShield – Security Log Monitoring and Threat Detection System

## Project Overview

CyberShield is a Python-based cybersecurity project designed to analyze security logs, identify suspicious login activities, detect potential brute-force attacks and generate security analysis reports through an interactive web dashboard.

## Key Features

- Security log file upload and analysis
- Failed login detection
- Suspicious IP address identification
- Potential brute-force attack detection
- Rule-based threat severity classification
- Interactive security analytics charts
- Automated PDF report generation
- File extension and upload size validation
- Health monitoring endpoint

## Technologies Used

- Python
- Flask
- HTML5
- CSS3
- JavaScript
- Chart.js
- ReportLab
- Regular Expressions
- Git and GitHub

## Installation and Execution

1. Clone the repository and open the project folder.
2. Create a virtual environment:

   `python3 -m venv .venv`

3. Activate the virtual environment on macOS:

   `source .venv/bin/activate`

4. Install dependencies:

   `python -m pip install -r requirements.txt`

5. Start the Flask application:

   `python app.py`

6. Open http://127.0.0.1:5000 in your browser.

## Demo Testing

Upload the `samples/demo_logs.txt` file using the dashboard.

Expected results:

- Total Logs: 7
- Failed Login Attempts: 5
- Suspicious IP Addresses: 1
- Threat Severity: CRITICAL
- Potential Brute-Force Attack: Detected

## Learning Outcomes

- Security log analysis
- Authentication threat detection
- Python backend development
- Flask application development
- Data visualization
- PDF report automation
- Basic application testing

## Limitations

CyberShield is an educational cybersecurity prototype. Detection is based on predefined rules rather than real-time monitoring or machine learning. It is intended for local demonstration, not production deployment.

## Future Enhancements

- Real-time log monitoring
- Database integration
- Time-based threat detection
- User authentication
- Email alert notifications
- Advanced anomaly detection
## Project Screenshots

### CyberShield Dashboard

![Dashboard](screenshots/dashboard.png)

### Security Analysis Results

![Threat Analysis](screenshots/threat_analysis.png)

### Security Threat Analytics

![Analytics](screenshots/analytics.png)