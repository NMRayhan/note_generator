from google import genai
from google.genai import types
from dotenv import load_dotenv
import os
import io
from gtts import gTTS

# load Environment variable
load_dotenv()

myApiKey = os.getenv("GEMINI_API_KEY")

# initializing Client
client = genai.Client(api_key=myApiKey)

# note Generator
def note_generator(images):
    prompt = "Summarize the picture in note format at max 100 word, Make sure to add necessary markdown to differnatiate different section"

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images, prompt]
    )

    return response.text


def audio_transcription(text):
    speech = gTTS(text, lang='bn', slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer


def quiz_generator(images, difficulty):
    prompt = f"Generate 3 quiz base on this {difficulty}. make sure to add markdown. Add correct answer too, after the quiz"
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images, prompt]
    )

    return response.text
