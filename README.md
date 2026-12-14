# Multimodal Language Translator

A Flask-based application that brings together text translation, speech transcription, text-to-speech, and image OCR in one interface.

## Features

- **Text translation** — translate user-entered text into a selected language.
- **Speech workflow** — upload an audio file, transcribe it with SpeechRecognition, translate the transcript, and generate translated speech.
- **Image OCR** — extract text from an uploaded image with Tesseract OCR, then translate the extracted text.
- **Web interface** — use the workflows through the Flask application.

## Tech stack

| Area | Technology |
|---|---|
| Backend | Python, Flask |
| Translation | googletrans |
| Speech output | gTTS |
| Speech input | SpeechRecognition |
| Audio conversion | pydub, FFmpeg |
| Image OCR | Tesseract, pytesseract, Pillow |
| Containerization | Docker, Docker Compose |
| WSGI server | Gunicorn |

## Run with Docker

**Prerequisites:** Docker Engine and the Docker Compose plugin.

From the repository root:

```bash
docker compose up --build
```

Open [http://localhost:5000](http://localhost:5000).

To stop the application:

```bash
docker compose down
```

Uploaded/generated files are stored in the named Docker volume `translator_uploads`.

## Run locally

**Prerequisites:** Python 3.10+, FFmpeg, and Tesseract OCR installed on your machine.

1. Clone the repository:

   ```bash
   git clone https://github.com/Yashu-yadav-27/Multi_language_translator.git
   cd Multi_language_translator
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   # Windows PowerShell
   .venv\Scripts\Activate.ps1
   # macOS / Linux
   source .venv/bin/activate
   ```

3. Install dependencies and start the app:

   ```bash
   pip install -r requirements.txt
   python MultiModel_Language_Translator/app.py
   ```

4. Visit [http://127.0.0.1:5000](http://127.0.0.1:5000).

## Project structure

```text
.
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── .dockerignore
├── .github/
│   └── workflows/
│       └── ci.yml
├── MultiModel_Language_Translator/
│   ├── app.py
│   ├── static/
│   └── templates/
└── Output/
```

## Notes and limitations

- Translation and speech recognition use external services/libraries; network access may be required.
- The `googletrans` package is an unofficial client and may be affected by changes to the underlying service.
- Speech-to-text accuracy depends on audio quality, language support, and the recognition service.
- This repository currently uses a simple Flask application structure. Before production use, add upload size limits, input validation, safer generated-file handling, authentication if needed, and application-level tests.
- The GitHub Actions workflow currently performs a Python syntax/bytecode compilation check; it is not a full integration test.

## Future improvements

- Add automated unit and integration tests.
- Add request validation and secure file handling.
- Add structured logging and a health endpoint.
- Pin and periodically review dependency versions.
- Add a production deployment guide.
