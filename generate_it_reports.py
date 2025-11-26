import os, random, textwrap, csv
from fpdf import FPDF
from faker import Faker

fake = Faker()
os.makedirs("reports_pdf", exist_ok=True)

NUM_REPORTS = 650  # keep small for quick test, change to 650 later

def wrap(txt, width=90):
    return "\n".join(textwrap.wrap(txt, width))

def safe_text(s):
    return s.encode("latin-1", "replace").decode("latin-1")

def make_report(project, month):
    overview = (
        f"{month} focused on integrating new modules and refining "
        f"the {project.lower()} architecture. "
        f"The team validated data flow between backend micro-services, "
        f"frontend dashboards, and cloud storage APIs. "
        f"Load testing and security audits were central activities."
    )

    developer = (
        f"Developers implemented asynchronous event loops and caching layers "
        f"to reduce response latency. Unit-test coverage reached "
        f"{random.randint(85,95)}%. They containerized the services using Docker "
        f"and deployed them on AWS ECS. Key challenges included dependency "
        f"version conflicts and queue overflow during high concurrency tests."
    )

    manager = (
        f"The PMO tracked sprint velocity and managed cross-team dependencies. "
        f"Resource utilization stayed within budget, while overtime rose slightly "
        f"due to extended QA cycles. The manager emphasized automation and risk "
        f"mitigation for data drift and model accuracy degradation."
    )

    summary_dev = (
        f"From the developer’s perspective, {project} made significant technical "
        f"advances this month. Optimized event loops, improved caching, and "
        f"expanded test coverage resulted in a faster, more stable release. "
        f"Performance bottlenecks under concurrent users were resolved through "
        f"refactored APIs and improved container orchestration. "
        f"CI/CD reliability reached enterprise standards."
    )

    summary_mgr = (
        f"For management, {project} progressed on schedule with clear milestones. "
        f"Budget variance remained below 3%, and sprint deliverables aligned with "
        f"client KPIs. The team handled operational risks effectively while "
        f"maintaining morale through weekly sync meetings. "
        f"The manager’s focus turned to preparing for pilot deployment and "
        f"establishing post-launch monitoring protocols."
    )

    summary_overall = (
        f"Overall, the {project} initiative demonstrated technical maturity "
        f"and organizational cohesion. Backend latency dropped by "
        f"{round(random.uniform(0.6,0.9),2)}s on average, model accuracy "
        f"stabilized near {round(random.uniform(88,91),1)}%, and internal "
        f"user satisfaction averaged {round(random.uniform(4.1,4.6),1)}/5. "
        f"Key priorities for next month include retraining with fresh data, "
        f"enhancing multilingual support, and scaling infrastructure for "
        f"higher traffic."
    )

    report_text = f"""
    Project Report - {month} 2025
    Project Title: {project}
    Prepared by: Project Management Office (PMO)

    Project Overview
    {wrap(overview)}

    Developer Section
    {wrap(developer)}

    Managerial Section
    {wrap(manager)}

    Overall Summary
    {wrap(summary_overall)}
    """

    return report_text.strip(), summary_dev, summary_mgr, summary_overall


projects = [
    "AI-Based Ticket Classification System",
    "Cloud-Native Data Ingestion Pipeline",
    "Customer Sentiment Analytics Dashboard",
    "Fraud Detection API",
    "Intelligent Chatbot Platform",
    "IoT Device Monitoring Service",
    "Log-Analysis Automation Tool",
    "Predictive Maintenance Model",
    "Recommendation Engine Revamp",
    "Workflow Automation Portal",
]

months = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

csv_rows = []

for i in range(NUM_REPORTS):
    project = random.choice(projects)
    month = random.choice(months)
    report_text, sum_dev, sum_mgr, sum_overall = make_report(project, month)

    print(f"Generating {i+1}/{NUM_REPORTS}: {project} - {month}")

    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_font("Helvetica", size=12)
    pdf.multi_cell(0, 10, text=safe_text(report_text))
    pdf.output(f"reports_pdf/{project.replace(' ', '')}_{i+1}.pdf")

    csv_rows.extend([
        {"project": project, "month": month, "role": "developer", "text": report_text, "summary": sum_dev},
        {"project": project, "month": month, "role": "manager", "text": report_text, "summary": sum_mgr},
        {"project": project, "month": month, "role": "overall", "text": report_text, "summary": sum_overall},
    ])

with open("role_based_reports.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["project", "month", "role", "text", "summary"])
    writer.writeheader()
    writer.writerows(csv_rows)

print(f"✅ Generated {NUM_REPORTS} PDF reports and role_based_reports.csv successfully!")
