import cv2
import mediapipe as mp
import numpy as np
from datetime import datetime
import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types

# Initialize MediaPipe
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.5
)
mp_draw = mp.solutions.drawing_utils

# Configure Gemini AI
# The key comes from the environment or a local .env file, never from the code
load_dotenv()
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')
if not GOOGLE_API_KEY:
    sys.exit('Set GOOGLE_API_KEY first: copy .env.example to .env and add your Gemini key.')
client = genai.Client(api_key=GOOGLE_API_KEY)
GEMINI_MODEL = os.getenv('GEMINI_MODEL') or 'gemini-3.6-flash'

# Constants
PREDICTION_INTERVAL = 2  # seconds
COUNTDOWN_TIME = 1  # seconds

def resize_frame(frame, scale=1.0):
    """Resize frame for processing"""
    width = int(frame.shape[1] * scale)
    height = int(frame.shape[0] * scale)
    return cv2.resize(frame, (width, height))

def draw_hand_landmarks(frame, hand_landmarks):
    """Draw only hand landmarks without any text"""
    mp_draw.draw_landmarks(
        frame, 
        hand_landmarks, 
        mp_hands.HAND_CONNECTIONS,
        mp_draw.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=2)
    )

def process_frame(frame):
    """Process a single frame and return the sign language translation"""
    try:
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb_frame)
        
        if results.multi_hand_landmarks:
            # Draw landmarks on the frame
            for hand_landmarks in results.multi_hand_landmarks:
                draw_hand_landmarks(frame, hand_landmarks)
            
            # Encode the frame with landmarks
            _, buffer = cv2.imencode('.jpg', frame)
            image = types.Part.from_bytes(data=buffer.tobytes(), mime_type='image/jpeg')
            
            prompt = """Input an image showing a hand gesture. The AI should analyze the gesture, recognize its meaning based on pre-trained data, and output the corresponding word or phrase in English. Focus on high accuracy, proper context, and seamless interpretation of static or dynamic gestures. Output should be short and brief"""
            
            response = client.models.generate_content(model=GEMINI_MODEL, contents=[prompt, image])
            
            return response.text or "No sign recognised"
        
        return "No hand gestures detected"
        
    except Exception as e:
        print(f"Error processing frame: {str(e)}")
        return "Error processing gesture"

def main():
    # Try different camera indices
    for camera_index in [0, 1]:
        cap = cv2.VideoCapture(camera_index)
        if cap.isOpened():
            break
    
    if not cap.isOpened():
        print("Error: Could not open camera. Please check your camera connection.")
        sys.exit(1)

    # Set camera resolution to 1280x720
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    
    last_prediction_time = datetime.now()
    frame_count = 0
    countdown_start = None
    is_counting_down = False
    
    try:
        while True:
            success, frame = cap.read()
            if not success:
                print("Failed to capture frame. Retrying...")
                continue

            frame = resize_frame(frame, scale=1.0)
            frame_count += 1
            
            if frame_count % 2 == 0:
                translation = process_frame(frame)
                print(translation)
            
            cv2.imshow('Sign Language Detector', frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    except KeyboardInterrupt:
        print("\nStopping the program...")
    except Exception as e:
        print(f"An error occurred: {str(e)}")
    finally:
        cap.release()
        cv2.destroyAllWindows()
        hands.close()

if __name__ == "__main__":
    main()
