import os

from dotenv import load_dotenv
from huggingface_hub import InferenceClient


load_dotenv()

HF_API_KEY = os.getenv("HF_API_KEY")

if not HF_API_KEY:
    raise ValueError(
        "HF_API_KEY is not set in the .env file"
    )


MODEL = "black-forest-labs/FLUX.1-Kontext-dev"


client = InferenceClient(
    provider="auto",
    api_key=HF_API_KEY,
)


def generate_renovated_image(
    image_path: str,
    prompt: str,
    output_path: str = "renovated_house.png",
) -> str:
    """
    Generate a renovated version of the house image.
    """

    image = client.image_to_image(
        image_path,
        prompt=prompt,
        model=MODEL,
    )

    image.save(output_path)

    return output_path