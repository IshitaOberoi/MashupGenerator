# Mashup Generator Assignment  

**Roll Number:** 102317272  
**Program:** Mashup Generator (Python)  

---

## Project Description  

This project implements a **command-line tool** and a **web service** to create a *mashup* of audio from YouTube videos.  
It downloads multiple videos of a specified singer, extracts the audio, trims them to a specific duration, and merges them into a single MP3 file.

---

## Methodology  

The assignment is solved in **two parts**:

---

## Part 1: CLI Script (`102317272.py`)  

**Input:**  
The script accepts command-line arguments: **Singer Name, Number of Videos, Duration, Output Filename**

**Search:**  
Uses **youtube-search-python** to find video URLs for the given singer.

**Download:**  
Uses **yt-dlp** to download the audio streams from YouTube.

**Processing:**  
- Iterates through downloaded files using **moviepy**  
- Trims each audio file to the specified duration (e.g., 20 seconds)  
- Concatenates all clips into a single audio track  

**Output:**  
Exports the final merged mashup as an **MP3 file**

---

## Part 2: Web Service (`app.py`)  

**Framework:**  
Uses **Flask** to create a web interface.

**User Interface:**  
An HTML form (`templates/index.html`) allows users to input: **Singer, Number of Videos, Duration, Email**

**Backend Logic:**  
Reuses the mashup generation logic from Part 1 to generate the mashup on the server.

**Email Delivery:**  
- The generated MP3 is compressed into a ZIP file  
- Uses Python **smtplib** to email the ZIP file to the user's provided email address  

---

## How to Run  

### Install Prerequisites  

```bash
pip install yt-dlp moviepy youtube-search-python flask
```

Ensure **FFmpeg** is installed and added to PATH.

---

### Run CLI Script  

```bash
python 102317272.py "Singer Name" 10 20 output.mp3
```

**Example:**

```bash
python 102317272.py "Sharry Maan" 20 30 mashup.mp3
```

---

### Run Web App  

```bash
python app.py
```

Open in browser:  
http://127.0.0.1:5000/

---

## 📚 Libraries Used  

- **yt-dlp** → Downloading YouTube content  
- **moviepy** → Audio processing (cutting & merging)  
- **youtube-search-python** → Searching YouTube videos  
- **flask** → Web server  
- **smtplib** → Sending emails  
- **ffmpeg** → Audio conversion backend  

---
