from flask import Flask, request
import requests
import os

app = Flask(__name__)

# Get credentials from environment variables
BOT_TOKEN = os.environ.get('BOT_TOKEN')
CHAT_ID = os.environ.get('CHAT_ID')

@app.route('/')
def home():
    return 'TradingView Telegram Alert Service is running!', 200

@app.route('/webhook', methods=['POST'])
def webhook():
    try:
        # Get the alert message from TradingView
        message = request.data.decode('utf-8')
        
        if not message:
            message = request.get_json().get('message', 'Alert triggered!')
        
        # Send to Telegram
        telegram_url = f'https://api.telegram.org/bot{BOT_TOKEN}/sendMessage'
        payload = {
            'chat_id': CHAT_ID,
            'text': message,
            'parse_mode': 'HTML'
        }
        
        response = requests.post(telegram_url, json=payload)
        
        if response.status_code == 200:
            return 'Alert sent successfully!', 200
        else:
            return f'Telegram API error: {response.text}', 500
            
    except Exception as e:
        print(f"Error: {str(e)}")
        return f'Error: {str(e)}', 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)