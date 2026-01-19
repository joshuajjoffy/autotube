# AutoTube: AI-Driven YouTube Automation Engine 🚀

**AutoTube** is an end-to-end automated content pipeline that autonomously scouts trending topics, generates scripts using LLMs, synthesizes voiceovers, and compiles dynamic videos using stock footage.

Deployed as a containerized service, this engine is capable of producing and rendering short-form video content without human intervention.

## 🏗 Architecture

The pipeline consists of 5 modular stages:
1.  **Trend Scouting:** Scrapes Google Trends for real-time viral topics (`pytrends`).
2.  **Script Generation:** Uses Google Gemini (GenAI) to write engaging, fact-based scripts.
3.  **Voice Synthesis:** Converts text to speech using Google TTS (`gTTS`).
4.  **Asset Acquisition:** Fetches relevant stock footage via the Pexels API.
5.  **Video Rendering:** Stitches audio and visuals into a final `.mp4` using `MoviePy` & `FFmpeg`.

## 🛠 Tech Stack

* **Language:** Python 3.11
* **Containerization:** Docker
* **Core Libraries:**
    * `google-genai` (LLM Scripting)
    * `moviepy` (Video Editing Engine)
    * `gTTS` (Text-to-Speech)
    * `pytrends` (Data Scraping)

---

## 🚀 Quick Start (Docker)

The easiest way to run AutoTube is using Docker. No local Python installation is required.

### 1. Build the Image
```bash
docker build -t autotube-app .
