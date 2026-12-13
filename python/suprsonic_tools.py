"""OpenAI Agents SDK @function_tool wrappers backed by one SUPRSONIC_API_KEY."""

from __future__ import annotations

import json
import os
from typing import Any

import httpx
from agents import function_tool

BASE_URL = "https://suprsonic.ai"
UA = "openai-agents-suprsonic-cookbook/0.1.0"


def _call(path: str, payload: dict[str, Any]) -> str:
    key = os.environ.get("SUPRSONIC_API_KEY", "").strip()
    if not key:
        raise ValueError("Set SUPRSONIC_API_KEY (25 free credits at https://suprsonic.ai/get-api-key).")
    with httpx.Client(timeout=45.0) as client:
        r = client.post(
            f"{BASE_URL}{path}",
            headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json", "User-Agent": UA},
            json=payload,
        )
        r.raise_for_status()
        return json.dumps(r.json().get("data"), ensure_ascii=False)[:6000]


@function_tool
def web_search(query: str, mode: str = "serp", num_results: int = 5) -> str:
    """Search Google Web, News, or Maps using Suprsonic ($3/1k SERP)."""
    return _call("/v1/search", {"query": query, "mode": mode, "num_results": num_results})


@function_tool
def scrape_page(url: str, mode: str = "fast") -> str:
    """Read any webpage as clean Markdown using Suprsonic ($1/1k fast, $5/1k JS)."""
    return _call("/v1/scrape", {"url": url, "mode": mode, "output": "markdown"})


@function_tool
def enrich_company(domain: str) -> str:
    """Enrich a B2B company profile by domain ($10/1k)."""
    return _call("/v1/companies/find", {"domain": domain})


@function_tool
def verify_email(email: str) -> str:
    """Run live SMTP email verification ($6/1k)."""
    return _call("/v1/emails/verify", {"email": email})


@function_tool
def synthesize_speech(text: str) -> str:
    """Generate MP3 speech audio from text via Suprsonic TTS."""
    return _call("/v1/speech/synthesize", {"text": text, "encoding": "mp3"})
