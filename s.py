import smtplib
from email.message import EmailMessage
import time

SMTP_SERVER = 'smtp.bassemtozgun.com'
SMTP_PORT = 587
USERNAME = 'bassemtozx'  
PASSWORD = 'Aa@100500Aa@100200'

emailto = input("Enter email : ")

msg = EmailMessage()
msg['Subject'] = 'bassemtoz'
msg['From'] = 'Bassemtoz <mas@suddenlink.net>'
msg['To'] = emailto
msg.set_content('Bassemtoz Mane')

try:
    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT, timeout=10) as server:
        server.ehlo()
        server.starttls()
        server.login(USERNAME, PASSWORD)

        for i in range(100):
            server.send_message(msg)
            print(f"Message {i+1} Sent ✅")
            time.sleep(0.5)  # تأخير نصف ثانية بين كل رسالة لتقليل احتمال الحظر
except Exception as e:
    print(f"❌ Failed to send message: {e}")
