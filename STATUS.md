# Status: local-ai-authors-manual

## What Was Built

A substantive beginner manual teaching authors to use Ollama/local LLMs for writing assistance, editing, KDP metadata generation, and prompt engineering—all offline, no API keys.

### Documentation (3 guides, 3089+ words total)

- **docs/writing-assistance.md** (648 words) - Using local LLMs for brainstorming, outlining, and drafting with copy-paste prompt templates
- **docs/kdp-metadata.md** (795 words) - Generating Amazon KDP book descriptions, keywords, and categories entirely offline
- **docs/prompt-engineering.md** (1646 words) - Practical prompt patterns for writing assistance, editing, and troubleshooting

### Static HTML Site

- **site/index.html** - Three-guide overview page with direct links to each Markdown doc, with CSS styling for readability

### Supporting Files

- **README.md** - Project overview with Usage section containing copy-paste commands and local development instructions
- **LICENSE** - MIT license with exact copyright: "Copyright (c) 2026 Asdale Dynamics, LLC"
- **idea.md** - Idea definition with VERDICT: BUILD, concrete problem, specific group, workarounds, and why this wins
- **tests/test_docs.py** - 10 offline pytest tests verifying doc content, word counts, HTML links, license format, and README usage section

## How to Run It

### Prerequisites

- [Ollama installed](https://ollama.com) on your computer
- `git clone` this repository

### Quick Start (copy-paste commands)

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
# Then visit http://localhost:8000 in your browser
```

### Read the Markdown docs

```bash
cat docs/writing-assistance.md
cat docs/kdp-metadata.md
cat docs/prompt-engineering.md
```

### Run the automated tests

```bash
python3 -m pytest tests/ -v
# All 10 tests should pass
```

## Verification Results

- [x] idea.md created with VERDICT: BUILD and all labeled lines filled with specifics
- [x] README.md has Usage section with copy-paste commands
- [x] 3+ documentation docs (3 guides) with 3089+ combined words
- [x] No stubs, TODOs, or placeholder content in code/tests
- [x] MIT LICENSE file with exact copyright line: "Copyright (c) 2026 Asdale Dynamics, LLC"
- [x] Asdale Dynamics, LLC credited in README.md
- [x] Automated tests (pytest) that pass offline — all 10/10 passed
- [x] Static HTML site generated with working local links
- [x] Git initialized with plain commit message (no co-author trailers)
- [x] No .github/workflows files created
- [x] No secrets, API keys, or personal data in any files

## Known Gaps

- Static HTML site currently only has an overview page; individual doc-to-HTML conversion could be added
- No Docker configuration for one-command local deployment
- No GitHub Actions (intentionally avoided per project scope)
- Prompt library in prompt-engineering.md could be expanded with more user-contributed patterns
- KDP category ID verification data not included (users should verify at KDP's official site)
- Makefile `serve` target works but could accept port as variable

## Who This Is For

- Beginner authors who want to use AI for writing assistance without API costs or privacy concerns
- Healthcare workers, legal professionals, and business owners who must keep their work confidential
- Educators and trainers teaching local-LLM workshops for writers
- Anyone who wants offline, key-free AI assistance for book writing and publishing

## Project Lead

**Dylan Asdale** - Registered nurse turned AI author and founder of Asdale Dynamics, LLC (Indiana, formed Oct 2026). The Massive AI Manual and hub site dylanascale.github.io explain AI "like a friend would": plain English, step by step, never condescending.

**Focus**: Beginner-friendly AI education, books and guides, and practical tools that the LLC can publish or sell.