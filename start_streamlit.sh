#!/bin/bash
# Suppress Streamlit's first-run email prompt
mkdir -p ~/.streamlit
printf '[general]\nemail = ""\n' > ~/.streamlit/credentials.toml

PORT="${PORT:-5000}"

# In dev: wait for the port to be free before starting (handles rapid restarts)
if [ "${NODE_ENV}" != "production" ]; then
  PORT_HEX=$(printf '%08X' "$PORT")
  for i in $(seq 1 10); do
    if ! grep -qi "$PORT_HEX" /proc/net/tcp /proc/net/tcp6 2>/dev/null; then
      break
    fi
    sleep 0.5
  done
fi

exec streamlit run /home/runner/workspace/app.py \
  --server.port "$PORT" \
  --server.address 0.0.0.0
