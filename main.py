from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
import requests
import base64

app = FastAPI()

# Allow your app to talk to this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Replace this with your OpenAI API key
OPENAI_API_KEY = "YOUR_OPENAI_API_KEY"

@app.post("/analyze")
async def analyze_food(
    file: UploadFile = File(None),
    food_name: str = Form(None)
):
    # Check input
    if file:
        contents = await file.read()
        image_base64 = base64.b64encode(contents).decode("utf-8")
        prompt = "Identify this food and estimate protein in grams."
    elif food_name:
        prompt = f"Estimate protein in grams for this food: {food_name}"
    else:
        return {"error": "No input provided"}
    
    # Call OpenAI
    response = requests.post(
        "https://api.openai.com/v1/completions",
        headers={"Authorization": f"Bearer {OPENAI_API_KEY}"},
        json={
            "model": "text-davinci-003",
            "prompt": prompt,
            "max_tokens": 50
        }
    )
    
    data = response.json()
    result_text = data["choices"][0]["text"].strip()
    
    return {"result": result_text}
