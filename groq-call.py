from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
load_dotenv() #load environment variables from .env file
model = init_chat_model (
    "qwen/qwen3.8-27b",
    model_provider="groq"
)
response = model.invoke("Explain indian education system ")
print(response)
print(response.content)
