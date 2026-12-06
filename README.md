# uz-data-mcp

MCP server giving AI assistants access to Uzbekistan-related data and tools.

## Tools

| Tool | Description |
|------|-------------|
| `convert_latin_to_cyrillic` | Converts Uzbek Latin text to Cyrillic |
| `convert_cyrillic_to_latin` | Converts Uzbek Cyrillic text to Latin |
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

- [x] Latin to Cyrillic conversion
- [x] Cyrillic to Latin conversion
- [x] Currency rates
- [ ] Prayer times
- [ ] Public holidays
- [ ] Number to words in Uzbek
- [ ] Tests

## Contributing

Issues and pull requests are welcome.

## License

MIT
