from __future__ import annotations
from typing import Dict, List
from .models import Product, CartItem, CartState, ConversationTurn

# Simple global in-memory state (single user for demo)
PRODUCTS: Dict[str, Product] = {
    'apple': Product(id='apple', name='Apple', price=0.5),
    'banana': Product(id='banana', name='Banana', price=0.3),
    'orange': Product(id='orange', name='Orange', price=0.7),
}

CART = CartState(items=[])
CONVERSATION: List[ConversationTurn] = []


def reset_state():
    CART.items.clear()
    CONVERSATION.clear()


def add_to_cart(product_id: str, quantity: int):
    if quantity <= 0:
        return
    product = PRODUCTS.get(product_id)
    if not product:
        return
    for item in CART.items:
        if item.product_id == product_id:
            item.quantity += quantity
            return
    CART.items.append(CartItem(product_id=product_id, name=product.name, quantity=quantity, unit_price=product.price))


def remove_from_cart(product_id: str, quantity: int):
    for item in CART.items:
        if item.product_id == product_id:
            item.quantity -= quantity
            if item.quantity <= 0:
                CART.items.remove(item)
            return


def snapshot() -> dict:
    return {
        'cart_items': [
            {'id': i.product_id, 'name': i.name, 'qty': i.quantity, 'total': i.total}
            for i in CART.items
        ],
        'grand_total': CART.grand_total,
        'turns': [{'speaker': t.speaker, 'text': t.text} for t in CONVERSATION],
        'product_catalog': [p.dict() for p in PRODUCTS.values()],
    }
