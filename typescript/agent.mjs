// OpenAI Responses API + Suprsonic Hosted MCP server (5-line remote MCP setup)
import OpenAI from "openai";

const openai = new OpenAI();
const suprsonicKey = (process.env.SUPRSONIC_API_KEY || "").trim();
if (!suprsonicKey) {
  console.error("Set SUPRSONIC_API_KEY (25 free credits: https://suprsonic.ai/get-api-key)");
  process.exit(1);
}

const response = await openai.responses.create({
  model: process.env.OPENAI_MODEL || "gpt-4.1-mini",
  tools: [
    {
      type: "mcp",
      server_label: "suprsonic",
      server_url: "https://suprsonic.ai/v1/mcp",
      headers: { Authorization: `Bearer ${suprsonicKey}` },
      require_approval: "never",
    },
  ],
  input: process.argv.slice(2).join(" ") || "Use Suprsonic search to find current web scraping API prices per 1,000 pages.",
});

console.log(response.output_text);
