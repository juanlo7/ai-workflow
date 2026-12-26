#!/usr/bin/env python3
"""Print an agent's tool calls in order, then its final answer.

    python3 bench/show.py TRANSCRIPT [--short]

For transcripts in the stream-json format of the default agent setting (bench/agent.json).
--short leaves out what each tool returned.
"""

import json
import sys


def one_line(text, limit):
    return text.replace("\n", " | ")[:limit]


def main():
    path, short = sys.argv[1], "--short" in sys.argv
    for line in open(path, encoding="utf-8", errors="replace"):
        try:
            message = json.loads(line)
        except ValueError:
            continue
        kind = message.get("type")
        body = message.get("message")
        content = body.get("content") if isinstance(body, dict) else None
        if kind == "assistant" and isinstance(content, list):
            for block in content:
                if block.get("type") == "tool_use":
                    data = block.get("input", {})
                    detail = (data.get("command") or data.get("file_path")
                              or json.dumps(data)[:200])
                    print("- %s: %s" % (block["name"], one_line(detail, 500)))
                elif block.get("type") == "text" and block["text"].strip():
                    print("  TEXT: " + one_line(block["text"], 300))
        elif kind == "user" and isinstance(content, list) and not short:
            for block in content:
                if block.get("type") == "tool_result":
                    result = block.get("content")
                    if isinstance(result, list):
                        result = " ".join(x.get("text", "") for x in result if isinstance(x, dict))
                    print("    -> " + one_line(str(result), 250))
        elif kind == "result":
            print("\nRESULT: %s" % message.get("result"))


if __name__ == "__main__":
    main()
