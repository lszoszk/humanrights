#!/usr/bin/env python3
"""Call the public MCP server of this skill over HTTPS, with the Python standard library only.

    python scripts/mcp_call.py tools                      # list the tools and their arguments
    python scripts/mcp_call.py call TOOL '{"arg": "value"}'

Use it when the MCP connector is not added in the assistant. It needs network access to the server.
The server address is fixed below; pass --url to use another one.
"""
import json
import os
import ssl
import sys
import urllib.error
import urllib.request

URL = "https://150.254.115.204/ihrl-search/mcp"
HEADERS = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
           "MCP-Protocol-Version": "2025-06-18", "User-Agent": "human-rights-law-skill/1.0"}


def ssl_context():
    ctx = ssl.create_default_context()
    if ctx.cert_store_stats().get("x509_ca", 0):
        return ctx
    # Python from python.org on macOS has no CA store of its own: use certifi or the system bundle.
    try:
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        pass
    for bundle in ("/etc/ssl/cert.pem", "/etc/ssl/certs/ca-certificates.crt", "/etc/pki/tls/certs/ca-bundle.crt"):
        if os.path.exists(bundle):
            return ssl.create_default_context(cafile=bundle)
    return ctx


def post(url, body, session=None):
    headers = dict(HEADERS, **({"Mcp-Session-Id": session} if session else {}))
    req = urllib.request.Request(url, json.dumps(body).encode(), headers)
    with urllib.request.urlopen(req, timeout=120, context=ssl_context()) as r:
        raw = r.read().decode("utf-8", "replace")
        ctype, session = r.headers.get("Content-Type", ""), r.headers.get("Mcp-Session-Id") or session
    if "event-stream" in ctype:
        data = [line[5:].strip() for line in raw.splitlines() if line.startswith("data:")]
        raw = data[-1] if data else ""
    return (json.loads(raw) if raw.strip() else {}), session


def open_session(url):
    init, session = post(url, {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
        "protocolVersion": "2025-06-18", "capabilities": {},
        "clientInfo": {"name": "human-rights-law-skill", "version": "1.0"}}})
    if "error" in init:
        sys.exit(f"The server refused the connection: {init['error']}")
    post(url, {"jsonrpc": "2.0", "method": "notifications/initialized"}, session)
    return session


def main(argv):
    url = URL
    if "--url" in argv:
        i = argv.index("--url")
        url = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    if not argv or argv[0] not in ("tools", "call") or (argv[0] == "call" and len(argv) < 2):
        sys.exit(__doc__)
    arguments = {}
    if argv[0] == "call" and len(argv) > 2:
        try:
            arguments = json.loads(argv[2])
        except json.JSONDecodeError as e:
            sys.exit(f"The arguments must be one JSON object, e.g. '{{\"query\": \"…\"}}' ({e})")
    try:
        session = open_session(url)
        if argv[0] == "tools":
            reply, _ = post(url, {"jsonrpc": "2.0", "id": 2, "method": "tools/list"}, session)
            for tool in reply.get("result", {}).get("tools", []):
                args = ", ".join(tool.get("inputSchema", {}).get("properties", {}))
                print(f"## {tool['name']}({args})\n{tool.get('description', '')}\n")
            return
        reply, _ = post(url, {"jsonrpc": "2.0", "id": 2, "method": "tools/call",
                              "params": {"name": argv[1], "arguments": arguments}}, session)
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        if isinstance(getattr(e, "reason", e), ssl.SSLCertVerificationError):
            sys.exit("The certificate of the server could not be checked: this Python has no CA store. "
                     "Install certifi (pip install certifi) or run the 'Install Certificates' command of Python.")
        sys.exit(f"No connection to {url} ({getattr(e, 'reason', e)}). This environment may have no network "
                 "access to the server: add the MCP connector instead (see SKILL.md).")
    if "error" in reply:
        sys.exit(f"Error from the server: {reply['error']}")
    result = reply.get("result", {})
    for block in result.get("content", []):
        if block.get("type") == "text":
            print(block["text"])
    if result.get("isError"):
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
