# SOC Log Analysis and Incident Detection Pipeline

## Project Overview

This project implements a Python-based Security Operations Center (SOC) log analysis workflow for Justice & Co. Law Associates. It analyzes synthetic web server login logs to identify failed login attempts, monitor HTTP response codes, and identify IP addresses with the highest number of denied login attempts.

## Project Information
- Intern: Kewal Kolhi
- Client: Justice & Co. Law Associates
- Department: Technology Cyber Security
- Project Duration: 02 December 2026 – 08 December 2026
- Tools: Python 3, VS Code

## Project Objectives
- Generate 500 synthetic login log entries.
- Parse log entries using Python Regular Expressions.
- Count total requests and unique IP addresses.
- Identify failed or denied login attempts.
- Calculate HTTP status code frequency.
- Identify the top 3 IP addresses with the most failed attempts.
- **Additional Analysis:** The top 3 IP addresses with the most failed login attempts and HTTP status code frequency are additional analysis features implemented beyond the client's core requirements.

## Project Structure

```text
SOC-Log-Analysis/
│
├── generate_logs.py
├── access_logs.txt
├── analyze_logs.py
└── README.md
```

## HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 200 | Successful request |
| 401 | Unauthorized |
| 403 | Forbidden |

Both HTTP 401 and 403 responses are counted as failed or denied login attempts.

## How to Run

### 1. Generate Synthetic Logs

```bash
python generate_logs.py
```

This creates 500 synthetic login log entries in `access_logs.txt`.

### 2. Analyze Logs

```bash
python analyze_logs.py
```

The script reads the generated log file and displays a summary of the login activity in the terminal.

## Sample Analysis Results

| Metric | Result |
|---|---:|
| Total Requests | 500 |
| Unique IP Addresses | 10 |
| Failed Attempts | 188 |
| HTTP 200 | 312 |
| HTTP 401 | 115 |
| HTTP 403 | 73 |

### Top 3 IP Addresses with Failed Attempts

| IP Address | Failed Attempts |
|---|---:|
| 192.0.2.20 | 24 |
| 192.0.2.25 | 23 |
| 192.0.2.15 | 21 |

**Note:** These results represent one generated dataset. Since the log generator uses random values, results may change each time it runs.

## Data Note

The project uses synthetic web server log records to demonstrate and validate the log ingestion and analysis workflow. The generated IP addresses and login events are test data and do not represent actual client traffic.

A high number of failed login attempts may indicate suspicious activity, but it does not independently confirm an attack.

## Project Status

**Task 1: Log Generation and Analysis — Core implementation completed and under review.**
