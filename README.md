# Audio Summarizer in Python

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.1.3-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE.md)

A Python and Flask web application that extracts audio from **YouTube/video URLs, uploaded media files, or live microphone input**, removes background noise, transcribes speech to text, and generates concise text summaries—supporting both an offline/local pipeline (`without/`) and **AssemblyAI** integration (`AssemblyAI API/`).

---

## Processing Pipeline

```mermaid
flowchart LR
    IN["Input Source<br/>(YouTube URL / Audio-Video Upload / Microphone)"] --> EXT["Audio Extraction<br/>(MoviePy / FFmpeg)"]
    EXT --> DENOISE["Noise Reduction<br/>(noisereduce + librosa)"]
    DENOISE --> STT["Speech-to-Text<br/>(SpeechRecognition / PocketSphinx / AssemblyAI)"]
    STT --> SUM["BERT Extractive Summarization<br/>(bert-extractive-summarizer)"]
    SUM --> OUT["Web UI Summary Output"]
```

---

## Repository Structure

| Path | Contents |
| :--- | :--- |
| **`without/`** | Main Flask web app (`app_final2.py`, `app_final.py`, `app.py`), HTML/CSS templates (`templates/`), noise removal & Telugu/English speech scripts |
| **`AssemblyAI API/`** | AssemblyAI SDK & API scripts (`AssemblyAI_SDK.py`, `AssemblyAI_lib.py`, `vedio_audio.py`) |
| **`test/`** | Standalone test scripts (`basic_without.py`, `static_input.py`, `youtube_VL_summar.py`) |
| **`.github/workflows/`** | CodeQL static security analysis workflow (`codeql.yml`) |
| **`requirements.txt`** | Python package dependencies |

---

## Getting Started

### 1. Prerequisites
- Python 3.9+
- **FFmpeg** installed and available on your system `PATH`

### 2. Clone & install dependencies

```bash
git clone https://github.com/sivamaniPITTALA/audio-summarizer-python.git
cd audio-summarizer-python
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Run the Flask web app

```bash
cd without
python app_final2.py
```

Open `http://127.0.0.1:5000` in your browser to summarize a video URL, uploaded audio/video file, or microphone recording.

---

## License

Licensed under the [MIT License](./LICENSE.md).
