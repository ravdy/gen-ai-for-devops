#!/usr/bin/env bash
# ask-prompt.sh SYSTEM_FILE PROMPT_FILE: send a system prompt and a user prompt to the local model, JSON reply
jq -n --rawfile s "$1" --rawfile u "$2" \
  '{model:"llama3.2:3b",stream:false,format:"json",options:{temperature:0,seed:1},
    messages:[{role:"system",content:$s},{role:"user",content:$u}]}' \
  | curl -s localhost:11434/api/chat -d @- | jq .message.content | jq -r . | jq .
