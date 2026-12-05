from google.adk.agents import LlmAgent
from pydantic import BaseModel, Field

class ProductInfo(BaseModel):
    product_name: str = Field(description="The name of the product")
    price: float = Field(description="The price of the product in USD")
    storage: str = Field(description="The storage capacity of the product")

root_agent = LlmAgent(
    model='gemini-3.5-flash-lite',
    name='product_agent',
    description='Extract product information and enforces a strict JSON schema for the output',
    instruction="""Extract product infomation and respond with JSON. 
    Format: {"product_name": "name", "price": 999.99, "storage": "128GB"}""",
    output_schema=ProductInfo,
    output_key="found_product",
)
