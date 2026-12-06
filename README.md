# uz-data-mcp

MCP server giving AI assistants access to Uzbekistan-related data and tools.

## Tools

| Tool | Description |
|------|-------------|
| `convert_latin_to_cyrillic` | Converts Uzbek Latin text to Cyrillic |
| `get_currency_rate` | Official Central Bank of Uzbekistan exchange rate (USD, EUR, RUB...) |

## Installation

```bash
git clone https://github.com/8staff/uz-data-mcp.git
cd uz-data-mcp
pip install -r requirements.txt
```

## Usage

Add the server to your MCP client configuration:

```json
{
  "mcpServers": {
    "uz-data-mcp": {
      "command": "python",
      "args": ["/path/to/uz-data-mcp/server.py"]
    }
  }
}
```

## Roadmap

- [ ] Prayer times
- [ ] Public holidays
- [ ] Cyrillic to Latin conversion
- [ ] Number to words in Uzbek
- [ ] Tests

## Contributing

Issues and pull requests are welcome.

## License

MIT
