from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import os

load_dotenv()  # Load environment variables from .env file

api_key = os.getenv("OPENAI_API_KEY")  # Retrieve the API key from environment variables
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0, openai_api_key=api_key)  # Initialize the ChatOpenAI instance with the loaded API key

prompts = ["What is Generative AI in 25 words?", "What is Langchain in 50 words?", "What is the use of Langsmith in 75 words?"]  # List of prompts to send to the model

for prompt in prompts:
    print(f"Prompt: {prompt}")  # Print the current prompt
    response = llm.invoke(prompt)  # Invoke the model with the prompt
    print("Response from the model:")
    print(response.content)  # Print the response from the model



