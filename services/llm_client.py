# import base64
# import mimetypes
# import os
#
# from dotenv import load_dotenv
# from langchain_core.messages import HumanMessage
# from langchain_openai import ChatOpenAI
#
#
# load_dotenv()
#
#
# OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
#
# if not OPENROUTER_API_KEY:
#     raise ValueError(
#         "OPENROUTER_API_KEY is not set in the .env file"
#     )
#
#
# llm = ChatOpenAI(
#     model="openrouter/free",
#     api_key=OPENROUTER_API_KEY,
#     base_url="https://openrouter.ai/api/v1",
#     temperature=0,
# )
#
#
# def ask_llm(prompt: str) -> str:
#     """
#     Send a text prompt to OpenRouter.
#     """
#
#     response = llm.invoke(prompt)
#
#     return response.content
#
#
# def analyze_image(
#     image_bytes: bytes,
#     prompt: str,
#     image_type: str = "image/jpeg",
# ) -> str:
#     """
#     Send an image and text prompt to a vision-capable
#     OpenRouter model.
#     """
#
#     image_base64 = base64.b64encode(image_bytes).decode("utf-8")
#
#     message = HumanMessage(
#         content=[
#             {
#                 "type": "text",
#                 "text": prompt,
#             },
#             {
#                 "type": "image_url",
#                 "image_url": {
#                     "url": f"data:{image_type};base64,{image_base64}"
#                 },
#             },
#         ]
#     )
#
#     response = llm.invoke([message])
#
#     return response.content


import base64
import os

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError(
        "GOOGLE_API_KEY is not set in the .env file"
    )


# Gemini LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=GOOGLE_API_KEY,
    temperature=0,
)


def ask_llm(prompt: str) -> str:
    """
    Send a text prompt to Gemini.
    """

    response = llm.invoke(prompt)

    return response.content


def analyze_image(
    image_bytes: bytes,
    prompt: str,
    image_type: str = "image/jpeg",
) -> str:
    """
    Send an image and text prompt to a vision-capable Gemini model.
    """

    image_base64 = base64.b64encode(image_bytes).decode("utf-8")

    message = HumanMessage(
        content=[
            {
                "type": "text",
                "text": prompt,
            },
            {
                "type": "image_url",
                "image_url": {
                    "url": f"data:{image_type};base64,{image_base64}"
                },
            },
        ]
    )

    response = llm.invoke([message])

    print("this is respose")
    print(response)
    print(type(response))

    return response.content[0]["text"]