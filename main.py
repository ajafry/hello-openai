import os
from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()

aoai_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
deployment_name = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
aoai_api_version = os.getenv("AZURE_OPENAI_API_VERSION")
aoai_api_key = os.getenv("AZURE_OPENAI_API_KEY")

client = AzureOpenAI(
  azure_endpoint=aoai_endpoint,
  api_key=aoai_api_key,
  api_version=aoai_api_version
)

response = client.chat.completions.create(
    model=deployment_name,
    messages=[
        {"role": "system", "content": "You are a helpful writing assistant"},
        {"role": "user", "content": "What are the names of the tennis grandslams and where are they played?"},
    ]
)

print(response.choices[0].message.content)