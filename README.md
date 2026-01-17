ServiceNow Webhook Integration (Flask)

This project demonstrates a real-time ServiceNow Incident webhook integration
using Python Flask and ngrok.

🔧 Tech Stack
- Python
- Flask
- ServiceNow (Developer Instance)
- ngrok

🚀 How it Works
1. An Incident is created or updated in ServiceNow
2. A Business Rule triggers an Outbound REST Message
3. ServiceNow sends ticket data as JSON to a Flask webhook
4. The Flask app receives and prints the payload in real time

📦 Payload Example
```json
{
  "number": "INC0008111",
  "short_description": "Test incident",
  "state": "1",
  "priority": "5"
}
