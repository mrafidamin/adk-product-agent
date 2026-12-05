from google.adk.agents import LlmAgent
from pydantic import BaseModel, Field
from typing import List, Optional

class ProductDetails(BaseModel):
    product_name: str = Field(description="The name of the product")
    price: float = Field(description="The price of the product in USD")
    storage_options: List[str] = Field(description="Available storage capacities")
    in_stock: bool = Field(description="Whether the product is currently in stock")
    discount: Optional[float] = Field(default=None, description="Discount percentage if any")

root_agent = LlmAgent(
    model='gemini-3.5-flash-lite',
    name='product_agent',
    description='Extract detailed product information including inventory and discounts if any.',
    instruction="""Extract compplete product infomation as JSON. 
    Include: name, price, storage_options (list), in_stock (boolean), and discount (if mentioned).""",
    output_schema=ProductDetails,
    output_key="found_product",
)
