import re
import logfire
from .state import add_to_cart, remove_from_cart, CONVERSATION, snapshot
from .models import ConversationTurn

# Using direct logfire.* calls (get_logger not available in current version)

ADD_RE = re.compile(r"add\s+(?:(\d+)\s+)?(apple|banana|orange)s?", re.I)
REMOVE_RE = re.compile(r"remove\s+(?:(\d+)\s+)?(apple|banana|orange)s?", re.I)
RESET_RE = re.compile(r"reset|clear cart", re.I)


def process_user_message(msg: str):
    CONVERSATION.append(ConversationTurn(speaker='user', text=msg))
    logfire.info('user.message', message=msg)

    if RESET_RE.search(msg):
        from .state import reset_state
        reset_state()
        agent_text = 'Cart cleared.'
    elif m := ADD_RE.search(msg):
        qty = int(m.group(1) or 1)
        prod = m.group(2).lower()
        add_to_cart(prod, qty)
        agent_text = f'Added {qty} {prod}(s) to cart.'
    elif m := REMOVE_RE.search(msg):
        qty = int(m.group(1) or 1)
        prod = m.group(2).lower()
        remove_from_cart(prod, qty)
        agent_text = f'Removed {qty} {prod}(s) from cart.'
    elif 'total' in msg.lower():
        agent_text = f'Current total is ${snapshot()["grand_total"]:.2f}.'
    else:
        agent_text = 'Try commands like: add 2 apples, remove 1 banana, total, clear cart.'

    CONVERSATION.append(ConversationTurn(speaker='agent', text=agent_text))
    logfire.info('agent.reply', reply=agent_text, state=snapshot())
    return agent_text
