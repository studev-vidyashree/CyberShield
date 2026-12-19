import os
from log_analyzer import analyze_logs

project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

log_file_path = os.path.join(
    project_folder, "samples", "demo_logs.txt"
)

results = analyze_logs(log_file_path)

print("\n===== CyberShield Log Analysis =====")
print("Total Logs:", results["total_logs"])
print("Failed Login Attempts:", results["failed_logins"])
print("Suspicious IP Addresses:", results["suspicious_ips"])
print("Threat Severity:", results["severity"])
print("Potential Brute-Force IPs:", results["brute_force_ips"])