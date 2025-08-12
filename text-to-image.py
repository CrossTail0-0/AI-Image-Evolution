import os
from huggingface_hub import InferenceClient
from dotenv import load_dotenv


client = InferenceClient(
    provider="hf-inference",
    api_key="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",
)
# output is a PIL.Image object
image = client.text_to_image(
    "Astronaut riding a horse",
    model="stabilityai/stable-diffusion-xl-base-1.0",
)
# black-forest-labs/FLUX.1-schnell

image.save('img2.png')