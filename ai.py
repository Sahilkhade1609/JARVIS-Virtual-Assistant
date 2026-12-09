
from google import genai
from google.genai import types

def AI(command):
    client = genai.Client(api_key="")

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=command,
        config=types.GenerateContentConfig(
            system_instruction=(
                "You are a virtual assistant like Jarvis. "
                "You can perform general tasks like Alexa and Google."
                "you ahve to give not too big answers just 3-4 line answer until it is said by user to tell long"
                "if any one ask about music tell them this is not install yet go on youtube"
            )
        )
    )

    return(response.text)
