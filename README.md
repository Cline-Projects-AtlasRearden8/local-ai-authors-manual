# local-ai-authors-manual

Substantive beginner manual teaching authors to use Ollama/local LLMs for writing assistance, editing, KDP metadata generation, and prompt engineering—all offline, no API keys.

**Copyright (c) 2026 Asdale Dynamics, LLC**

## Usage

Copy-paste these commands to get started:

```bash
# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Pull a model suitable for writing assistance
ollama pull llama3.2

# Clone this manual
git clone https://github.com/dylanasdale/local-ai-authors-manual.git

# Begin reading the guides
cd local-ai-authors-manual
```

### Local development

Start a local HTTP server to view the HTML site:

```bash
python3 -m http.server 8000
# Then visit http://localhost:8000 in your browser
```

Or use the included Makefile:

```bash
make serve
```

## What This Manual Covers

- **Writing assistance**: Using local LLMs for brainstorming, outlining, and drafting
- **Editing**: Plain English prompts for improving draft text
- **KDP metadata generation**: Generating book descriptions, keywords, and categories for Amazon KDP
- **Prompt engineering**: Step-by-step guides for effective local-LLM prompts

All content works entirely offline. No API keys. No internet required after model download.

## Contents

- [docs/writing-assistance.md](docs/writing-assistance.md) - Using LLMs for writing help
- [docs/kdp-metadata.md](docs/kdp-metadata.md) - KDP metadata generation
- [site/index.html](site/index.html) - Static HTML site