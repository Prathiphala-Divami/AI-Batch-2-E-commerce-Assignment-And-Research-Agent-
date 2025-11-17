tools.py
# tools.py
import asyncio
from typing import Dict, Any, List
import aiohttp
import math
from tenacity import retry, stop_after_attempt, wait_exponential
import logging

logger = logging.getLogger(__name__)

# --- Simple web fetch tool (minimal) ---
@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=8))
async def web_fetch(url: str, timeout: int = 8) -> Dict[str, Any]:
    """
    Minimal web fetcher: returns status and text snippet.
    Retries on transient failure.
    """
    logger.debug("web_fetch called with url=%s", url)
    async with aiohttp.ClientSession() as session:
        async with session.get(url, timeout=timeout) as resp:
            text = await resp.text()
            snippet = (text[:400] + '...') if len(text) > 400 else text
            return {"url": url, "status": resp.status, "snippet": snippet}

# --- Safe calculator tool ---
def safe_eval_expression(expr: str) -> float:
    """
    Evaluate math expressions safely using math.* namespace only.
    This is intentionally restrictive.
    """
    allowed_names = {k: getattr(math, k) for k in dir(math) if not k.startswith("_")}
    # add builtins we want:
    allowed_names.update({"abs": abs, "round": round, "min": min, "max": max})
    try:
        code = compile(expr, "<expr>", "eval")
        for name in code.co_names:
            if name not in allowed_names:
                raise NameError(f"Use of '{name}' not allowed in expressions")
        result = eval(code, {"__builtins__": {}}, allowed_names)
        return float(result)
    except Exception as e:
        logger.exception("safe_eval_expression failed")
        raise

# --- Mock search tool (for demo) ---
async def mock_search(query: str) -> List[Dict[str, str]]:
    """
    A stand-in for a real search tool. Returns a list of results.
    Replace this with a real API call to Bing / Google / SerpAPI.
    """
    logger.debug("mock_search called for query=%s", query)
    await asyncio.sleep(0.3)
    return [
        {"title": f"Result 1 for {query}", "url": f"https://example.com/{query}/1", "snippet": f"Snippet about {query} (1)"},
        {"title": f"Result 2 for {query}", "url": f"https://example.com/{query}/2", "snippet": f"Snippet about {query} (2)"},
        ]