#!/usr/bin/env bash
# Checks that the course tools are installed and running.
# Run from the course folder:  bash scripts/check-setup.sh

fail=0
pass() { printf '  [ OK ] %s\n' "$1"; }
warn() { printf '  [WARN] %s\n' "$1"; }
bad()  { printf '  [FAIL] %s\n' "$1"; fail=1; }

echo "Tools"
for t in git python3 docker kubectl kind ollama curl; do
  if command -v "$t" >/dev/null 2>&1; then pass "$t is installed"; else bad "$t is not installed (see SETUP.md)"; fi
done

if command -v python3 >/dev/null 2>&1; then
  if python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)'; then
    pass "Python is 3.10 or newer ($(python3 --version 2>&1))"
  else
    bad "Python is older than 3.10 ($(python3 --version 2>&1))"
  fi
fi

echo
echo "Services"
if docker info >/dev/null 2>&1; then pass "Docker is running"; else bad "Docker is not running (start Docker Desktop, or: sudo systemctl start docker)"; fi
if curl -s --max-time 3 http://localhost:11434/api/tags >/dev/null 2>&1; then pass "Ollama is running"; else bad "Ollama is not running (Mac: open the Ollama app; Linux/WSL: ollama serve)"; fi
if ollama list 2>/dev/null | grep -q 'llama3.2'; then pass "A llama3.2 model is pulled"; else warn "No llama3.2 model yet (run: ollama pull llama3.2:3b)"; fi
if kind get clusters 2>/dev/null | grep -q .; then pass "A kind cluster exists ($(kind get clusters 2>/dev/null | tr '\n' ' '))"; else warn "No kind cluster yet (run: kind create cluster --name ai-lab)"; fi

echo
echo "Course folder"
if [ -d .venv ]; then pass "Python virtual environment (.venv) found"; else warn "No .venv here (run: python3 -m venv .venv)"; fi
if [ -n "$VIRTUAL_ENV" ]; then pass "Virtual environment is active"; else warn "Virtual environment is not active (run: source .venv/bin/activate)"; fi
if [ -f .env ]; then pass ".env file found"; else warn "No .env yet (run: cp .env.example .env)"; fi

echo
if [ "$fail" -eq 0 ]; then
  echo "All required checks passed. You are ready for the course."
else
  echo "Fix the FAIL lines above (see the Troubleshooting table in SETUP.md), then run this again."
  exit 1
fi
