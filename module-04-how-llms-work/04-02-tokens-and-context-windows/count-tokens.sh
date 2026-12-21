#!/usr/bin/env bash
# count-tokens.sh FILE...: count tokens with the local model's own tokenizer (Ollama)
printf "%-14s %7s %7s %9s\n" FILE CHARS TOKENS CHARS/TOK
for f in "$@"; do
  t=$(jq -Rs '{model:"llama3.2:3b",prompt:.,raw:true,stream:false,options:{num_predict:1}}' "$f" \
      | curl -s localhost:11434/api/generate -d @- | jq .prompt_eval_count)
  c=$(wc -c < "$f" | tr -d ' ')
  printf "%-14s %7s %7s %9.1f\n" "$f" "$c" "$t" "$(echo "$c/$t" | bc -l)"
done
