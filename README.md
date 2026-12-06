# uz-data-mcp

![Tests](https://github.com/8staff/uz-data-mcp/actions/workflows/main.yml/badge.svg)

MCP server giving AI assistants access to Uzbekistan-related data and tools.

## Tools

| Tool | Description |
|------|-------------|
| `convert_latin_to_cyrillic` | Converts Uzbek Latin text to Cyrillic |
| `convert_cyrillic_to_latin` | Converts Uzbek Cyrillic text to Latin |
| `convert_number_to_words` | Converts an integer to Uzbek words (123 -> "bir yuz yigirma uch") |
| `get_public_holidays` | Fixed-date public holidays of Uzbekistan for a given year |
| `get_currency_rate` | Official Central Bank of Uzbekistan exchange rate (USD, EUR, RUB...) |
| `get_prayer_times` | Today's prayer times for a city (Hanafi Asr, via Aladhan API) |

Notes:

- Prayer times use a standard calculation method and may differ by a few minutes from the official Muslim Board of Uzbekistan timetable.
- Holidays cover fixed-date holidays only. Ramazon hayit and Qurbon hayit change every year, and extra days off are set by yearly presidential decree, so they are not included.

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

## Tests

```bash
pip install pytest
pytest
```

## Roadmap

- [x] Latin to Cyrillic conversion
- [x] Cyrillic to Latin conversion
- [x] Number to words in Uzbek
- [x] Fixed-date public holidays
- [x] Currency rates
- [x] Prayer times
- [x] Tests for text, number and holiday logic
- [x] Tests for network tools (mocked responses)
- [ ] Religious holidays (Ramazon hayit, Qurbon hayit)
- [ ] Live testing against the real APIs

## Contributing

Issues and pull requests are welcome.

## License

MIT
