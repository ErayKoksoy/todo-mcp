# todo-mcp

A learning project about building an MCP server and connecting it to an application. The to-do app is a practical example; the main focus is understanding how an MCP server can expose application functionality to an MCP client.

## Project goal

I use a small Python application to explore how an MCP server can make application features available to a client such as Claude Desktop.

## Project structure

```text
todo-mcp/
├── todo_core/       # Application logic and JSON storage
├── mcp_server/      # MCP server implementation
└── gui.py           # Tkinter graphical interface
```

## Run the app

From the project directory, run:

```bash
python gui.py
```

## Tested with Claude Desktop

I connected the MCP server to Claude Desktop and tested adding tasks through chat. The server logs show that it processed the tool calls and added the tasks.

### Claude chat

![Claude uses the MCP server to add tasks](images/claude-chat.png)

### Server logs

![Server logs showing processed MCP calls](images/mcp-logger.png)

## Technologies

- Python
- Tkinter
- JSON
- MCP
- Claude Desktop

See [`LEARNINGS.md`](LEARNINGS.md) for what I learned and my next steps.
