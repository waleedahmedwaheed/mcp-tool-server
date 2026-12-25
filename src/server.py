"""MCP-style tool server stub."""

from __future__ import annotations

TOOLS = {
    "ping": lambda: "pong",
    "now": lambda: "replace with a real clock/tool response",
}

def main() -> None:
    print("MCP Tool Server starter")
    print("Available tools:", ", ".join(TOOLS))
    print("ping ->", TOOLS["ping"]())

if __name__ == "__main__":
    main()
