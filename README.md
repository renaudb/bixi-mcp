Bixi MCP Server
================

[![License](https://img.shields.io/github/license/renaudb/bixi-mcp.svg)](LICENSE)
[![pre-commit](https://github.com/renaudb/bixi-mcp/actions/workflows/ci.yml/badge.svg)](https://github.com/renaudb/bixi-mcp/actions/workflows/ci.yml)

## Description

A local (stdio) [MCP](https://modelcontextprotocol.io) server exposing the [BIXI Montréal](https://bixi.com) bike-share API, via [bixi-sdk](https://github.com/renaudb/bixi), as tools for MCP clients.

## Tools

- `list_stations` — list all Bixi stations currently in service.
- `list_rides` — list the current member's ride history (paginated via `offset`).

## Installation

The server can be run directly with [`uvx`](https://docs.astral.sh/uv/guides/tools/) — no separate install step required.

## Configuration

The server authenticates with your Bixi account using the `BIXI_USERNAME` and `BIXI_PASSWORD` environment variables.

Example configuration for an MCP client (e.g. Claude Desktop `claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "bixi": {
      "command": "uvx",
      "args": ["bixi-mcp"],
      "env": {
        "BIXI_USERNAME": "your-username",
        "BIXI_PASSWORD": "your-password"
      }
    }
  }
}
```

## Development

```bash
pip install -e .[dev]
pre-commit install
```
