# Sign Language Detector

This program uses your computer's camera to detect and interpret sign language gestures in real-time using MediaPipe for hand tracking and Google's Gemini AI for sign language interpretation.

## Setup Instructions

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

2. Get a Google API key for Gemini:
   - Go to the Google Cloud Console
   - Create a new project or select an existing one
   - Enable the Gemini API
   - Create credentials (API key)
   - Replace 'your-api-key-here' in sign_language_detector.py with your actual API key

3. Run the program:
```bash
python sign_language_detector.py
```

## Usage

- The program will open your webcam and start tracking your hand movements
- Make sign language gestures in front of the camera
- The program will interpret the signs every 2 seconds and display the result on screen
- Press 'q' to quit the program

## Notes

- Ensure good lighting for better hand detection
- Position your hand clearly in front of the camera
- Make deliberate gestures and hold them for a moment
- The program has a 2-second delay between interpretations to avoid API rate limits
