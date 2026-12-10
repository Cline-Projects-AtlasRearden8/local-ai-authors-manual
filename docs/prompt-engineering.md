# Prompt Engineering for Local LLMs

A practical, plain-English guide to writing effective prompts for Ollama and other local LLMs. No programming background required. All examples work entirely offline.

## Why Learn Prompt Engineering?

Local LLMs are powerful tools, but they respond unpredictably without well-structured prompts. Learning a few patterns helps you get consistent, useful results—whether you're brainstorming, editing, or generating KDP metadata.

## Core Principles

### Be Specific About What You Want

Vague prompts get vague results. Instead of "Tell me about marketing," write "Give me 5 low-cost book marketing ideas for introverted authors."

### Specify the Output Format

Always say what format you want: bullet list, paragraph, table, code block, JSON. This helps the model structure its response for your use.

### Include Constraints

Constraints focus the model's creativity. Examples: "Keep it under 100 words," "No technical jargon," "Use a friendly tone," "Write for complete beginners."

### Iterate

If the first response isn't right, rephrase or add more detail. Think of it as a conversation, not a one-shot command.

## Beginner Prompt Patterns

### Pattern 1: The "Help Me Write" Prompt

```
I need to [TASK] about [TOPIC] for [AUDIENCE]. 

Keep it: [LENGTH CONSTRAINT] words/tone: [TONE]

Return: [OUTPUT FORMAT, e.g., "a single paragraph," "5 bullet points," "a table with 3 columns"]
```

**Example:** "I need to explain show, don't tell about writing for kids ages 8-12. Keep it under 150 words. Tone: encouraging. Return: 3 bullet points with examples."

### Pattern 2: The "Analyze This" Prompt

```
Here's some text I wrote: "[YOUR TEXT]"

Please: [SPECIFIC TASK, e.g., "check for passive voice," "summarize the main points," "rewrite for a younger audience"]

Focus on: [WHAT TO PAY ATTENTION TO]

Follow these rules: [ANY RULES, e.g., "Don't change my core message," "Keep all names and facts accurate"]

Return: [OUTPUT FORMAT]
```

### Pattern 3: The "Creative Brainstorm" Prompt

```
I'm working on [PROJECT TYPE] about [TOPIC]. My goal is [GOAL].

Generate [NUMBER] ideas that:
- Are appropriate for [AUDIENCE]
- Avoid: [THINGS TO AVOID]
- Include: [THINGS TO INCLUDE]

Format each idea as: [FORMAT, e.g., "a one-sentence headline," "a 2-sentence description"]
```

### Pattern 4: The "Role-Playing" Prompt

```
Act as an experienced [ROLE] who has [EXPERIENCE CREDENTIALS]. I'm facing [SITUATION]. 

Help me by: [WHAT YOU WANT HELP WITH]

Consider: [CONSIDERATIONS, e.g., "I'm a beginner," "I have limited time," "I need practical not theoretical advice"]

Respond in: [STYLE, e.g., "plain English," "step-by-step instructions," "with reasoning first"]
```

## Prompt Patterns for Writing Assistance

### Brainstorming Chapter Titles

```
I'm writing a [GENRE] book about [TOPIC]. My target audience is [AUDIENCE].

Generate [NUMBER] chapter titles that:
- Are compelling and memorable
- Hint at the content without giving away spoilers
- Appeal to [AUDIENCE]
- Feel fresh and original

Return: [FORMAT, e.g., "a numbered list," "a bulleted list"]
```

### Developing a Character Profile

```
I'm creating a character for my [GENRE] book. Here's what I know so far:

[YOUR NOTES ON THE CHARACTER SO FAR]

Based on this, please fill in these details:
- Full name and a meaningful nickname
- Age and generation
- Occupation or daily role
- One core motivation driving their actions
- One fear or vulnerability
- A distinctive habit or mannerism

Keep the tone consistent with [GENRE]. Return as a structured profile.
```

### Writing a Scene

```
I need to write a scene where [CHARACTER NAME] [SITUATION]. 

Set the scene with:
- Location and atmosphere
- Sensory details (what can be seen, heard, smelled, felt)
- Subtext—what characters aren't saying directly
- Conflict or tension in the moment

Write in [GENRE] style, appropriate for [AGE GROUP]. Keep it to [WORD COUNT] words maximum. Show, don't tell.
```

## Prompt Patterns for Editing

### The "Big Picture Edit"

```
Here's a draft section of my book:

"[YOUR DRAFT TEXT]"

Please review this for:
- Overall coherence and flow
- Any plot holes or inconsistencies (if applicable)
- Pacing—does this section drag or move too fast?
- Alignment with the tone established in earlier chapters

Return: [SPECIFIC FEEDBACK REQUESTED, e.g., "a 3-bullet summary of what works," "a list of scenes that need rewriting," "the single most important improvement"]
```

### The "Line Edit"

```
Please line-edit this paragraph for clarity and impact:

"[YOUR PARAGRAPH]"

Focus on:
- Removing wordiness and redundant phrases
- Strengthening weak verbs
- Improving rhythm and readability
- Preserving your exact meaning and voice

Return only the improved paragraph, no analysis or commentary.
```

## Advanced Patterns (Optional)

### Few-Shot Prompting

If you want very consistent results, include 1-2 examples of the desired output format:

```
Here's the format I want:

Example 1:
Input: "Make this sentence punchier."
Original: "He was very angry about the decision."
Result: "He fumed at the decision."

Example 2:
Input: "Make this sentence punchier."
Original: "She was very sad to leave."
Result: "She lingered at the departure gate, reluctant to go."

Now do this:
Input: "Make this sentence punchier."
Original: "[YOUR SENTENCE]"
Result:
```

### Constraint-Based Refinement

Add these constraints to any prompt:

- "Use no more than X words"
- "Avoid these words: [list]"
- "Maintain a [F]lesch-Kincaid grade level of X"
- "Write at an [elementary/middle/high school/college] reading level"

## Workflow: Your Prompt Engineering Routine

### Quick Prompt Session (3-5 minutes)

1. Open your terminal
2. Start Ollama: `ollama serve`
3. Run a pattern prompt from above, filling in your specifics
4. Read the response
5. Iterate by rephrasing if needed
6. Save any good responses to your draft file

### Focused Prompt Session (15-30 minutes)

1. Start Ollama
2. Identify the specific writing task you want help with
3. Choose the appropriate prompt pattern
4. Fill in all the placeholders with your project-specific details
5. Run the prompt and review all responses
6. Select the best elements from each response
7. Apply to your work and note what worked well for next time

### Documenting What Works

After each session, note:
- The exact prompt you used (copy-paste it)
- What you liked/disliked about the response
- Any modifications you made for next time

This creates your personal "prompt library" that gets better over time.

## Troubleshooting Guide

### "The model keeps giving me the same unhelpful response"

- Add: "If your response is X, try Y instead"
- Change the model: `ollama run phi3` vs `ollama run llama3.2`
- Add constraints you haven't tried yet
- Include an example of what you DON'T want

### "The response is too long/short"

- Add length constraints: "Keep under 100 words" or "At least 300 words"
- Specify the exact format needed
- Break the task into smaller prompts

### "I don't get consistent results between runs"

- Set the temperature (if your model supports it): `ollama run --temperature 0.3 llama3.2`
- Use more specific constraints
- Include examples in your prompt (few-shot prompting)
- Document your best prompts for repetition

### "I don't understand my task"

- Rephrase using simpler language
- Break the task into 2-3 smaller prompts
- Include an "output format" specification
- Act as a role: "Act as a writing coach with 15 years experience..."

---

*Part of the local-ai-authors-manual project. Copyright (c) 2026 Asdale Dynamics, LLC.*

## Additional Prompt Patterns

### The " continue writing" Prompt

```
I was writing a scene where [CHARACTER NAME] was [SITUATION]. I got stuck. Please continue the scene in the same style and tone.

Consider:
- The character's emotional state at this point
- What plot point needs to be advanced
- The setting and current action
- Any dialogue that should continue naturally

Keep it to [WORD COUNT] words. Write in [GENRE] style.
```

### The " critique my writing" Prompt

```
Here's a piece of my writing:

"[YOUR TEXT]"

Please critique this for:
- Strengths what works well
- Areas for improvement
- Specific, actionable suggestions
- Preserve what's already working

Be constructive and kind. Return as: [FORMAT, e.g., "3 strengths and 3 improvements," "a numbered list"]
```

## Prompt Library Starter

Here are 5 prompts you can use right now. Copy each one, fill in the brackets, and run with your Ollama model.

### 1. Book Description Blurb
```
I've written a [GENRE] book. Here's my overview: [YOUR OVERVIEW]

Write a compelling Amazon KDP book description in 150-200 words. Hook the reader in the first sentence, establish the core premise, highlight what makes this book unique, and end with a call-to-action for buyers. Keep the tone appropriate for [TARGET READER]. No spoilers.
```

### 2. Chapter Title Ideas
```
I'm writing a [GENRE] book about [TOPIC] for [AUDIENCE].

Generate 8 chapter titles that are compelling and memorable. Each title should hint at the content without giving away spoilers. Appeal to [AUDIENCE]. Format as a numbered list.
```

### 3. Scene Critique
```
Here's a scene I wrote: [YOUR SCENE TEXT]

Please review this scene for:
- Overall coherence and flow
- Whether the setting is clearly established
- If the character's emotions come through naturally
- Any pacing issues (does this section drag or move too fast)
- One specific suggestion for improvement

Return your feedback as 3 bullet points.
```

### 4. Character Motivation
```
I'm creating a character for my [GENRE] book. Here's what I know:

[YOUR NOTES ON THE CHARACTER]

Please help me develop their core motivation—the deep, driving reason behind their main actions in the story. Consider:
- Their background and experiences
- What they want most
- What they fear most
- What would make them most compelling to readers

Keep the tone consistent with [GENRE]. Return as a short paragraph.
```

### 5. Keyword Generation
```
Based on this book description: [YOUR DESCRIPTION OR OVERVIEW]

Generate 7 Amazon KDP backend keywords people might search for when looking for this type of book. Mix genre tropes, themes, and reader demographics. Return as a simple comma-separated list. No quotes, no explanations.
```
