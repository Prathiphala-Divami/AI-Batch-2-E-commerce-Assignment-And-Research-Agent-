from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from agent.ecommerce_agent import EcommerceAgent
from agent.state import ShoppingState
from ui.components import chat_bubble_user, chat_bubble_bot, product_card
import logfire
from dotenv import load_dotenv
import os

load_dotenv()
logfire.configure(token=os.getenv("LOGFIRE_TOKEN"))

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

agent = EcommerceAgent(api_key=os.getenv("GOOGLE_API_KEY"))
state = ShoppingState()

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return HTMLResponse(
        f"""
        <!DOCTYPE html>
        <html lang='en'>
        <head>
            <meta charset='UTF-8'>
            <title>Modern E-Commerce Assistant</title>
            <meta name='viewport' content='width=device-width, initial-scale=1.0'>
            <link rel='stylesheet' href='/static/style.css'>
            <link href='https://fonts.googleapis.com/css2?family=Roboto:wght@400;700&display=swap' rel='stylesheet'>
            <script src='https://unpkg.com/htmx.org@1.9.10'></script>
            <script>
                function scrollChatToBottom() {{
                    const chatPanel = document.getElementById('chat-conversation');
                    if (chatPanel) {{
                        chatPanel.scrollTop = chatPanel.scrollHeight;
                    }}
                }}
                document.addEventListener('htmx:afterSwap', scrollChatToBottom);
            </script>
        </head>
        <body>
            <div class='title'>🛒 Modern E-Commerce Assistant</div>
            <div class='main-wrapper'>
                <div class='left-container'>
                    <h3 class='section-title'>💬 Chat with your AI Assistant</h3>
                    <div id='chat-conversation' class='chat-panel'></div>
                    <form class='chat-form' hx-post='/chat' hx-target='#chat-conversation' hx-swap='beforeend' hx-on__after_request='this.reset(); document.getElementById("message-input").focus()'>
                        <input type='text' name='message' id='message-input' placeholder='Type your message (e.g., add 2 wireless headphones)...' required class='chat-input' autocomplete='off' autofocus>
                        <button type='submit' class='send-btn'>Send</button>
                    </form>
                </div>
                <div class='right-container'>
                    <h3 class='section-title'>🛍️ Shopping Cart & Recommendations</h3>
                    <div id='cart-items' class='cart-panel'></div>
                </div>
            </div>
        </body>
        </html>
        """
    )

@app.post("/chat", response_class=HTMLResponse)
async def chat(message: str = Form(...)):
    logfire.info("User message received", message=message)
    user_ui = chat_bubble_user(message)
    with logfire.span("Agent processing"):
        result = agent.process_message(message, state.get_state_info())
        bot_msg = result["message"]
        logfire.info("Agent response", response=bot_msg, actions=result["actions"])
    bot_ui = chat_bubble_bot(bot_msg)
    for action in result["actions"]:
        t = action["type"]
        logfire.info("Executing action", action_type=t, action=action)
        if t == "add_item":
            product = action.get("product")
            qty = action.get("quantity", 1)
            state.add_to_cart(product, qty)
        elif t == "remove_item":
            product_name = action.get("product_name")
            state.remove_from_cart(product_name)
        elif t == "reduce_quantity":
            product_name = action.get("product_name")
            qty = action.get("quantity", 1)
            state.reduce_quantity(product_name, qty)
        elif t == "update_quantity":
            product_name = action.get("product_name")
            qty = action.get("quantity", 1)
            state.update_quantity(product_name, qty)
    cards = []
    for product, qty in state.get_cart_items():
        cards.append(product_card(product.name, qty))
    logfire.info("Cart updated", cart_items=len(cards), state=state.get_state_info())
    # Return chat messages and cart update (HTMX out-of-band swap)
    cart_html = f"<div id='temp-cart' hx-swap-oob='innerHTML:#cart-items'>{''.join(cards)}</div>"
    return HTMLResponse(user_ui + bot_ui + cart_html)
