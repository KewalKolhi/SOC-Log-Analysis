# Incident Report – SOC Log Analysis

## 1. Executive Summary

This report documents a simulated suspicious login activity detected in the sample access logs for the Justice & Co. Law Associates document portal.

The analysis identified six failed login-related HTTP responses from the same source IP address, `198.51.100.99`, within 49 seconds.

The activity meets the project's DR-001 detection condition. This is a controlled test using synthetic log data and is not evidence of a confirmed real-world security incident.

## 2. Incident Details

| Field | Details |
|---|---|
| Incident ID | INC-001 |
| Project | SOC Log Analysis and Incident Detection Pipeline |
| Client | Justice & Co. Law Associates |
| Incident Type | Repeated Failed Login Attempts |
| Source IP | 198.51.100.99 |
| Target Endpoint | POST /login |
| Total Events | 6 |
| HTTP 401 Responses | 4 |
| HTTP 403 Responses | 2 |
| First Event | 02 Dec 2026, 12:00:01 |
| Last Event | 02 Dec 2026, 12:00:50 |
| Duration | 49 seconds |
| Detection Rule | DR-001 |
| MITRE ATT&CK Mapping | T1110.001 – Password Guessing |
| Data Type | Synthetic / Simulated |

## 3. Evidence and Timeline

The following entries were identified in `attack_logs.txt`:

| Time | Source IP | Request | HTTP Status |
|---|---|---|---|
| 12:00:01 | 198.51.100.99 | POST /login | 401 |
| 12:00:10 | 198.51.100.99 | POST /login | 401 |
| 12:00:20 | 198.51.100.99 | POST /login | 403 |
| 12:00:30 | 198.51.100.99 | POST /login | 401 |
| 12:00:40 | 198.51.100.99 | POST /login | 401 |
| 12:00:50 | 198.51.100.99 | POST /login | 403 |

**Detection Result:**

DR-001 identifies more than five failed login attempts from the same IP address within one minute.

- Observed attempts: 6
- Configured threshold: More than 5
- Observed duration: 49 seconds
- Result: Detection condition met

## 4. MITRE ATT&CK Mapping

**Technique ID:** T1110.001

**Technique Name:** Password Guessing

The observed pattern is mapped to Password Guessing because repeated failed login attempts can be associated with password-guessing behavior.

However, the available logs do not confirm that passwords were actually guessed. HTTP 403 responses may also indicate an authorization restriction.
## 5. Impact Assessment

The analysis identified six failed login-related HTTP responses from source IP `198.51.100.99` within 49 seconds.

**Confirmed Findings:**
- Repeated failed login-related attempts were observed.
- No successful access to the document portal was confirmed.
- No evidence of data access or data exposure was identified in the available logs.
- No system compromise was confirmed.

**What the Attacker Gained:**

There is no evidence that the source IP gained access to the portal, user accounts, or client documents.

**Security Assessment:** Suspicious login attempts detected. No breach or successful unauthorized access confirmed.

Further investigation using authentication and application logs is recommended to establish whether any activity occurred outside the available sample.

## 6. Recommended Remediation and Next Steps

The client IT team should consider the following defensive actions:

1. **Verify the source:** Check whether the source IP is associated with trusted users, internal systems, or expected services.
2. **Review authentication logs:** Look for related login activity and check whether any successful authentication occurred after the failed attempts.
3. **Apply access controls:** If the source is confirmed as untrusted, consider temporary blocking or rate-limiting through the firewall or Web Application Firewall (WAF), according to organizational policy.
4. **Protect user accounts:** Review affected account activity. Reset passwords if compromise or suspicious successful access is confirmed, and enable Multi-Factor Authentication (MFA).
5. **Preserve evidence:** Keep relevant logs for investigation and future reference.
6. **Continue monitoring:** Monitor for repeated login failures or similar activity from other source IP addresses.
7. **Escalate if necessary:** Report confirmed suspicious activity to the responsible security or IT team.

## 7. Conclusion and Handover

The analysis of the synthetic access logs identified six failed login-related responses from `198.51.100.99` within 49 seconds.

The activity satisfies the DR-001 detection condition and is mapped to MITRE ATT&CK technique T1110.001.

This report demonstrates how repeated login failures can be identified, documented, and handed over for further investigation.

The findings are based only on simulated data. Further verification using real authentication and security logs would be required before confirming an actual incident.

**Prepared by:** Kewal Kolhi  
**Project:** SOC Log Analysis and Incident Detection Pipeline  
**Department:** Cyber Security  
**Client:** Justice & Co. Law Associates
