# SOC Log Analysis and Incident Detection Pipeline

## Project Overview

This project implements a beginner-level Python-based Security Operations Center (SOC) log analysis and incident detection workflow for Justice & Co. Law Associates.

The project uses synthetic web server login logs to demonstrate log generation, parsing, failed login detection, MITRE ATT&CK mapping, and incident reporting.

## Project Information

- **Intern:** Kewal Kolhi
- **Client:** Justice & Co. Law Associates
- **Department:** Technology Cyber Security
- **Project Duration:** 02 December 2026 – 08 December 2026
- **Tools:** Python 3, VS Code, GitHub

## Project Objectives

- Generate synthetic login log entries.
- Parse log entries using Python Regular Expressions.
- Count total requests and unique IP addresses.
- Identify failed or denied login attempts.
- Calculate HTTP status code frequency.
- Identify IP addresses with the highest number of failed attempts.
- Develop detection rules for suspicious login activity.
- Map detection rules to MITRE ATT&CK techniques.
- Prepare an incident report with evidence, timeline, impact assessment, and recommended next steps.

## Project Structure

```text
SOC-Log-Analysis/
│
├── generate_logs.py
├── access_logs.txt
├── analyze_logs.py
├── incident_report.md
├── README.md
│
└── Task-2-Detection-Rules/
    ├── detection_rules.md
    ├── MITRE_Mapping.md
    └── TASK2_README.md
```

## Task 1: Log Ingestion and Parsing

### Implementation

- Generated 500 synthetic login log entries.
- Parsed log entries using Python Regular Expressions.
- Counted total requests and unique IP addresses.
- Identified failed or denied login attempts.
- Calculated HTTP status code frequency.
- Identified the top 3 IP addresses with the most failed attempts.

### HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 200 | Successful request |
| 401 | Unauthorized |
| 403 | Forbidden |

Both HTTP 401 and 403 responses are counted as failed or denied login attempts in this project.

### Sample Analysis Results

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

## Task 2: Detection Rules and MITRE ATT&CK Mapping

Three detection rules were developed to identify suspicious login activity.

| Rule ID | Detection Description | MITRE ATT&CK |
|---|---|---|
| DR-001 | More than 5 failed login attempts from the same IP within 1 minute | T1110.001 – Password Guessing |
| DR-002 | 10 or more failed attempts from at least 5 different IPs within 10 minutes | T1110 – Brute Force |
| DR-003 | At least 5 failed attempts from the same IP followed by an HTTP 200 response within 10 minutes | T1078 – Valid Accounts |

The rules are documented and mapped to MITRE ATT&CK in the `Task-2-Detection-Rules` folder.

**Note:** An HTTP 200 response alone does not confirm successful authentication. Additional authentication evidence is required.

## Task 3: Incident Reporting and Handover

A simulated suspicious login activity was selected from the sample logs and documented in `incident_report.md`.

### Incident Summary

| Field | Details |
|---|---|
| Incident ID | INC-001 |
| Source IP | 198.51.100.99 |
| Target Endpoint | POST /login |
| Total Events | 6 |
| HTTP 401 Responses | 4 |
| HTTP 403 Responses | 2 |
| Duration | 49 seconds |
| Detection Rule | DR-001 |
| MITRE ATT&CK | T1110.001 – Password Guessing |

### Report Contents

- Executive Summary
- Incident Details
- Evidence and Timeline
- MITRE ATT&CK Mapping
- Impact Assessment
- Recommended Remediation and Next Steps
- Conclusion and Handover

**Important:** This incident is based on synthetic test data. It demonstrates the detection and reporting process and does not confirm a real-world attack or compromise.

## Data Note

The project uses synthetic web server log records to demonstrate and validate the log ingestion and analysis workflow. Generated IP addresses and login events are test data and do not represent actual client traffic.

A high number of failed login attempts may indicate suspicious activity, but it does not independently confirm an attack.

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

The script reads the generated log file and displays a summary of login activity in the terminal.

## Project Deliverables

1. Python log generation script.
2. Python log analysis and parsing script.
3. Synthetic access log dataset.
4. Detection rules documentation.
5. MITRE ATT&CK mapping documentation.
6. Incident report and handover documentation.

## Project Status

- **Task 1:** Log Ingestion and Parsing – Implementation completed.
- **Task 2:** Detection Rules and MITRE ATT&CK Mapping – Completed.
- **Task 3:** Incident Reporting and Handover – Incident report prepared; final handover pending.
