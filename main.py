from fastapi import FastAPI, UploadFile, File
import librosa
import numpy as np

app = FastAPI()

@app.post("/analyze")
async def analyze_audio(file: UploadFile = File(...)):
    # ऑडिओ फाईल तात्पुरती सेव्ह करा आणि लोड करा
    with open("temp_audio.mp3", "wb") as buffer:
        buffer.write(await file.read())
    
    y, sr = librosa.load("temp_audio.mp3")
    
    # BPM डिटेक्शन
    tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
    
    return {"bpm": int(tempo), "status": "success"}