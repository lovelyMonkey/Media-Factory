#!/bin/zsh
cd "${0:A:h}"
for bin in "$(command -v node)" /Applications/ChatGPT.app/Contents/Resources/node /opt/homebrew/bin/node ~/.nvm/versions/node/*/bin/node(N); do
  if [[ -f "$bin" && -x "$bin" ]]; then
    role=$(cat local/account 2>/dev/null || echo mom)
    "$bin" server.mjs "$role" --offline || exit 1
    "$bin" server.mjs "$role" || open 工作台.html
    exit
  fi
done
open studio.html
