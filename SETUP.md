# Lab Setup Guide

Do this once, before lecture 1.10 (Your first AI call). It takes about 30 to 45 minutes, mostly waiting for downloads. Everything here is free.

**Jump to your operating system:** [Windows](#windows-10-or-11) · [macOS](#macos) · [Linux (Ubuntu)](#linux-ubuntu-2204-or-2404) · then [everyone](#everyone-create-a-cluster-pull-a-model-and-get-the-course-files)

## What You Need

**Your computer**

- 8 GB RAM minimum, 16 GB recommended
- 20 GB of free disk space
- Windows 10 or 11, macOS 12 or newer, or Ubuntu 22.04 / 24.04

**Free accounts**

- [GitHub](https://github.com) to get the course files
- A Google account for [Google Colab](https://colab.research.google.com) (Modules 3 and 6)
- Optional, paid: AWS (Bedrock in Module 5) and an Anthropic or OpenAI API key. Every lab also works without them.

**Tools you will install**

| Tool | What it is for | First used |
|------|----------------|------------|
| Git | Download the course files | Now |
| Docker | Runs containers; kind runs Kubernetes inside Docker | Lecture 1.9 |
| kubectl | Talks to Kubernetes | Lecture 1.9 |
| kind | A local Kubernetes cluster on your laptop | Lecture 1.9 |
| Ollama | Runs AI models locally, for free | Lecture 1.9 |
| Python 3.10+ | Runs the lab code | Module 5 |
| VS Code | Code editor | Module 5 |
| jq, curl | Read JSON from model APIs in the demos | Module 2 |
| Node.js (optional) | The MCP Inspector tool | Module 7 |

```mermaid
flowchart LR
    A[Install tools<br/>for your OS] --> B[Create a kind cluster]
    B --> C[Pull a model<br/>with Ollama]
    C --> D[Clone the course repo]
    D --> E[Run check-setup.sh]
    E --> F[Start Module 1]
```

---

## Windows 10 or 11

On Windows we use **WSL2**, which runs a real Ubuntu Linux inside Windows. Every command in this course then works the same as on Linux.

### Step 1: Install WSL2 and Ubuntu

Open **PowerShell as Administrator** (Start menu, type PowerShell, right-click, Run as administrator) and run:

```powershell
wsl --install -d Ubuntu
```

Restart your computer when asked. After the restart, an **Ubuntu** window opens. Choose a Linux username and password. You will type this password for `sudo` commands.

Check it worked, in PowerShell:

```powershell
wsl -l -v      # Ubuntu should show VERSION 2
```

### Step 2: Install Docker Desktop

1. Download Docker Desktop for Windows from [docker.com](https://www.docker.com/products/docker-desktop/) and install it with the default options (keep "Use WSL 2" ticked).
2. Open Docker Desktop, go to **Settings → Resources → WSL integration**, turn on **Ubuntu**, and click **Apply & restart**.
3. Open the **Ubuntu** app and check:

```bash
docker run --rm hello-world
```

You should see "Hello from Docker!".

### Step 3: Install VS Code

Download it from [code.visualstudio.com](https://code.visualstudio.com) and install it on Windows. Then open VS Code, go to Extensions, and install the **WSL** extension. From now on, open course folders from the Ubuntu terminal with `code .`

### Step 4: Install everything else inside Ubuntu

Open the **Ubuntu** app and follow the [Linux steps](#linux-ubuntu-2204-or-2404) **1, 3, 4 and 5**. Skip Linux step 2, because Docker Desktop already gives you Docker inside Ubuntu.

> Always run course commands in the **Ubuntu** terminal, not in PowerShell.

---

## macOS

### Step 1: Install Homebrew

Homebrew is the standard package manager for Mac. Open **Terminal** and run:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

At the end, Homebrew prints two or three commands under **Next steps**. Copy and run them, so `brew` works in new terminals. Then check:

```bash
brew --version
```

### Step 2: Install Python, Git, kubectl and kind

```bash
brew install python git kubectl kind jq
python3 --version
git --version
kubectl version --client
kind version
```

### Step 3: Install Docker Desktop

Download Docker Desktop for Mac from [docker.com](https://www.docker.com/products/docker-desktop/). Pick **Apple chip** or **Intel chip** to match your Mac (Apple menu → About This Mac). Install it, open it once, then check:

```bash
docker run --rm hello-world
```

### Step 4: Install VS Code and Ollama

- VS Code: download from [code.visualstudio.com](https://code.visualstudio.com), move it to Applications, then open the Command Palette (Cmd+Shift+P) and run **Shell Command: Install 'code' command in PATH**.
- Ollama: download from [ollama.com/download](https://ollama.com/download), move it to Applications and open it once. A llama icon appears in the menu bar.

```bash
ollama --version
```

---

## Linux (Ubuntu 22.04 or 24.04)

### Step 1: Python, Git and basic tools

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip git curl jq bc ca-certificates
python3 --version     # must be 3.10 or newer
git --version
```

### Step 2: Docker Engine (skip this on Windows/WSL)

```bash
curl -fsSL https://get.docker.com | sudo sh
sudo usermod -aG docker $USER
newgrp docker          # or log out and log back in
docker run --rm hello-world
```

### Step 3: kubectl and kind

```bash
ARCH=$(dpkg --print-architecture)    # amd64 or arm64

# kubectl
curl -LO "https://dl.k8s.io/release/$(curl -Ls https://dl.k8s.io/release/stable.txt)/bin/linux/${ARCH}/kubectl"
sudo install -m 0755 kubectl /usr/local/bin/kubectl && rm kubectl
kubectl version --client

# kind
curl -Lo kind "https://github.com/kubernetes-sigs/kind/releases/latest/download/kind-linux-${ARCH}"
sudo install -m 0755 kind /usr/local/bin/kind && rm kind
kind version
```

### Step 4: Ollama

```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama --version
```

### Step 5: VS Code

On Windows (WSL), skip this: you installed VS Code on Windows in Windows Step 3. On Ubuntu desktop:

```bash
sudo snap install code --classic
```

---

## Everyone: Create a Cluster, Pull a Model and Get the Course Files

Run these in your terminal (the **Ubuntu** app on Windows).

### 1. Set your Git name and email (once)

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

### 2. Create your local Kubernetes cluster

```bash
kind create cluster --name ai-lab
kubectl get nodes        # one node, STATUS Ready
```

You can stop and remove the cluster any time with `kind delete cluster --name ai-lab`, and create it again later.

### 3. Pull the small models used in the course

```bash
ollama pull llama3.2:3b      # about 2 GB, used in most labs
ollama pull llama3.2:1b      # about 1.3 GB, faster, for low-memory laptops
ollama run llama3.2:3b "Say hello in one short sentence"
```

### 4. Get the course files

First make your own copy of the course repo: open [github.com/ravdy/gen-ai-for-devops](https://github.com/ravdy/gen-ai-for-devops) and click **Fork**. You will commit your lab work to your fork as you go.

```bash
git clone https://github.com/<your-github-username>/gen-ai-for-devops.git
cd gen-ai-for-devops

python3 -m venv .venv
source .venv/bin/activate          # run this every time you open a new terminal
pip install -r requirements.txt

cp .env.example .env               # free track works with the defaults
```

### 5. Optional: Node.js (only for the MCP Inspector in Module 7)

- **macOS:** `brew install node`
- **Linux and Windows (inside Ubuntu):**

  ```bash
  curl -fsSL https://deb.nodesource.com/setup_lts.x | sudo -E bash -
  sudo apt install -y nodejs
  ```

Check with `node --version` and `npx --version`.

### 6. Check everything

```bash
bash scripts/check-setup.sh
```

Every line should say `OK`. Fix anything marked `FAIL` using the table below, then run the check again.

---

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `docker: permission denied` (Linux) | Run `sudo usermod -aG docker $USER`, then log out and back in |
| `Cannot connect to the Docker daemon` | Start Docker Desktop (Windows/Mac) or run `sudo systemctl start docker` (Linux) |
| `docker: command not found` inside Ubuntu on Windows | Docker Desktop → Settings → Resources → WSL integration → turn on Ubuntu |
| `kind create cluster` fails or hangs | Make sure Docker is running; give Docker at least 4 GB RAM (Docker Desktop → Settings → Resources) |
| `Error: could not connect to ollama` / connection refused | Mac: open the Ollama app. Linux/WSL: run `ollama serve` in a second terminal |
| `python3 -m venv` fails on Ubuntu | Run `sudo apt install -y python3-venv` |
| `pip install` says "externally-managed-environment" | You forgot the virtual environment: run `source .venv/bin/activate` first |
| `code: command not found` | Windows: install the WSL extension in VS Code. Mac: run "Install 'code' command in PATH" from the Command Palette |
| A model answers very slowly | Use `llama3.2:1b` and close other heavy apps |

**Still stuck?** Post the exact error message and the output of `bash scripts/check-setup.sh` in the course Q&A.
