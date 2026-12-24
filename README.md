<p align="center">
  <img src="docs/assets/banner.svg" alt="Sign Language Detector" width="100%">
</p>

<p align="center">
  <img alt="Python: OpenCV" src="https://img.shields.io/badge/Python-OpenCV-5C3EE8?logo=opencv&logoColor=white">
  <img alt="hands: MediaPipe" src="https://img.shields.io/badge/hands-MediaPipe-0097A7">
  <img alt="AI: Gemini Flash" src="https://img.shields.io/badge/AI-Gemini%20Flash-8E75B2?logo=googlegemini&logoColor=white">
  <img alt="web: Flask" src="https://img.shields.io/badge/web-Flask-000000?logo=flask&logoColor=white">
</p>

<p align="center"><b>Reads hand signs from a camera</b><br>
<i>MediaPipe finds the hand, Gemini interprets the sign, and the answer appears on screen.</i></p>

<p align="center">
  <a href="#quickstart"><b>Quickstart</b></a> |
  <a href="#pipeline"><b>Pipeline</b></a>
</p>

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## Pipeline

<p align="center"><img src="docs/assets/flow.svg" alt="Animated diagram of how Sign Language Detector works" width="100%"></p>

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## Quickstart

You need Python 3.9 to 3.12. The MediaPipe version used here does not support newer ones.

```bash
git clone https://github.com/patelhashilkumar/SignLanguage.git
cd SignLanguage
pip install -r requirements.txt
```

Get a Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey) and put it in a
`.env` file. Git ignores that file, so the key stays on your computer.

```bash
cp .env.example .env   # then add your key after GOOGLE_API_KEY=
```

| Mode | Command | Then |
|---|---|---|
| Desktop window | `python sign_language_detector.py` | press `q` to quit |
| Web app | `python app.py` | open **http://localhost:8080** |

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## Tips

* Use good lighting.
* Keep your whole hand in view.
* Hold each sign for a moment; the model is asked once every 2 seconds.

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## Repository

```text
sign_language_detector.py   hand tracking and Gemini call
app.py                      Flask site
templates/                  home · translate · about · contact
static/js/main.js           sends camera frames
```
