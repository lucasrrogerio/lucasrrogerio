---
name: generate-agents-md
description: Generates an AGENTS.md file for the project to provide context and instructions for AI coding agents.
---

# Generate AGENTS.md

Your task is to generate or update the `AGENTS.md` file in the root of the current project. 

`AGENTS.md` is a standard, open format for guiding coding agents. It serves as a dedicated, predictable place to provide context and instructions to help AI coding agents work on the project. It complements the `README.md` by containing agent-focused guidance like build steps, tests, conventions, and architectural rules.

## Instructions

1. **Analyze the Project**: Look at the repository files to understand the language, build tools, testing frameworks, code style, and conventions. For example, check `package.json` (JS/TS), `requirements.txt` / `pyproject.toml` (Python), `go.mod` (Go), `pom.xml` / `build.gradle` (Java), `Cargo.toml` (Rust), and workflow files in `.github/`.
2. **Create/Update**: If `AGENTS.md` does not exist, create it at the root of the project. If it exists, update it to reflect the current project state without removing existing, manually defined instructions. For large monorepos, consider creating nested `AGENTS.md` files inside specific packages if necessary.
3. **Include Key Sections**: Ensure the generated `AGENTS.md` includes the following sections (adapted to the specific repository context):
   - **Setup commands**: Commands to install dependencies, run dev servers, build, etc.
   - **Code style**: Rules regarding languages (e.g., TypeScript strict mode), formatting, architectural patterns, and conventions.
   - **Dev environment tips**: Useful commands or workflows for development (e.g., how to run specific scripts or where to find logs).
   - **Testing instructions**: Commands to run tests, and expectations around writing tests for new code.
   - **PR instructions**: Guidelines for commit messages, pre-commit checks, or PR formatting.

## Format Guidelines

- Write in standard Markdown.
- Keep the instructions concise, explicit, and action-oriented (agents parse text, so clear lists and command blocks are best).
- Prioritize providing the exact terminal commands needed (e.g., `pip install`, `cargo build`, `npm test` depending on the project stack).

## Reference Example

> [!IMPORTANT]
> The following is an illustrative example for a TypeScript project. **You MUST adapt the content, setup commands, and code style to match the actual programming language, framework, and tooling of the project you are analyzing.**

```markdown
# AGENTS.md

## Setup commands
- Install deps: `pnpm install`
- Start dev server: `pnpm dev`
- Run tests: `pnpm test`

## Code style
- TypeScript strict mode
- Single quotes, no semicolons
- Use functional patterns where possible

## Dev environment tips
- Use `pnpm run build` to verify the production build locally before pushing.

## Testing instructions
- From the package root you can just call `pnpm test`. The commit should pass all tests before you merge.
- Fix any test or type errors until the whole suite is green.
- Add or update tests for the code you change, even if nobody asked.

## PR instructions
- Title format: [<project_name>] <Title>
- Always run `pnpm lint` and `pnpm test` before committing.
```
