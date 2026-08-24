---
name: create-skill
description: Scaffolds a new skill following the Agent Skills specification. Use this when the user asks to create a new skill or extract a task into a reusable skill.
---

# `create-skill` Instruction Guide

This skill helps you generate new skills according to the Agent Skills specification. Do not write the skill files manually from scratch. Instead, follow this precise workflow to gather domain context, determine the appropriate structure, and scaffold the boilerplate.

## 1. Context Gathering Phase

Before generating anything, you must ask the user a structured set of questions to define the skill's purpose and specific details. 

Ask the following questions (or ensure you have the answers from recent conversation):
1.  **Name & Description**: What is the skill name (lowercase, numbers, hyphens only, max 64 chars) and description?
    - **CRITICAL REQUIREMENT**: The description MUST start with "Use when..." and ONLY describe triggering conditions or symptoms. **NEVER** summarize the skill's process or workflow in the description. Example: "Use when tests have race conditions."
2.  **Domain Context**: What is the exact sequence of steps that worked?
3.  **Gotchas**: What are the common pitfalls, environment-specific facts, or edge cases that defy reasonable assumptions? (This is the most valuable part of a skill).

*Do not skip this phase. Ground the skill in real expertise rather than generic LLM knowledge.*

## 1.5 Token Efficiency & Formatting Rules
When writing the skill, you must optimize for discovery and context limits:
- **Keep it concise**: Aim for under 500 words for the entire skill if possible.
- **Don't repeat**: Don't provide multiple examples of the same pattern; one excellent example is better than five mediocre ones.
- **Cross-reference**: Reference other skills instead of repeating their workflows.
- **Progressive Disclosure**: Push heavy content to optional directories so agents load them on-demand:
  - `scripts/`: Executable code/tools that agents can run (e.g. `scaffold.py`). Must be self-contained and handle edge cases gracefully.
  - `references/`: Additional documentation that agents can read when needed (e.g. `REFERENCE.md`, `FORMS.md`). Keep these files focused.
  - `assets/`: Static resources like templates, diagrams, or schemas.

## 2. Pattern Selection Phase

Once you have the core content, ask the user which formatting patterns should be included in the `SKILL.md` body to best present the information:
-   **Gotchas**: A dedicated section for non-obvious corrections and pitfalls.
-   **Checklists**: An explicit `[ ]` checklist for tracking progress in multi-step workflows.
-   **Validation loops**: Instructions for the agent to validate its own work before proceeding.
-   **Templates**: Formatted templates for output generation (e.g., Markdown reports).

## 3. Scaffolding Phase

Use the included Python script to generate the folder structure and valid YAML frontmatter.

```bash
python scripts/scaffold.py --name "skill-name" --description "Your gathered description"
```
*Optional flags*: `--license "Your License"` and `--compatibility "Your requirements"`

The script will validate the name and description and create:
- `skills/<skill-name>/SKILL.md` (with frontmatter)
- `skills/<skill-name>/scripts/`
- `skills/<skill-name>/references/`
- `skills/<skill-name>/assets/`

## 4. Content Generation Phase

Finally, populate the generated `SKILL.md` body (below the YAML frontmatter) with the domain context gathered in Step 1.
Use the patterns selected in Step 2 to format the instructions clearly.

*Keep the main `SKILL.md` under 500 lines. Move large reference material or complex code into the generated `references/` or `scripts/` directories respectively.*
