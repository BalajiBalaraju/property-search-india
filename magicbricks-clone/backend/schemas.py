from pydantic import BaseModel

class PropertyBase(BaseModel):
    title: str
    city: str
    property_type: str
    listing_type: str
    price: float
    bedrooms: int
    image_url: str
    description: str

class Property(PropertyBase):
    id: int

    class Config:
        from_attributes = True
