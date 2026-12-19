
import re


def analyze_logs(file_path):
    """
    Read a security log file and identify suspicious activities.
    """

    total_logs = 0
    failed_logins = 0
    suspicious_ips = set()
    failed_attempts_by_ip = {}

    with open(file_path, "r", encoding="utf-8") as log_file:

         for line in log_file:

            if not line.strip():
                continue

            total_logs += 1
        

            if "failed login" in line.lower():
                failed_logins += 1

                ip_match = re.search(
                    r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
                    line
                )

                if ip_match:
                    ip = ip_match.group()

                    failed_attempts_by_ip[ip] = (
                        failed_attempts_by_ip.get(ip, 0) + 1
                    )

                    suspicious_ips.add(ip)

    # Classify threat severity
    if failed_logins >= 5:
        severity = "CRITICAL"

    elif failed_logins >= 2:
        severity = "MEDIUM"

    else:
        severity = "LOW"

    # Detect potential brute-force attacks
    brute_force_ips = []

    for ip, attempts in failed_attempts_by_ip.items():
        if attempts >= 5:
            brute_force_ips.append(ip)

    return {
        "total_logs": total_logs,
        "failed_logins": failed_logins,
        "suspicious_ips": list(suspicious_ips),
        "severity": severity,
        "failed_attempts_by_ip": failed_attempts_by_ip,
        "brute_force_ips": brute_force_ips
    }
