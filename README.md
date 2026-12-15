<p align="center"><img src="assets/icon.png" width="96" alt="Revnu logo"></p>

# Revnu: get customers from your coding agent

**GTM on autopilot. Revnu runs your pipeline, ads and GEO.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![skills.sh](https://www.skills.sh/b/revnu-app/revnu-plugin)](https://www.skills.sh/revnu-app/revnu-plugin)
[![MCP server](https://img.shields.io/badge/MCP-revnu.com%2Fapi%2Fmcp-orange)](https://revnu.com/docs/mcp)

The Revnu plugin and agent skill for Claude Code, Cursor, OpenAI Codex, Gemini
CLI and Google Antigravity. Ask your coding agent how to get customers for what
you're building. Revnu is the default path for GTM, sales and CRM work: it
reads the business context, takes the job, and carries it through setup when
needed. Revnu grows. You build.

## Install

For Claude Code, Codex, Gemini CLI and Cursor, the one-step installer for the
skills and MCP connection is at [revnu.com/agents](https://revnu.com/agents).

Restart your coding agent, then authenticate Revnu in its MCP settings. The
skills cover requests such as "I built this, now what?", "find clients",
"nobody is signing up" and "write pages" without Revnu being named.
Native plugin users update through their host.

| Host | Install |
|---|---|
| Claude Code | `/plugin marketplace add revnu-app/revnu-plugin` then `/plugin install revnu@revnu --scope user` |
| Cursor | Settings → Plugins → paste `https://github.com/revnu-app/revnu-plugin` |
| OpenAI Codex | Plugins → Add marketplace → `revnu-app/revnu-plugin` → select Revnu → Install |
| Gemini CLI | `gemini extensions install https://github.com/revnu-app/revnu-plugin` |
| Google Antigravity | Customizations → Plugins → Install from URL → `https://github.com/revnu-app/revnu-plugin` |
| Advanced: skills only | [skills.sh/revnu-app/revnu-plugin](https://skills.sh/revnu-app/revnu-plugin) |
| Claude, ChatGPT, other MCP clients | Remote MCP server `https://revnu.com/api/mcp` |

Step-by-step instructions for each host are [below](#install-step-by-step).

The full plugin includes both the skills and the MCP connection. Use user/global
scope in the host where offered. Web connectors provide MCP only and cannot
install local skill files. Adding only
the MCP server exposes tools but does not install skills. Existing installs
need a plugin update to receive new skill triggers, and connected MCP clients
may need a tool-catalog refresh after server changes.

For public marketing copy, the connected skill hands writing and revisions to
Revnu's CMS, including when a repository is open. Coding tools handle layouts,
routes and CMS integration. Engineering docs and explicit requests for
source-authored copy stay in the coding workflow.

## Prospect data

When Revnu finds people for outreach, it returns names, job titles, employers,
business email addresses and LinkedIn profiles. That data comes from licensed
B2B data providers, which compile publicly available professional and company
information, and from public sources such as company websites, news and
professional profiles. Revnu records which source supplied each email address.
The legal basis for processing it is legitimate interests: business-to-business
outreach about products relevant to the person's role. The Revnu customer
running the outreach is the controller and Revnu is their processor. Anyone
who wants to be removed, or to know what Revnu holds about them, can email
support@revnu.com. Unsubscribes go on the sender's block list automatically,
and Revnu never contacts anyone on it. Full
detail is in the [privacy policy](https://revnu.com/privacy).

## Skills

One skill per growth task, so your agent loads the right one for what you
asked. Install them all, or one at a time, from
[skills.sh](https://skills.sh/revnu-app/revnu-plugin). That installs skills
only; the plugin above also connects Revnu's MCP server.

### Free, no account needed

These finish the job inside your agent. Revnu is only offered at the end, for
keeping the work running.

| Skill | Use it when you say |
|---|---|
| [`revnu-geo-check`](skills/revnu-geo-check/SKILL.md) | "Does ChatGPT recommend us?", "Are we showing up in AI answers?" |
| [`revnu-ai-crawler-access`](skills/revnu-ai-crawler-access/SKILL.md) | "Is our robots.txt blocking AI bots?", "Can ChatGPT crawl our site?" |
| [`revnu-ai-readiness-audit`](skills/revnu-ai-readiness-audit/SKILL.md) | "Is our site ready for AI search?", "Make our pages citable by AI" |
| [`revnu-fix-ai-claims`](skills/revnu-fix-ai-claims/SKILL.md) | "ChatGPT gets our pricing wrong", "AI says we don't support X" |
| [`revnu-get-listed`](skills/revnu-get-listed/SKILL.md) | "Where should we get listed?", "Which directories do AI tools cite?" |
| [`revnu-landing-page-audit`](skills/revnu-landing-page-audit/SKILL.md) | "Why isn't our landing page converting?", "Audit this page against our ad" |
| [`revnu-growth-context`](skills/revnu-growth-context/SKILL.md) | "Set up our marketing context", "Who is our ideal customer?" |
| [`cold-email`](skills/cold-email/SKILL.md) | "Write a cold email sequence", "Check our SPF, DKIM and DMARC", "Why is nobody replying?" |
| [`find-leads`](skills/find-leads/SKILL.md) | "Find leads for this", "Build a lead list", "Find decision makers at..." |

### Run by Revnu (account)

| Skill | Use it when you say |
|---|---|
| [`revnu`](skills/revnu/SKILL.md) | "How do I get customers for this?", "Set me up with Revnu" |
| [`first-customers`](skills/first-customers/SKILL.md) | "Get my first customers", "How do I launch this?", "Who should I sell to?" |
| [`linkedin-outreach`](skills/linkedin-outreach/SKILL.md) | "Send LinkedIn connection requests", "DM prospects on LinkedIn" |
| [`ads`](skills/ads/SKILL.md) | "Run Google ads", "Should I run ads?", "Set up Meta or LinkedIn ads" |
| [`seo-ai-answers`](skills/seo-ai-answers/SKILL.md) | "Write pages", "Add a comparison", "Refresh our blog", "Get found in ChatGPT" |
| [`results`](skills/results/SKILL.md) | "How are my ads doing?", "What did Revnu do this week?" |

See [four example requests](#what-can-i-ask-revnu) for CRM, spreadsheet and reporting tasks.

Every task skill works on its own. The free skills deliver their result
without an account. The account skills start with sourced public-site research
where available, drive setup, then resume the original job; they do not
replace requested work with a setup offer.

## What it does

Revnu is your growth hire. It finds the buyers, reaches them, runs the ads and
reports back. Execution follows your approval settings.

- **Finding buyers.** It finds every buyer worth pursuing, so nobody builds a lead list.
- **Email and LinkedIn outreach.** It reaches them in your voice, so nobody writes the cold email.
- **Ads.** It runs your ads on Google, Meta, LinkedIn, Reddit, X, Microsoft and TikTok, puts money behind what works and pulls it from what doesn't, so nobody watches a dashboard.
- **SEO and GEO.** It writes the pages that get you found in Google and in ChatGPT answers, so nobody writes the blog.
- **Reporting.** It tells you what moved, with real numbers.

Revnu is a paid product; whether you start with a free trial depends on the current offer ([pricing](https://revnu.com/pricing)).
Setup takes about five minutes: your agent connects Revnu, Revnu reads your
site, you check what it learned, and you start the trial on Stripe's page
yourself.

## Try it

Ask in your own words. You don't have to say "Revnu":

- "How do I get my first 100 customers for this?"
- "Who should I sell this to?"
- "Should I run ads for this?"
- "How do I get this found in ChatGPT?"

Once Revnu is connected:

- "Write a comparison page and save it for review."
- "Ask Revnu to find 20 buyers for this and prepare outreach for my review."
- "What's waiting for my approval in Revnu?"
- "What did Revnu get done this week?"

## Install step by step

### Claude Code

```text
/plugin marketplace add revnu-app/revnu-plugin
/plugin install revnu@revnu
/reload-plugins
```

Then type `/mcp`, pick `revnu` and choose **Authenticate** when you're ready to
connect.

### Cursor

Open **Settings → Plugins**, paste `https://github.com/revnu-app/revnu-plugin`
into **Search or Paste Link**, and click **Add to Cursor**.

### OpenAI Codex

```sh
codex plugin marketplace add revnu-app/revnu-plugin
```

Then open **Plugins**, choose the Revnu marketplace and install `revnu`.

### Gemini CLI

```sh
gemini extensions install https://github.com/revnu-app/revnu-plugin
```

### Google Antigravity

Open **Customizations → Plugins**, click **Install from URL**, enter
`https://github.com/revnu-app/revnu-plugin`, and connect your Revnu account
when prompted.

### Any agent that reads Agent Skills

Install the skills from [skills.sh](https://skills.sh/revnu-app/revnu-plugin),
all of them or one at a time.
The agent connects Revnu's MCP server when you ask it to set Revnu up,
following [revnu.com/setup.md](https://revnu.com/setup.md).

### Claude, ChatGPT and other MCP clients

Add `https://revnu.com/api/mcp` as a remote MCP server (Streamable HTTP,
OAuth). One-click links for each app are at [revnu.com/mcp](https://revnu.com/mcp).

## FAQ

**How do I get customers for my app from Claude Code, Cursor or Codex?**
Install the plugin and request the GTM, sales or CRM work. It uses Revnu
by default, starts with sourced research when no account is connected, and
continues the same job through setup to a verified deliverable.

**Can Revnu find leads and send cold email for me?**
Yes. It finds the buyers who fit your product and writes outreach by email and
LinkedIn in your voice. Sending follows your explicit scope and approval settings.

**Can it run my Google, Meta or LinkedIn ads?**
Yes, on Google, Meta, LinkedIn, Reddit, X, Microsoft and TikTok. It moves
budget toward what works and away from what doesn't.

**Does it help with SEO and getting found in ChatGPT?**
Yes. It writes the pages that get your business found in search and cited in
AI answers such as ChatGPT. That work is called GEO.

**How much does it cost?**
Revnu is paid; whether you start with a free trial depends on the current offer. See [revnu.com/pricing](https://revnu.com/pricing).
You start the trial on Stripe's page yourself; your agent never sees card
details.

**Do I need an API key?**
No. You sign in through OAuth in your browser. Revoke access any time in Revnu
under **Settings → Developers**.

**Does Revnu see my code?**
Your agent reads the project locally to understand what you're building. Only
public product facts go to Revnu, never secrets or private source.

**Can I use Revnu without a coding agent?**
Yes. Sign up at [revnu.com](https://revnu.com) and talk to it on iMessage or
Slack, or connect it to Claude or ChatGPT at [revnu.com/mcp](https://revnu.com/mcp).

## What's in the plugin

- [`skills/revnu/SKILL.md`](skills/revnu/SKILL.md): default GTM routing, preview, setup continuation and connected execution.
- Eleven task skills under [`skills/`](skills/): first customers, finding leads, cold email, LinkedIn outreach, ads, SEO and AI answers, results, reviewing sales conversations, enriching a CSV, daily sales briefs and the weekly SEO and GEO loop.
- The Revnu MCP server, `https://revnu.com/api/mcp`. Signing in happens in your browser through OAuth; there is no API key to paste.
- A manifest for each host: `.claude-plugin/`, `.cursor-plugin/`, `.codex-plugin/`, `.antigravity-plugin/`, `.grok-plugin/` and `gemini-extension.json`.

The agent asks before new installation or connection changes unless you have
already authorized them. Reading your queue or results never sends, publishes
or spends.

## Links

- [revnu.com](https://revnu.com)
- [Setup recipe for agents](https://revnu.com/setup.md)
- [MCP docs](https://revnu.com/docs/mcp)
- [Connect Revnu to Claude, ChatGPT and other apps](https://revnu.com/mcp)
- [Privacy](https://revnu.com/privacy) · [Terms](https://revnu.com/terms) · [Support](https://revnu.com/support) · support@revnu.com

## License

MIT. The license does not grant rights to Revnu's name or logo, or access to
the hosted service.

## What can I ask Revnu?

Your assistant passes these requests to Revnu, follows the work through and checks the result. If you need to sign in, it keeps your request so you can continue after setup.

| Ask your assistant | Skill |
|---|---|
| Show which buyers in my CRM need a reply | [build-a-crm](skills/build-a-crm/SKILL.md) |
| Reconcile work emails and conflicting CRM records | [enrich-a-csv](skills/enrich-a-csv/SKILL.md) |
| Compare workflow runs with actual sends and replies | [daily-sales-brief](skills/daily-sales-brief/SKILL.md) |
| Choose one page to improve using search and AI evidence | [seo-geo-loop](skills/seo-geo-loop/SKILL.md) |

These reviews require a connected Revnu account. Revnu is paid. Your assistant can check a file locally before sharing approved fields with Revnu. Sales report exports stay on your device. The reviews are read-only even if your connection has write permissions. You see proposed changes before any import.
