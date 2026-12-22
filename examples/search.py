"""Check a domain name with ArabyHost's public MCP server. Standard library only.

    python search.py noorstore EG
"""
import json
import sys
import urllib.request

URL = "https://panel.arabyhost.com/mcp/domains"


def call(tool, arguments):
    body = {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": tool, "arguments": arguments}}
    request = urllib.request.Request(
        URL,
        data=json.dumps(body).encode(),
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": "arabyhost-domains-example",
        },
    )
    with urllib.request.urlopen(request, timeout=40) as response:
        text = response.read().decode()
    return json.loads(text[text.index("{"):])["result"]


if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "noorstore"
    country = sys.argv[2] if len(sys.argv) > 2 else "EG"
    result = call("search_domain", {"name": name, "country": country})
    print(json.dumps(result.get("structuredContent", result), indent=2, ensure_ascii=False))
