from flask import Flask, render_template, request, jsonify
import base64
import cv2
import numpy as np
from sign_language_detector import process_frame

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/translate')
def translate():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/submit-contact', methods=['POST'])
def submit_contact():
    try:
        data = request.get_json()
        
        # Here you would typically:
        # 1. Validate the data
        # 2. Store in database
        # 3. Send email notification
        # 4. Process the contact form
        
        # For now, we'll just print the data and return success
        print("Contact Form Submission:")
        print(f"Name: {data.get('name')}")
        print(f"Email: {data.get('email')}")
        print(f"Subject: {data.get('subject')}")
        print(f"Message: {data.get('message')}")
        
        return jsonify({"success": True, "message": "Message sent successfully"})
    except Exception as e:
        print(f"Error processing contact form: {str(e)}")
        return jsonify({"success": False, "message": "Error processing message"}), 500

@app.route('/detect', methods=['POST'])
def detect_sign():
    try:
        # Get the image data from the request
        data = request.json
        image_data = data['image'].split(',')[1]
        image_bytes = base64.b64decode(image_data)
        
        # Convert to numpy array
        nparr = np.frombuffer(image_bytes, np.uint8)
        frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        # Process the frame using the sign language detector
        translation = process_frame(frame)
        
        return jsonify({'translation': translation})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
