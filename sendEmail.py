import smtplib, ssl
import preferences as pref
import messageGeneration as mg
import messageLogging
import time
import main
import os

def sendEmail(username):
    userPreferences = pref.get_user_preferences(username)
    if userPreferences:
        user_email = userPreferences['email']
        
        port = os.getenv("SMTP_PORT")  
        smtp_server = os.getenv("STMP_SERVER")
        sender_email = os.getenv("SENDER_EMAIL")       
        receiver_email = user_email
        password = os.getenv("SENDER_PASSWORD")     
        message = mg.generateEmailMessage(username)

        context = ssl.create_default_context()
        with smtplib.SMTP_SSL(smtp_server, port, context=context) as server:
            server.login(sender_email, password)
            server.sendmail(sender_email, receiver_email, message)
        print("Email sent!")
        messageLogging.log_user_history(username, message, True)
        print("Returning to home page...")
        time.sleep(1.5)
        main.home_page(username)
    else: 
        print ("Please enter valid preferences first!")
        print ("Returning to homepage...")
        time.sleep(1.5)
        main.home_page(username)
        return
