import smtplib
from email.mime.text import MIMEText
from typing import Iterable
from ..config import get_settings
from ..models import Paper, Subscriber


def _paper_matches_subscriber(paper: Paper, subscriber: Subscriber) -> bool:
    topic_match = not subscriber.topics or any(tag in (paper.tags or []) for tag in subscriber.topics)
    company_match = not subscriber.companies or paper.source in subscriber.companies
    return topic_match and company_match


def build_digest(subscriber: Subscriber, papers: Iterable[Paper]) -> str:
    lines = ["New AI research updates:", ""]
    for paper in papers:
        lines.append(f"- {paper.title}")
        lines.append(f"  Source: {paper.source}")
        lines.append(f"  URL: {paper.url}")
    return "\n".join(lines)


def send_email(to_email: str, subject: str, body: str) -> bool:
    settings = get_settings()
    if not settings.smtp_host or not settings.smtp_user or not settings.smtp_password:
        return False

    msg = MIMEText(body, "plain", "utf-8")
    msg["Subject"] = subject
    msg["From"] = settings.smtp_from_email
    msg["To"] = to_email

    with smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=20) as server:
        server.starttls()
        server.login(settings.smtp_user, settings.smtp_password)
        server.sendmail(settings.smtp_from_email, [to_email], msg.as_string())
    return True
