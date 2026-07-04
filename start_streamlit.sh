#!/bin/bash
# Suppress Streamlit's first-run email prompt
mkdir -p ~/.streamlit
printf '[general]\nemail = ""\n' > ~/.streamlit/credentials.toml

# Wait for port 5000 to be free before starting
for i in $(seq 1 10); do
  if ! grep -q "00001388" /proc/net/tcp /proc/net/tcp6 2>/dev/null; then
    break
  fi
  sleep 0.5
done

exec streamlit run /home/runner/workspace/app.py --server.port 5000 --server.address 0.0.0.0
