# Writing Assistance with Local LLMs

Welcome to the writing assistance guide. This section teaches you how to use Ollama and local LLMs to help with your writing projects—completely offline, with no API keys required.

## Why Use Local LLMs for Writing?

- **Privacy**: Your manuscript never leaves your computer. This is essential for healthcare workers, legal professionals, and anyone with confidential material.
- **Cost**: Once you have Ollama installed, there are no per-token fees.
- **Control**: You decide which model to use, how to prompt it, and when it's available.
- **Reliability**: Works even without internet access.

## Installing Ollama for Writing

1. Download Ollama from <https://ollama.com>
2. Install it on your computer
3. Pull a model good for writing:

```bash
ollama pull llama3.2
```

Or for more creative writing:

```bash
ollama pull mixtral
```

## Basic Workflow

### Step 1: Start Ollama

```bash
ollama serve
```

### Step 2: Test Your Model

```bash
ollama run llama3.2 "Explain show, don't tell in one paragraph."
```

### Step 3: Use Your Model for Writing Tasks

Here are common writing tasks and prompt templates you can copy directly.

## Prompt Templates You Can Use Today

### Brainstorming Chapter Titles

```
I'm writing a book about [TOPIC]. Generate 10 chapter titles that would appeal to [TARGET AUDIENCE]. Keep them concise and compelling. Do not include any filler or generic advice.
```

### Developing Character Backstories

```
I'm writing a scene where my character [CHARACTER NAME] faces [SITUATION]. Generate a 3-paragraph backstory that explains why they respond this way. Keep it emotionally consistent with the character's established traits.
```

### Improving a Sentence

```
Please improve this sentence for clarity and flow while preserving my exact meaning:

"[YOUR SENTENCE HERE]"

Focus on: [SPECIFIC FOCUS, e.g., "reducing word count," "removing passive voice," "making the tone more conversational"]

Do not rewrite the core message—just polish it.
```

### Outlining a Book Section

```
I'm writing a book about [TOPIC]. Create a detailed outline for the section titled "[SECTION TITLE]". Include:
- Key points to cover
- Anecdotes or examples that would illustrate each point
- Logical flow between subsections

Keep the tone appropriate for [TARGET AUDIENCE].
```

## Editing with Local LLMs

### The "Polish My Paragraph" Prompt

```
Here's a paragraph I wrote:

"[YOUR PARAGRAPH]"

Please polish it for clarity, flow, and engagement. Keep my exact meaning and voice. Do not make it more formal unless I ask. Return only the polished paragraph, no commentary.
```

### The "Cut the Fluff" Prompt

```
Here's text I need to tighten:

"[YOUR TEXT]"

Remove unnecessary words and phrases while keeping the core message. Aim for 20% reduction in length. Return only the tightened text, no analysis.
```

## Common Workflow Patterns

### Morning Brainstorming (5 minutes)

1. Start Ollama: `ollama serve`
2. Run a quick prompt: `ollama run llama3.2 "Give me 5 interesting angles on [YOUR TOPIC]"`
3. Capture any gems that resonate
4. Stop the model when done

### Evening Polish Session (15 minutes)

1. Start Ollama
2. Paste your day's writing into a prompt
3. Use the "Polish My Paragraph" template
4. Accept or reject suggestions
5. Save your version

## Troubleshooting

### Model feels too formal or too casual

Swap models! Different models have different personalities:

- `llama3.2` - balanced, good for most writing tasks
- `mixtral` - more creative, good for brainstorming
- `phi3` - faster, good for quick prompts

### Responses are repetitive

Try rephrasing your prompt or adding: "Use a different approach than your previous response."

### No response from Ollama

Make sure `ollama serve` is running. Check that your model was pulled successfully with `ollama list`.

## Keeping Your Work Private

Never share your actual manuscript drafts in online prompts. Always use the local Ollama setup described here. Your writing stays on your machine, period.

---

*Part of the local-ai-authors-manual project. Copyright (c) 2026 Asdale Dynamics, LLC.*