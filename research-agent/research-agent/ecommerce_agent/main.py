from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import logfire
from .state import PRODUCTS, CART, CONVERSATION, snapshot
from .agent import process_user_message

logfire.configure()  # auto-load credentials if present
app = FastAPI(title='Ecommerce Agent')
# Instrumentation requires extra dependencies; guard to avoid crash if missing.
try:
    logfire.instrument_fastapi(app)
except Exception as e:  # RuntimeError when extras missing or invalid token
    logfire.warning('logfire.fastapi_instrumentation_skipped', error=str(e))

app.mount('/static', StaticFiles(directory='ecommerce_agent/static'), name='static')
templates = Jinja2Templates(directory='ecommerce_agent/templates')

@app.get('/', response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse('index.html', {
        'request': request,
        'products': PRODUCTS.values(),
        'cart': CART,
        'turns': CONVERSATION,
        'state': snapshot(),
    })

@app.post('/chat', response_class=HTMLResponse)
async def chat(request: Request, message: str = Form(...)):
    reply = process_user_message(message)
    return templates.TemplateResponse('_chat.html', {
        'request': request,
        'turns': CONVERSATION,
        'cart': CART,
        'state': snapshot(),
    })

@app.get('/cart', response_class=HTMLResponse)
async def cart_partial(request: Request):
    return templates.TemplateResponse('_cart.html', {
        'request': request,
        'cart': CART,
    })

@app.get('/state', response_class=HTMLResponse)
async def state_partial(request: Request):
    return templates.TemplateResponse('_state.html', {
        'request': request,
        'state': snapshot(),
    })

# Simple add/remove endpoints (non-agent) for demo
@app.post('/cart/add', response_class=HTMLResponse)
async def add_item(request: Request, product_id: str = Form(...), quantity: int = Form(1)):
    from .state import add_to_cart
    add_to_cart(product_id, quantity)
    return templates.TemplateResponse('_cart.html', {'request': request, 'cart': CART})

@app.post('/cart/remove', response_class=HTMLResponse)
async def remove_item(request: Request, product_id: str = Form(...), quantity: int = Form(1)):
    from .state import remove_from_cart
    remove_from_cart(product_id, quantity)
    return templates.TemplateResponse('_cart.html', {'request': request, 'cart': CART})

@app.get('/chat/panel', response_class=HTMLResponse)
async def chat_panel(request: Request):
    return templates.TemplateResponse('_chat.html', {
        'request': request,
        'turns': CONVERSATION,
        'cart': CART,
        'state': snapshot(),
    })

# Run: uvicorn ecommerce_agent.main:app --reload
