#!/usr/bin/env bash
# ask-stats.sh "PROMPT" [max_tokens]: ask the local model, then print token counts and timings
jq -n --arg p "$1" --argjson n "${2:-300}" '{model:"llama3.2:3b",prompt:$p,stream:false,options:{num_predict:$n,temperature:0,seed:1}}' \
  | curl -s localhost:11434/api/generate -d @- \
  | jq -r '.response, "",
      "input tokens:   \(.prompt_eval_count)",
      "output tokens:  \(.eval_count)",
      "reading input:  \(.prompt_eval_duration/1e9*100|round/100) s",
      "writing output: \(.eval_duration/1e9*100|round/100) s"'
