def chat_bubble_user(message: str):
    return f"<div class='bubble-row user-row'><div class='bubble user-bubble'>{message}</div></div>"

def chat_bubble_bot(message: str):
    return f"<div class='bubble-row bot-row'><div class='bubble bot-bubble'>{message}</div></div>"

def left_side_card(title: str, content: str):
    return f"<div class='left-card'><div class='card-title'>{title}</div><div class='card-body'>{content}</div></div>"

def product_card(name: str, quantity: int):
    color_map = {
        "apple": "linear-gradient(135deg, #ff6b6b 0%, #c92a2a 100%)",
        "apples": "linear-gradient(135deg, #ff6b6b 0%, #c92a2a 100%)",
        "mango": "linear-gradient(135deg, #ffd43b 0%, #fab005 100%)",
        "mangoes": "linear-gradient(135deg, #ffd43b 0%, #fab005 100%)",
        "banana": "linear-gradient(135deg, #ffe066 0%, #fcc419 100%)",
        "bananas": "linear-gradient(135deg, #ffe066 0%, #fcc419 100%)",
        "orange": "linear-gradient(135deg, #ff922b 0%, #fd7e14 100%)",
        "oranges": "linear-gradient(135deg, #ff922b 0%, #fd7e14 100%)",
        "grape": "linear-gradient(135deg, #9775fa 0%, #7950f2 100%)",
        "grapes": "linear-gradient(135deg, #9775fa 0%, #7950f2 100%)",
        "strawberry": "linear-gradient(135deg, #ff6b9d 0%, #f06595 100%)",
        "strawberries": "linear-gradient(135deg, #ff6b9d 0%, #f06595 100%)",
        "watermelon": "linear-gradient(135deg, #20c997 0%, #12b886 100%)",
        "laptop": "linear-gradient(135deg, #495057 0%, #212529 100%)",
        "laptops": "linear-gradient(135deg, #495057 0%, #212529 100%)",
        "phone": "linear-gradient(135deg, #4dabf7 0%, #228be6 100%)",
        "phones": "linear-gradient(135deg, #4dabf7 0%, #228be6 100%)",
        "tablet": "linear-gradient(135deg, #74c0fc 0%, #4c6ef5 100%)",
        "tablets": "linear-gradient(135deg, #74c0fc 0%, #4c6ef5 100%)",
        "headphone": "linear-gradient(135deg, #343a40 0%, #1a1e21 100%)",
        "headphones": "linear-gradient(135deg, #343a40 0%, #1a1e21 100%)",
        "keyboard": "linear-gradient(135deg, #868e96 0%, #495057 100%)",
        "mouse": "linear-gradient(135deg, #ced4da 0%, #adb5bd 100%)",
        "tomato": "linear-gradient(135deg, #ff6b6b 0%, #fa5252 100%)",
        "tomatoes": "linear-gradient(135deg, #ff6b6b 0%, #fa5252 100%)",
        "carrot": "linear-gradient(135deg, #ff922b 0%, #fd7e14 100%)",
        "carrots": "linear-gradient(135deg, #ff922b 0%, #fd7e14 100%)",
        "broccoli": "linear-gradient(135deg, #51cf66 0%, #37b24d 100%)",
        "shirt": "linear-gradient(135deg, #748ffc 0%, #5c7cfa 100%)",
        "pants": "linear-gradient(135deg, #4c6ef5 0%, #364fc7 100%)",
        "shoes": "linear-gradient(135deg, #845ef7 0%, #7048e8 100%)",
    }
    product_lower = name.lower()
    gradient = color_map.get(product_lower, "linear-gradient(135deg, #667eea 0%, #764ba2 100%)")
    return f"""
    <div class='product-card' style='background: {gradient};'>
        <div class='product-info'>
            <h4 class='product-name'>{name}</h4>
            <div class='product-details'>
                <span class='product-qty'>Quantity: {quantity}</span>
            </div>
        </div>
    </div>
    """
