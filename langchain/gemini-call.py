from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
load_dotenv() #load environment variables from .env file
model = init_chat_model (
    "gemini-3.5-flash",
    model_provider="google-genai"
)
response = model.invoke("what is AI in two lines?")
print(response)
print(response.content[0]["text"]) 
print(response.content[0]["type"])