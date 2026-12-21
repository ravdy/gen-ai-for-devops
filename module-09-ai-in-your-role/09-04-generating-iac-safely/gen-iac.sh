#!/bin/bash
# gen-iac.sh: send iac-prompt.txt to the local model (fixed seed, so the demo repeats)
jq -n --rawfile p iac-prompt.txt '{model:"llama3.2:3b",prompt:$p,stream:false,options:{temperature:0.2,seed:1}}' \
  | curl -s localhost:11434/api/generate -d @- | jq -r .response
