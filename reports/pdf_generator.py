from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime
import os


def generate_pdf_report(results):

    os.makedirs("reports", exist_ok=True)

    filename = "reports/security_report.pdf"

    pdf = canvas.Canvas(filename, pagesize=A4)

    pdf.setTitle("CyberShield Security Report")

    pdf.setFont("Helvetica-Bold", 24)
    pdf.drawString(50, 790, "CyberShield")

    pdf.setFont("Helvetica", 14)
    pdf.drawString(50, 765, "Security Threat Analysis Report")

    pdf.setFont("Helvetica", 10)
    pdf.drawString(
        50, 740,
        datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    )

    pdf.line(50, 725, 545, 725)

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(50, 690, "Security Analysis Summary")

    pdf.setFont("Helvetica", 12)

    pdf.drawString(
        50, 655,
        f"Total Logs: {results['total_logs']}"
    )

    pdf.drawString(
        50, 625,
        f"Failed Login Attempts: {results['failed_logins']}"
    )

    pdf.drawString(
        50, 595,
        f"Suspicious IPs: {len(results['suspicious_ips'])}"
    )

    pdf.drawString(
        50, 565,
        f"Threat Severity: {results['severity']}"
    )

    pdf.line(50, 540, 545, 540)

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(50, 510, "Detected Suspicious IPs")

    pdf.setFont("Helvetica", 12)

    y = 480

    for ip in results["suspicious_ips"]:

        if y < 70:
            pdf.showPage()
            pdf.setFont("Helvetica", 12)
            y = 790

        pdf.drawString(50, y, ip)
        y -= 25
    # Potential Brute-Force Attack Details
    pdf.showPage()

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(50, 790, "Brute-Force Attack Analysis")

    pdf.setFont("Helvetica", 12)

    y = 750

    if results["brute_force_ips"]:
        for ip in results["brute_force_ips"]:
            if y < 80:
                pdf.showPage()
                pdf.setFont("Helvetica", 12)
                y = 790

            attempts = results["failed_attempts_by_ip"][ip]

            pdf.drawString(50, y, f"Suspicious IP: {ip}")
            pdf.drawString(50, y - 25, f"Failed Attempts: {attempts}")
            pdf.drawString(50, y - 50, "Potential Brute-Force Attack")
            y -= 90
    else:
        pdf.drawString(50, y, "No potential brute-force attacks detected.")
            # Security Recommendations
    pdf.showPage()

    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(50, 790, "Security Recommendations")

    pdf.setFont("Helvetica", 12)

    recommendations = [
        "1. Investigate flagged IP addresses.",
        "2. Enable multi-factor authentication (MFA).",
        "3. Implement login rate limiting.",
        "4. Monitor authentication logs regularly.",
        "5. Review account lockout policies.",
        "6. Keep systems and software updated.",
        "7. Use strong and unique passwords."
    ]

    y = 740

    for recommendation in recommendations:
        pdf.drawString(50, y, recommendation)
        y -= 35
    pdf.save()

    return filename