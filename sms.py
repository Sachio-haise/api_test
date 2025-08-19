from twilio.rest import Client

# Your credentials
account_sid = "AC125ace9e8e3ce141287e642f4c51ee1d"
# account_sid = "SKbc128a74a621822aca0ef082361f1d62"
# auth_token = "w6Kj7fJhprztwy5bFVDyAFEXTPVx28z2"
auth_token = "18e88ceda6268a85a96853d861898409"
msg_service_sid = "MGd16e77736a10b4a36af553508ed1ba70"

# Create client
client = Client(account_sid, auth_token)

# Send message
message = client.messages.create(
    messaging_service_sid=msg_service_sid,
    to="+819012345678",   # <- Replace with receiver phone number (E.164 format, e.g., +819012345678 for Japan)
    body="Hello! This is a test message from Python."
)

print(f"Message sent! SID: {message.sid}")
