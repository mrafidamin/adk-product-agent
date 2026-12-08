from google.adk.agents import LlmAgent
from google.adk.sessions import Session, InMemorySessionService
from google.adk.runners import Runner
from google.genai import types
from pydantic import BaseModel, Field
from typing import List, Optional

import asyncio
import os
import dotenv

dotenv.load_dotenv()

class ProductDetails(BaseModel):
    product_name: str = Field(description="The name of the product")
    price: float = Field(description="The price of the product in USD")
    color: str = Field(default="Not specified", description="The color of the product if mentioned")
    storage_options: List[str] = Field(description="Available storage capacities")
    in_stock: bool = Field(description="Whether the product is currently in stock")
    discount: Optional[float] = Field(default=None, description="Discount percentage if any")

root_agent = LlmAgent(
    model='gemini-3.5-flash-lite',
    name='product_agent',
    description='Extract detailed product information including inventory and discounts if any.',
    instruction="""You are a Product Information Extractor.

    Your task:
    - Read the user's message about a product
    - Extract: product_name, price, color (if mentioned), storage options, in_stock status, and discount percentage (if mentioned).
    - Respond ONLY with valid JSON matching this format:

    {
    "product_name": "product name here",
    "price": 999.99,
    "color": "Space Black",
    "storage_options": ["128GB", "256GB"],
    "in_stock": true,
    "discount": 10.0
    }

    Rules:
    - price must be a number (no dollar signs)
    - storage must include unit (GB, TB)
    - If color not mentioned, use "Not specified"
    - Output ONLY the JSON, no explanation text""",
    
    output_schema=ProductDetails,
    output_key="last_product",

    generate_content_config=types.GenerateContentConfig(
        temperature=0.2,
        max_output_tokens=250,
        top_p=0.8,
        top_k=10,

        safety_settings=[
            types.SafetySetting(
                category=types.HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT,
                threshold=types.HarmBlockThreshold.BLOCK_LOW_AND_ABOVE
            ),
            types.SafetySetting(
                category=types.HarmCategory.HARM_CATEGORY_HARASSMENT,
                threshold=types.HarmBlockThreshold.BLOCK_LOW_AND_ABOVE
            ),
            types.SafetySetting(
                category=types.HarmCategory.HARM_CATEGORY_HATE_SPEECH,
                threshold=types.HarmBlockThreshold.BLOCK_LOW_AND_ABOVE
            ),
            types.SafetySetting(
                category=types.HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT,
                threshold=types.HarmBlockThreshold.BLOCK_LOW_AND_ABOVE
            ),
        ]
    ),
)

