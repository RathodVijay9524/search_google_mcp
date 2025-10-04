"""
Communication Tools Module
Provides email, SMS, and WhatsApp messaging capabilities
"""

import json
import os
from typing import Dict, Any
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


# Configuration - Load from environment variables (SECURE)
GMAIL_USERNAME = os.getenv("GMAIL_USERNAME", "")
GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD", "")

TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID", "")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN", "")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER", "")
TWILIO_WHATSAPP_NUMBER = os.getenv("TWILIO_WHATSAPP_NUMBER", "")


def send_email_gmail(to_email: str, subject: str, body: str, body_type: str = "plain") -> Dict[str, Any]:
    """
    Send email using Gmail SMTP
    
    Args:
        to_email: Recipient email address
        subject: Email subject
        body: Email body content
        body_type: "plain" or "html"
    
    Returns:
        Dictionary with send status
    """
    try:
        # Create message
        message = MIMEMultipart()
        message["From"] = GMAIL_USERNAME
        message["To"] = to_email
        message["Subject"] = subject
        
        # Attach body
        message.attach(MIMEText(body, body_type))
        
        # Connect to Gmail SMTP server
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        
        # Login
        server.login(GMAIL_USERNAME, GMAIL_APP_PASSWORD)
        
        # Send email
        text = message.as_string()
        server.sendmail(GMAIL_USERNAME, to_email, text)
        
        # Close connection
        server.quit()
        
        return {
            "status": "success",
            "method": "gmail_smtp",
            "from": GMAIL_USERNAME,
            "to": to_email,
            "subject": subject,
            "body_type": body_type,
            "message": f"Email sent successfully to {to_email}"
        }
        
    except smtplib.SMTPAuthenticationError:
        return {
            "status": "error",
            "error": "Authentication failed",
            "message": "Check Gmail username and app password. Make sure 2-factor auth is enabled and you're using an app password."
        }
    except smtplib.SMTPException as e:
        return {
            "status": "error",
            "error": "SMTP error",
            "message": f"Email sending failed: {str(e)}"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "message": f"Failed to send email: {str(e)}"
        }


def send_sms_twilio(to_phone: str, message: str) -> Dict[str, Any]:
    """
    Send SMS using Twilio
    
    Args:
        to_phone: Recipient phone number (format: +1234567890)
        message: SMS message text
    
    Returns:
        Dictionary with send status
    """
    try:
        from twilio.rest import Client
        
        # Create Twilio client
        client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
        
        # Send SMS
        sms = client.messages.create(
            body=message,
            from_=TWILIO_PHONE_NUMBER,
            to=to_phone
        )
        
        return {
            "status": "success",
            "method": "twilio_sms",
            "from": TWILIO_PHONE_NUMBER,
            "to": to_phone,
            "message_sid": sms.sid,
            "message_status": sms.status,
            "message": f"SMS sent successfully to {to_phone}"
        }
        
    except ImportError:
        return {
            "status": "error",
            "error": "Twilio not installed",
            "message": "Install with: pip install twilio"
        }
    except Exception as e:
        error_msg = str(e)
        return {
            "status": "error",
            "error": error_msg,
            "message": f"SMS sending failed: {error_msg}",
            "hint": "Check Twilio credentials and phone number format (+1234567890)"
        }


def send_whatsapp_twilio(to_phone: str, message: str) -> Dict[str, Any]:
    """
    Send WhatsApp message using Twilio
    
    Args:
        to_phone: Recipient WhatsApp number (format: +1234567890)
        message: WhatsApp message text
    
    Returns:
        Dictionary with send status
    """
    try:
        from twilio.rest import Client
        
        # Create Twilio client
        client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
        
        # Format WhatsApp numbers
        from_whatsapp = f"whatsapp:{TWILIO_PHONE_NUMBER}"
        to_whatsapp = f"whatsapp:{to_phone}"
        
        # Send WhatsApp message
        whatsapp_msg = client.messages.create(
            body=message,
            from_=from_whatsapp,
            to=to_whatsapp
        )
        
        return {
            "status": "success",
            "method": "twilio_whatsapp",
            "from": from_whatsapp,
            "to": to_whatsapp,
            "message_sid": whatsapp_msg.sid,
            "message_status": whatsapp_msg.status,
            "message": f"WhatsApp message sent successfully to {to_phone}"
        }
        
    except ImportError:
        return {
            "status": "error",
            "error": "Twilio not installed",
            "message": "Install with: pip install twilio"
        }
    except Exception as e:
        error_msg = str(e)
        return {
            "status": "error",
            "error": error_msg,
            "message": f"WhatsApp sending failed: {error_msg}",
            "hint": "Make sure recipient has connected their WhatsApp to Twilio sandbox first"
        }


def send_bulk_notifications(recipients: list, message: str, method: str = "email") -> Dict[str, Any]:
    """
    Send bulk notifications via email, SMS, or WhatsApp
    
    Args:
        recipients: List of recipient addresses/phone numbers
        message: Message to send
        method: "email", "sms", or "whatsapp"
    
    Returns:
        Dictionary with bulk send results
    """
    results = []
    successful = 0
    failed = 0
    
    for recipient in recipients[:50]:  # Limit to 50 to avoid abuse
        if method == "email":
            result = send_email_gmail(recipient, "Notification", message, "plain")
        elif method == "sms":
            result = send_sms_twilio(recipient, message)
        elif method == "whatsapp":
            result = send_whatsapp_twilio(recipient, message)
        else:
            result = {"status": "error", "error": "Invalid method"}
        
        results.append({
            "recipient": recipient,
            "status": result.get("status"),
            "message": result.get("message", result.get("error"))
        })
        
        if result.get("status") == "success":
            successful += 1
        else:
            failed += 1
    
    return {
        "status": "success",
        "method": method,
        "total": len(results),
        "successful": successful,
        "failed": failed,
        "results": results
    }


# JSON wrapper functions for MCP tools

def send_email_json(to_email: str, subject: str, body: str, body_type: str = "plain") -> str:
    """
    Send email - JSON output
    
    Args:
        to_email: Recipient email
        subject: Email subject
        body: Email body
        body_type: "plain" or "html"
    
    Returns:
        JSON string with result
    """
    result = send_email_gmail(to_email, subject, body, body_type)
    return json.dumps(result, indent=2)


def send_sms_json(to_phone: str, message: str) -> str:
    """
    Send SMS - JSON output
    
    Args:
        to_phone: Phone number (+1234567890)
        message: SMS text
    
    Returns:
        JSON string with result
    """
    result = send_sms_twilio(to_phone, message)
    return json.dumps(result, indent=2)


def send_whatsapp_json(to_phone: str, message: str) -> str:
    """
    Send WhatsApp message - JSON output
    
    Args:
        to_phone: WhatsApp number (+1234567890)
        message: Message text
    
    Returns:
        JSON string with result
    """
    result = send_whatsapp_twilio(to_phone, message)
    return json.dumps(result, indent=2)


def send_bulk_json(recipients_json: str, message: str, method: str = "email") -> str:
    """
    Send bulk notifications - JSON output
    
    Args:
        recipients_json: JSON array of recipients
        message: Message to send
        method: "email", "sms", or "whatsapp"
    
    Returns:
        JSON string with results
    """
    try:
        import json as json_lib
        recipients = json_lib.loads(recipients_json)
        result = send_bulk_notifications(recipients, message, method)
        return json.dumps(result, indent=2)
    except json_lib.JSONDecodeError:
        return json.dumps({
            "status": "error",
            "error": "Invalid JSON format for recipients"
        }, indent=2)


def get_communication_config() -> str:
    """
    Get current communication configuration status
    
    Returns:
        JSON string with config status
    """
    config = {
        "status": "success",
        "gmail": {
            "configured": bool(GMAIL_USERNAME and GMAIL_APP_PASSWORD),
            "username": GMAIL_USERNAME if GMAIL_USERNAME else "Not configured",
            "smtp_server": "smtp.gmail.com:587"
        },
        "twilio": {
            "configured": bool(TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN),
            "account_sid": TWILIO_ACCOUNT_SID[:10] + "..." if TWILIO_ACCOUNT_SID else "Not configured",
            "phone_number": TWILIO_PHONE_NUMBER if TWILIO_PHONE_NUMBER else "Not configured",
            "whatsapp_enabled": bool(TWILIO_WHATSAPP_NUMBER)
        },
        "supported_methods": ["email", "sms", "whatsapp"],
        "message": "Communication tools ready"
    }
    
    return json.dumps(config, indent=2)
