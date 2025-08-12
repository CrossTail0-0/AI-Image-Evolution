import os
from huggingface_hub import login, whoami, InferenceClient
from transformers import pipeline, AutoProcessor, Qwen2_5_VLForConditionalGeneration
from langchain_huggingface import HuggingFacePipeline
from PIL import Image
from dotenv import load_dotenv


# load_dotenv()
# HF_TOKEN = os.getenv("HF_API_KEY")
# print(HF_TOKEN)

# def login_huggingface(token: str) -> None:
#     login(token=token)
#     #print(whoami())

def generate_prompt(image:Image, prompt_style: str) -> str:
    return "an astonault on a horse"

def generate_image(text: str) -> Image:
    client = InferenceClient(
        provider="hf-inference",
        api_key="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",
    )
    generated_image = client.text_to_image(
        text,
        model="black-forest-labs/FLUX.1-schnell",
    )
    return generated_image


