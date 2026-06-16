#!/usr/bin/env bash
set -euo pipefail

curl -s https://birkinbagstock.com/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'

