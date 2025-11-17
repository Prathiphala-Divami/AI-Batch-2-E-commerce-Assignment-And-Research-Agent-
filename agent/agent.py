import re
from typing import List, Dict, Any
from state import Product

class Agent:
    def __init__(self, catalog: List[Product]):
        self.catalog = catalog

    def parse(self, message: str) -> Dict[str, Any]:
        msg = message.strip().lower()
        # Special intents
        if "empty cart" in msg:
            return {"action": "empty_cart", "reply": "Cart emptied."}
        if "clear filters" in msg:
            return {"action": "clear_filters", "reply": "Filters cleared."}
        if "recommend" in msg or "suggest" in msg:
            tag = None
            for t in ["wireless", "gaming", "cheap", "expensive"]:
                if t in msg:
                    tag = t
            return {"action": "recommend", "tag": tag, "reply": f"Here are some recommendations{' for ' + tag if tag else ''}."}
        if "remove" in msg or "delete" in msg:
            prod = self._match_product(msg)
            if prod:
                return {"action": "remove_from_cart", "product": prod, "reply": f"Removed {prod.name} from cart."}
            return {"action": "none", "reply": "Could not find product to remove."}
        # Add to cart
        m = re.match(r"add (\d+) (.+)", msg)
        if m:
            qty = int(m.group(1))
            prod = self._match_product(m.group(2))
            if prod:
                return {"action": "add_to_cart", "product": prod, "quantity": qty, "reply": f"Added {qty} {prod.name} to cart."}
            return {"action": "none", "reply": "Could not find product to add."}
        # Fallback: try to add 1 of something
        if "add" in msg:
            prod = self._match_product(msg)
            if prod:
                return {"action": "add_to_cart", "product": prod, "quantity": 1, "reply": f"Added {prod.name} to cart."}
        return {"action": "none", "reply": "Sorry, I didn't understand."}

    def _match_product(self, text: str) -> Product:
        # Exact match
        for p in self.catalog:
            if p.name.lower() == text.strip():
                return p
        # Token overlap
        tokens = set(text.split())
        best = None
        best_score = 0
        for p in self.catalog:
            score = len(tokens & set(p.name.lower().split()))
            if score > best_score:
                best = p
                best_score = score
        if best_score > 0:
            return best
        # Substring fallback
        for p in self.catalog:
            if p.name.lower() in text:
                return p
        return None
