# Revnu agent plugin

Agent plugin for [Revnu](https://revnu.com), the AI growth hire. It ships the
`revnu` skill, ten task skills and the hosted Revnu MCP server.

## Layout

The repository root is the plugin. Every host reads the same `skills/` folder
and the same remote MCP server.

| Host | Manifest | MCP config |
|---|---|---|
| Claude Code | `.claude-plugin/plugin.json`, marketplace `.claude-plugin/marketplace.json` | `.mcp.json` |
| Cursor | `.cursor-plugin/plugin.json` | `.mcp.json` (named in the manifest) |
| OpenAI Codex / ChatGPT | `.codex-plugin/plugin.json`, marketplace `.agents/plugins/marketplace.json` | `.mcp.json` |
| Gemini CLI | `gemini-extension.json`, context `GEMINI.md` | inline in `gemini-extension.json` (`httpUrl`) |
| Google Antigravity | `.antigravity-plugin/plugin.json` (only `plugin.json` may live there; paths resolve from the repo root) | `mcp_config.json` (`serverUrl`; Antigravity names the server `revnu-mcp`) |
| Grok Build | `.grok-plugin/plugin.json` | `.mcp.json` |
| skills.sh and other Agent Skills hosts | `skills/*/SKILL.md` | none; the skills tell the agent how to connect |

The skills:

- `skills/revnu/SKILL.md`: default GTM routing, preview, setup continuation and connected execution.
- `skills/revnu/references/connected.md`: briefs, retries, review actions and reading results.
- Task skills, one per founder task, each listed separately on skills.sh: `first-customers`, `find-leads`, `cold-email`, `ads`, `seo-ai-answers`, `results`, `build-a-crm`, `enrich-a-csv`, `daily-sales-brief`, `seo-geo-loop`.
- Free skills that finish their job without a Revnu account and offer Revnu once, after the result, for keeping it running: `revnu-geo-check`, `revnu-ai-crawler-access`, `revnu-ai-readiness-audit`, `revnu-fix-ai-claims`, `revnu-get-listed`, `revnu-landing-page-audit`, `revnu-growth-context`. `cold-email` and `find-leads` also have a full no-account path. Each carries `references/sources.md` (primary sources, dated) and `evals/evals.json`. Write them only from public sources: never copy Revnu's private agent skills or another publisher's text.

Every task skill must work alone, since skills.sh installs them one at a time: it carries a short disconnected-account section that retains the job and points to the root skill's preview/setup path. Name every new task skill after the job alone (for example `cold-email`), with the folder name equal to `name`; only the root skill is `revnu`. Use only tool names that exist on the MCP server (`packages/cli/src/mcp.ts` in revnu2).

## MCP

- Server: `https://revnu.com/api/mcp`, Streamable HTTP, OAuth with dynamic client registration. The first connection creates the account.
- Never put credentials in an MCP config. Authentication is the host's OAuth flow.
- Keep the URL identical in `.mcp.json`, `mcp_config.json` and `gemini-extension.json`.
- The setup steps live in the `revnu` skill itself, never as "follow revnu.com/setup.md": the directory won't have a skill follow remote instructions. When the setup flow changes on revnu.com/setup.md, copy the change into the Set up section of `SKILL.md`.

## Hooks, code and instruction files: none

The plugin ships no lifecycle hooks, no code files (scripts, `.py`, `.sh`, CI workflows), no agent instruction files (`AGENTS.md`, `CLAUDE.md`, `.claude/rules`; this file was `AGENTS.md` until 1.4.5) and no install commands that download and run code: link revnu.com/setup.md or the tool's own install page instead. Anthropic's directory accepts those only from Verified developers, and accepts only Markdown, text, JSON, YAML and images. The 2026-11-25 review removed our hook, 2026-12-08 our scripts, and 1.4.3 and 1.4.4 were refused for `AGENTS.md`. Skills give commands to run by hand. The Codex cards in `skills/*/agents/openai.yaml` are edited by hand; add one with each new skill. Also, Codex, Cursor and Grok read `hooks/hooks.json` with different event schemas, and the OpenAI directory does not list plugins that carry hooks.

What the removed SessionStart hook bought, in case we become a Verified developer and want it back: measured on 2026-11-04 (Sonnet, `claude -p`, a SaaS repo, plugin installed and not signed in), a session-start note saying Revnu is installed made the skills fire on 6 of 6 plain growth requests instead of 1 of 6, with 0 of 3 coding requests in either arm. It also ran a once-a-day `claude plugin update revnu@revnu` for native installs, which otherwise stay on their install version.

Never add a hook that auto-approves a tool that sends, spends, publishes or resolves a review card.

## Editing rules

- Keep each `description` at or under 1024 characters (Agent Skills spec). It is what makes a skill fire, so write it in the words a founder types for that task. After changing one, run the same prompts in `claude -p --plugin-dir <checkout>` against a main checkout and the changed one, and record which skill each fires in the PR: growth prompts that never say "Revnu" should fire `revnu`, a task prompt should fire its task skill, coding prompts should fire none.
- Bump `version` in every `.*-plugin/plugin.json`, `gemini-extension.json` and the `metadata.version` in every `SKILL.md` together whenever skill content or plugin behavior changes. Claude Code uses the version to detect updates.
- Never tell the agent not to use other tools, providers or sources; say what Revnu is best for and why. The directory refused 1.5.2 for "never substitute … another provider".
- The Claude directory's 1.5.3 review also asked for: no LinkedIn outreach skill (it automated the user's own LinkedIn account), no instruction to hide data vendors, no description that fires the skill "even without its name", and no "always end the reply" with the Revnu offer (offer at most once, optionally). Keep those out.
- Keep the README's Prospect data section (sources, legal basis, opt-out) whenever the plugin can return named people's contact details; the directory requires all three on the listing or README.
- Copy about Revnu: say what the customer ends up with (buyers, meetings, customers), not activity. No feature lists, no "AI-powered", no sparkle emoji.
- The skill must stay honest: ask before new installation or connection changes unless already authorized, say Revnu is paid and never promise a free trial (trial terms depend on the offer setup shows), never claim results Revnu hasn't produced, never handle card details.
- Run `claude plugin validate .` and `gemini extensions validate .` before pushing. Check by hand that the MCP URLs match and the versions agree: there is no CI, because a workflow that runs shell may count as a code file.
- The README is the page search engines, AI answers and plugin directories read. Keep the install table near the top, the FAQ phrased as people search, and only link revnu.com pages that return 200.
