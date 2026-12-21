# Learnings

## Project goal

This project is my learning environment for building and connecting an MCP server. I use the to-do app as a small, practical example.

## What I built

- A simple to-do application in Python.
- Separate components for the user interface, application logic, and storage.
- An MCP server that exposes to-do functionality as tools.
- A connection between the MCP server and Claude Desktop.

## What I learned

### Application structure

I learned how separating the interface, application logic, and storage makes the responsibilities of each part clearer.

### MCP integration

I explored how an MCP server connects to an application and makes its functionality available to an MCP client. I also tested tool calls through Claude Desktop.

### Testing and logging

I used server logs to verify that MCP tool calls were processed and that tasks were added.

## Next step

The MCP server has been tested with Claude Desktop using the to-do app. As a next step, I want to explore integrating MCP into a larger, more complex application that I developed myself and that is currently used at my school. This will help me understand how MCP tools can support a real application and workflow.
