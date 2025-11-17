# Ecommerce Agent Demo

State-aware UI assistant built with FastAPI + htmx + Logfire.

## Features
- Product catalog and cart management
- Natural language cart modifications (e.g., `add 2 apples`, `remove 1 banana`, `total`, `clear cart`)
- Live cart panel (htmx partial updates)
- Chat panel showing conversation turns
- State introspection panel auto-refresh every 5s
- Logfire instrumentation for agent actions

## Run
Install dependencies:
```bash
pip install -r requirements.txt
```
Start server:
```bash
uvicorn ecommerce_agent.main:app --reload
```
Open http://127.0.0.1:8000/ in your browser.

## Example Conversation (3+ Turns)
1. User: `add 2 apples` -> Agent: confirms addition, cart updates.
2. User: `add 1 banana` -> Agent: confirms, cart shows both items.
3. User: `total` -> Agent: replies with current total.
4. User: `remove 1 apple` -> Agent: updates cart, state snapshot changes.

## State Snapshot
Panel shows JSON including catalog, cart contents, grand total, and conversation turns.

## Notes
- Single-user in-memory state for demo simplicity.
- Extend by adding authentication or per-session stores.
- Ensure `.logfire/logfire_credentials.json` contains a valid token for full logging.
