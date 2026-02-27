import smtplib
from email.mime.text import MIMEText
from groq import Groq

class EmailAssistant:
    def __init__(self, api_key, smtp_user, smtp_pass):
        self.client = Groq(api_key=api_key)
        self.smtp_user = smtp_user
        self.smtp_pass = smtp_pass
        self.smtp_server = "smtp.gmail.com"
        self.smtp_port = 587

    def generate_email(self, prompt, history):
        """Generates email content using Groq Llama-3"""
        messages = [
            {"role": "system", "content": "You are a professional assistant. Generate ONLY the email body.  subject lines, no chatter."},
            *history,
            {"role": "user", "content": prompt}
        ]
        
      # Inside your generate_email function
        completion = self.client.chat.completions.create(
        model="llama-3.1-8b-instant",  # Updated model name
        messages=messages,
        temperature=0.7
)
        
        return completion.choices[0].message.content

    def send_mail(self, to_email, subject, body):
        """Handles the SMTP handshake and delivery"""
        try:
            msg = MIMEText(body)
            msg['Subject'] = subject
            msg['From'] = self.smtp_user
            msg['To'] = to_email

            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()  # Upgrade to secure connection
                server.login(self.smtp_user, self.smtp_pass)
                server.sendmail(self.smtp_user, to_email, msg.as_string())
            return True, "Success"
        except Exception as e:
            return False, str(e)