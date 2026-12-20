import easyocr
from dotenv import load_dotenv
from google import genai
import os

def extract_text(image_path):
    extracted_text = ""
    reader = easyocr.Reader(['en'])
    # image_path = 'images/stackoverflow.png'
    text = reader.readtext(image_path)
    for t in text:
        # print(t) # gives bounding box which is location, text and the confidence score
        # print(t[1])
        extracted_text += t[1] + '\n'

    with open('extracted_text/output.txt', 'w', encoding= 'utf-8') as file: # For your reference
        file.write(extracted_text)
    return extracted_text

load_dotenv() 
apiKey = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key = apiKey)
if apiKey:
    print("Gemini client created successfully")
else:
    print("API key not found, Please check your .env file")


def  ask_gemini(extracted_text_from_image, question):
    prompt = f"""
    You are a debugging assistant
    Error from screenshot:
    {extracted_text_from_image}

    User question:
    {question}

    Explain the error in simple English and suggest a solution
    """

    response = client.models.generate_content (
        model = "gemini-3.5-flash-lite",
        contents= prompt
    )
    return response
