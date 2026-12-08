#!/bin/sh
cd /public/my-project || exit 1

export ANTHROPIC_BASE_URL="http://127.0.0.1:20128"
export ANTHROPIC_AUTH_TOKEN="sk-5f238e76072d7926-0b8c04-e3f29e48"

if ! node -e "const s=require('net').connect(20128,'127.0.0.1');s.on('connect',()=>{s.destroy();process.exit(0)});s.on('error',()=>process.exit(1))" 2>/dev/null; then
  echo "Starting OmniRoute..."
  nohup omniroute > /tmp/omniroute.log 2>&1 &
  sleep 3
fi

claude
