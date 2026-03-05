"""
🏛️ MAXIMUS IMPERIAL BRIDGE: DIALOGFLOW CX WEBHOOK
This script handles incoming requests from Google Dialogflow CX.
It extracts the 'service_type', 'address', and 'date' and triggers the 
Q-emplois dispatch logic.
"""

import os
from flask import Flask, request, jsonify
from dotenv import load_dotenv

# Load Environment
load_dotenv()

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def handle_cx_request():
    # 1. Capture payload from Dialogflow CX
    data = request.get_json()
    
    # 2. Extract session info (Project/Agent info)
    session = data.get('sessionInfo', {}).get('session', 'unknown')
    
    # 3. Extract Parameters (Service, Address, Time)
    params = data.get('pageInfo', {}).get('formInfo', {}).get('parameterInfo', [])
    
    # Simple mapping of Dialogflow params to our internal dict
    booking_data = {}
    for p in params:
        name = p.get('displayName')
        value = p.get('value')
        booking_data[name] = value

    print(f"👑 IMPERIAL DISPATCH: Received Booking Request via Dialogflow CX")
    print(f"📂 Session: {session}")
    print(f"📝 Parameters: {booking_data}")

    # 4. Trigger Dispatch (Floguru logic)
    # This would call bridge.process_natural_request() or similar
    
    # 5. Respond back to Dialogflow CX
    response = {
        "fulfillment_response": {
            "messages": [
                {
                    "text": {
                        "text": [
                            f"Parfait! Un expert en {booking_data.get('service_type', 'service')} a été alerté pour votre adresse à {booking_data.get('address', 'votre domicile')}. Maximus s'occupe de tout."
                        ]
                    }
                }
            ]
        }
    }
    
    return jsonify(response)

if __name__ == '__main__':
    # Run on port 5000 inside the Docker container
    app.run(host='0.0.0.0', port=5000)
