"""OpenAI Agents SDK multi-tool research & voice briefing agent."""

from __future__ import annotations

import asyncio
import sys

from agents import Agent, Runner

from suprsonic_tools import enrich_company, scrape_page, synthesize_speech, verify_email, web_search


async def main(prompt: str) -> None:
    agent = Agent(
        name="Suprsonic Research & Ops Agent",
        instructions=(
            "Use web_search, scrape_page, enrich_company, verify_email, and synthesize_speech "
            "to deliver factual, source-backed answers."
        ),
        tools=[web_search, scrape_page, enrich_company, verify_email, synthesize_speech],
    )
    result = await Runner.run(agent, prompt)
    print(result.final_output)


if __name__ == "__main__":
    task = " ".join(sys.argv[1:]) or "Search for the latest OpenAI Agents SDK MCP updates and summarize the top result."
    asyncio.run(main(task))
