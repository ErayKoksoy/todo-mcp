# todo-mcp

Een leerproject waarin ik onderzoek hoe je een MCP-server bouwt en aansluit op een bestaande applicatie. De to-do-app dient als praktisch voorbeeld: de focus ligt op de koppeling met MCP, niet alleen op het maken van een to-do-lijst.

## Projectdoel

Ik gebruik een eenvoudige Python-applicatie om te leren hoe applicatiefuncties beschikbaar kunnen worden gemaakt via een MCP-server. Zo kan ik stap voor stap verkennen hoe een MCP-client met de functionaliteit van een applicatie communiceert.

## Onderdelen

- **`gui.py`** — de Tkinter-interface van de to-do-app
- **`todo_core/`** — de logica en JSON-opslag van de app
- **`mcp_server/`** — het onderdeel waarmee ik leer een MCP-server aan de app te koppelen

## Projectstructuur

```text
todo-mcp/
├── todo_core/       # Logica en opslag in JSON
├── mcp_server/      # MCP-serveronderdeel
└── gui.py           # Grafische interface
```

## De app starten

Voer vanuit de projectmap uit:

```bash
python gui.py
```

## Wat ik met dit project laat zien

- Ik kan een kleine Python-applicatie opdelen in onderdelen met eigen verantwoordelijkheden.
- Ik gebruik een bestaande app als voorbeeld om MCP-serverintegratie te verkennen.
- Ik leer hoe applicatielogica en een MCP-server zich tot elkaar kunnen verhouden.

## Technologieën

- Python
- Tkinter
- JSON
- MCP
- Claude desktop

## Getest met Claude

Ik heb de MCP-server verbonden met Claude Desktop. In de chat heb ik Claude gevraagd taken toe te voegen. De logger laat zien dat de MCP-server de tool-aanroepen heeft verwerkt en de taken heeft toegevoegd.

### Claude-chat

![Claude gebruikt de MCP-server om taken toe te voegen](images/claude-chat.png)

### Logger

![Logger toont de verwerkte MCP-aanroepen en toegevoegde taken](images/mcp-logger.png)

Voorbeeld uit de logger:

```text
Processing request of type CallToolRequest
Taak toegevoegd: {'id': 6, 'title': 'Login afwerken', ...}

Processing request of type CallToolRequest
Taak toegevoegd: {'id': 7, 'title': 'Afspraak met CTO John Doe', ...}

Processing request of type CallToolRequest
Taak toegevoegd: {'id': 8, 'title': 'Deployen', ...}
```

De screenshots tonen de test in Claude en de bijbehorende logger-uitvoer. Zie [`LEARNINGS.md`](LEARNINGS.md) voor wat ik tijdens dit project heb onderzocht.
