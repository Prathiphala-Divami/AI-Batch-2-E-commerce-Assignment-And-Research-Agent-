from pydantic import BaseModel
from typing import List

class Product(BaseModel):
    id: str
    name: str
    price: float

class CartItem(BaseModel):
    product_id: str
    name: str
    quantity: int
    unit_price: float

    @property
    def total(self) -> float:
        return self.quantity * self.unit_price

class CartState(BaseModel):
    items: List[CartItem] = []

    @property
    def grand_total(self) -> float:
        return sum(i.total for i in self.items)

class ConversationTurn(BaseModel):
    speaker: str  # 'user' or 'agent'
    text: str

class AgentResponse(BaseModel):
    turns: List[ConversationTurn]
    cart: CartState
    state_snapshot: dict
