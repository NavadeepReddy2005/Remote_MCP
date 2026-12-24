# Compound Interest MCP Server

A small [MCP](https://modelcontextprotocol.io) server built with [FastMCP](https://github.com/jlowin/fastmcp). It exposes one tool that calculates compound interest, so MCP clients (such as Claude Desktop) can call it.

## Requirements

- Python 3.10+
- FastMCP

```bash
pip install fastmcp
```

## Running the server

Save the code as `server.py`, then run:

```bash
python server.py
```

The server uses the stdio transport by default, so it waits for an MCP client to connect.

## Connecting to Claude Desktop

Add this to `claude_desktop_config.json`, using the full path to your file:

```json
{
  "mcpServers": {
    "tools": {
      "command": "python",
      "args": ["C:\\path\\to\\server.py"]
    }
  }
}
```

Restart Claude Desktop after saving. If `python` isn't found, use the full path to the Python executable that has FastMCP installed.

## Tool: `CompoundIntrest`

| Parameter | Description |
|---|---|
| `p` | Principal amount |
| `r` | Annual interest rate, in percent |
| `n` | Number of years |

**Returns:** the compound interest only (total amount minus principal), compounded annually.

## Known issue

The code divides the rate by 10, but a percentage must be divided by 100:

```python
result = p * (1 + (r / 100)) ** n - p
```

For `p=1000`, `r=10`, `n=2`:

| Version | Result |
|---|---|
| Current code (`r/10`) | 3000 |
| Fixed code (`r/100`) | 210 |
