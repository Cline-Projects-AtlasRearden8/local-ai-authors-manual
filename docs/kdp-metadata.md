# KDP Metadata Generation with Local LLMs

Generate Amazon KDP book descriptions, keyword lists, and category recommendations entirely offline using local LLMs. No API keys. No data sent to Amazon or anyone else.

## Why Generate KDP Metadata Locally?

- **Privacy**: Your book concept, synopsis, and target audience stay on your machine.
- **Speed**: No round-trip to APIs—responses come instantly from your local model.
- **Cost**: Free after Ollama installation. No per-token charges.
- **Customization**: Tweak prompts until the metadata fits your exact vision.

## Prerequisites

- Ollama installed and running
- A model pulled: `ollama pull llama3.2` or `ollama pull mixtral`
- Ollama serving: `ollama serve`

## Generating a Book Description

### The Basic Prompt

```
I've written a [GENRE] book with the working title "[TITLE]". Here's a brief overview:

[YOUR OVERVIEW OR NOTES]

Please generate a compelling Amazon KDP book description in 150-200 words that:
- Hooks the reader in the first sentence
- Establishes the core conflict or premise
- Highlights what makes this book unique
- Ends with a call-to-action for buyers

Use language appropriate for [TARGET READER]. Do not include spoilers. Format as a single paragraph block suitable for KDP.
```

### Example Workflow

```bash
# Start Ollama if not already running
ollama serve

# Run the prompt
ollama run llama3.2 "
I've written a cozy mystery book with the working title 'The Tea Shop Murders'. Here's a brief overview:

A small-town tea shop owner discovers a regular customer has been murdered. Using her knowledge of teas and her talent for listening, she decides to investigate the murder herself, navigating small-town suspicions and red herrings.

Please generate a compelling Amazon KDP book description in 150-200 words that:
- Hooks the reader in the first sentence
- Establishes the core conflict or premise
- Highlights what makes this book unique
- Ends with a call-to-action for buyers

Use language appropriate for readers who enjoy cozy mysteries and Agatha Christie. Do not include spoilers. Format as a single paragraph block suitable for KDP.
"
```

## Generating Keywords

### The Keyword Prompt

```
Based on this book description:

[YOUR DESCRIPTION OR OVERVIEW]

Generate 7 Amazon KDP backend keywords that people might search for when looking for this type of book. Include a mix of:
- Specific book tropes and themes
- Genre indicators
- Reader demographics

Return as a simple comma-separated list, no quotes, no explanations.
```

### Example

```bash
ollama run llama3.2 "
Based on this book description:

A cozy mystery about a tea shop owner who investigates a murder in her small town. The story combines amateur sleuthing with tea culture, featuring a brilliant but unconventional protagonist who uses her knowledge of tea properties to uncover clues.

Return 7 Amazon KDP backend keywords as a simple comma-separated list, no quotes, no explanations.
"
"
```

## Selecting Categories

### The Category Prompt

```
Here's my book: [YOUR BOILERPLATE DESCRIPTION INCLUDING GENRE, TONE, AND TARGET AUDIENCE]

Please recommend the top 3 most relevant Amazon categories for KDP, with justification for each. Include the category ID numbers if possible. Format as a bullet list with category name and ID.
```

## Workflow: End-to-End KDP Metadata Generation

### Step 1: Prepare Your Notes

Spend 10 minutes jotting down:
- Genre (e.g., "cozy mystery," "hard science fiction")
- Target reader (e.g., "fans of Agatha Christie, readers who like small-town settings")
- Key themes or tropes
- Your book's unique angle
- Working title and brief overview

### Step 2: Generate Description

Use the basic prompt above, filling in your genre, title, and overview.

### Step 3: Generate Keywords

Use the keyword prompt with your book description or overview.

### Step 4: Select Categories

Use the category prompt with your boilerplate description.

### Step 5: Review and Refine

- Read the generated description aloud. Does it sound like your book?
- Check that keywords are relevant but not so specific that no one searches for them.
- Category selection: Verify the categories actually exist in KDP's dropdown.

### Step 6: Apply to KDP

When you upload to KDP, copy:
- The generated description into the "Description" field
- The keywords into the "Keywords" field
- The selected categories into the KDP category dropdown

## Troubleshooting

### Generated description is too long/short

Adjust your prompt: "Keep it exactly 180 words" or "Make it exactly 150 words."

### Keywords are too generic

Be more specific in your description prompt: include exact tropes, settings, or character types.

### Model gives category IDs that don't exist

Ask for "category names only" or verify IDs at KDP's official resource page.

### Responses feel generic

Add more details to your input: specific settings, unique character traits, particular emotional tones.

---

*Part of the local-ai-authors-manual project. Copyright (c) 2026 Asdale Dynamics, LLC.*