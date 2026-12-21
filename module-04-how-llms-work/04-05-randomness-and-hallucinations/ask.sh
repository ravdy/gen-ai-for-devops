#!/usr/bin/env bash
# ask.sh "PROMPT" [temperature] [seed]: one call to the local model, prints the answer
jq -n --arg p "$1" --argjson t "${2:-0.8}" --argjson s "${3:-0}" \
  '{model:"llama3.2:3b",prompt:$p,stream:false,options:({temperature:$t} + (if $s>0 then {seed:$s} else {} end))}' \
  | curl -s localhost:11434/api/generate -d @- | jq -r .response
