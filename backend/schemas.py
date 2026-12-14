from pydantic import BaseModel, Field

class Unit(BaseModel):
    name: str | None = Field()
    health: int | None = Field()
    cost: int | None = Field()
    name: str | None = Field()

