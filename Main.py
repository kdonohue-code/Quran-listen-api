from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/identify")
async def identify(file: UploadFile = File(...)):
    # Prototype: we are not recognizing yet.
    # We just confirm we received audio and return a demo "detected" result.
    data = await file.read()
    size_kb = round(len(data) / 1024, 1)

    return {
        "status": "ok",
        "received_kb": size_kb,
        "matches": [
            {
                "chapter": 1,
                "from_ayah": 1,
                "to_ayah": 7,
                "confidence": 0.8,
                "english_preview": "Al-Fatihah (The Opening) – a du’a for guidance..."
            }
        ]
    }
