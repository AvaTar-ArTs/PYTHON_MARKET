# Notion Workers — Combined Reference & Business Guide

> **Generated:** April 10, 2026
> **Merged from:** Root project + worker project (AGENTS.alpha.md, AGENTS.md, CLAUDE.md, README.md, package.json, tsconfig.json, workers.json, src/index.ts, examples, docs)

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Notion Worker Quickstart](#2-notion-worker-quickstart)
3. [Worker & Capability API (Complete)](#3-worker--capability-api-complete)
   - [Agent Tools](#31-agent-tools)
   - [Syncs](#32-syncs)
   - [Automations](#33-automations)
   - [OAuth](#34-oauth)
4. [Build, Test & Deploy](#4-build-test--deploy)
5. [Workers CLI — Complete Command Reference](#5-workers-cli--complete-command-reference)
6. [Debugging & Monitoring](#6-debugging--monitoring)
7. [Coding Style & Conventions](#7-coding-style--conventions)
8. [Configuration Reference](#8-configuration-reference)
9. [Example Workers](#9-example-workers)
10. [Notion Agents & Templates — Business Analysis](#10-notion-agents--templates--business-analysis)

---

## 1. Project Overview

A **worker** is a small Node/TypeScript program hosted by Notion that registers capabilities (third-party data syncs, custom agent tools, custom automations) to extend Notion. The worker lives in `src/index.ts` and exports a single `Worker` instance.

### Project Structure
- `src/index.ts` — defines the worker and capabilities
- `.examples/` — focused samples (sync, tool, automation, OAuth)
- `docs/` — screenshots and business documentation
- `dist/` — generated build output
- `workers.json` — CLI config (generated)

### Prerequisites
- Node >= 22
- npm >= 10.9.2

### Dependencies
```json
{
  "dependencies": {
    "@project-ajax/sdk": ">=0.0.0"
  },
  "devDependencies": {
    "@project-ajax/cli": ">=0.0.0",
    "@types/node": "^22.9.0",
    "tsx": "^4.20.6",
    "typescript": "^5.8.0"
  }
}
```

### TypeScript Configuration
```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "nodenext",
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "moduleResolution": "nodenext"
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

### Glossary
- **Worker:** The Node/TypeScript program you deploy, defined in `src/index.ts`.
- **Capability:** A named sync, tool, automation, or OAuth definition registered on a worker.
- **Secret:** A key/value stored with `npx workers secrets`, exposed as environment variables (e.g., `process.env.SECRET_NAME`). Use `KEY=VALUE` pairs when setting secrets.

---

## 2. Notion Worker Quickstart

```shell
npm init @project-ajax@latest
cd my-worker
npm install
```

Connect to a Notion workspace and deploy:

```shell
npx workers deploy
# or target a specific environment:
npx workers deploy --env=dev
```

Run the sample sync to create a database:

```shell
npx workers exec tasksSync
```

### Minimal Worker

```ts
import { Worker } from "@project-ajax/sdk";

const worker = new Worker();
export default worker;
```

---

## 3. Worker & Capability API (Complete)

`@project-ajax/sdk` provides `Worker`, schema helpers, and builders; `@project-ajax/cli` powers `npx workers ...`.

### Capability Availability

| Capability | Availability |
|------------|--------------|
| Agent tools | Generally available |
| OAuth (user-managed) | Generally available |
| OAuth (Notion-managed) | Private alpha |
| Syncs | Private alpha |
| Automations | Private alpha |

All `execute` handlers receive a Notion SDK client in the second argument as `context.notion`.

---

### 3.1 Agent Tools

Tools are callable by Notion custom agents. A worker with one or more tools is attachable to Notion agents. Each `tool` becomes a callable function for the agent:
- `title` and `description` are used both in the Notion UI and as a helpful description to your agent.
- `schema` specifies what data the agent must supply.

```ts
import { Worker } from "@project-ajax/sdk";

const worker = new Worker();
export default worker;

worker.tool("sayHello", {
	title: "Say Hello",
	description: "Return a greeting",
	schema: {
		type: "object",
		properties: { name: { type: "string" } },
		required: ["name"],
		additionalProperties: false,
	},
	execute: ({ name }, _context) => `Hello, ${name}`,
});
```

#### Tool with Input & Output Schemas

```ts
worker.tool<
	{ query: string | null; limit: number | null },
	{ results: string[] }
>("myTool", {
	title: "My Tool",
	description: "Search for items by keyword or ID",
	schema: {
		type: "object",
		properties: {
			query: {
				anyOf: [{ type: "string" }, { type: "null" }],
				description: "The search query",
			},
			limit: {
				anyOf: [{ type: "number" }, { type: "null" }],
				description: "Maximum number of results",
			},
		},
		required: ["query", "limit"],
		additionalProperties: false,
	},
	outputSchema: {
		type: "object",
		properties: {
			results: {
				type: "array",
				items: { type: "string" },
			},
		},
		required: ["results"],
		additionalProperties: false,
	},
	execute: async (input, { notion: _notion }) => {
		const { query: _query, limit: _limit = 10 } = input;
		const results: string[] = [];
		return { results };
	},
});
```

---

### 3.2 Syncs

Syncs create or update a Notion database from your source data.

> **Note:** Syncs are in private alpha.

#### Basic Sync (Replace Mode)

The simplest sync returns all data that should be copied on each run. Notion will delete stale rows (rows not returned) after each run.

```ts
import * as Builder from "@project-ajax/sdk/builder";
import * as Schema from "@project-ajax/sdk/schema";

worker.sync("tasksSync", {
	primaryKeyProperty: "ID",
	schema: {
		defaultName: "Tasks",
		properties: {
			Name: Schema.title(),
			ID: Schema.richText(),
		},
	},
	execute: async (_state, { notion }) => ({
		changes: [{
			type: "upsert",
			key: "1",
			properties: {
				Name: Builder.title("Write docs"),
				ID: Builder.richText("1"),
			},
		}],
		hasMore: false,
	}),
});
```

#### Sync Strategy (`mode`)

| Mode | Best For | Behavior |
|------|----------|----------|
| `replace` | Smaller datasets (<10k) | Each cycle must return the full dataset. Stale rows are deleted. |
| `incremental` | Large datasets (>10k) | Returns only changes. Deletions must be explicit. State persists between cycles. |

Syncs run in a "sync cycle": a back-to-back chain of `execute` calls that starts at a scheduled trigger and ends when an execution returns `hasMore: false`.

**Schedule:** By default, syncs run every 30 minutes. Set `schedule` to an interval like `"15m"`, `"1h"`, `"1d"` (min `"1m"`, max `"7d"`), or `"continuous"` to run as fast as possible.

#### Paginated Sync (Replace Mode)

```ts
worker.sync("paginatedSync", {
	mode: "replace",
	primaryKeyProperty: "ID",
	schema: {
		defaultName: "Records",
		properties: { Name: Schema.title(), ID: Schema.richText() },
	},
	execute: async (state, { notion }) => {
		const page = state?.page ?? 1;
		const pageSize = 100;
		const { items, hasMore } = await fetchPage(page, pageSize);
		return {
			changes: items.map((item) => ({
				type: "upsert",
				key: item.id,
				properties: {
					Name: Builder.title(item.name),
					ID: Builder.richText(item.id),
				},
			})),
			hasMore,
			nextState: hasMore ? { page: page + 1 } : undefined,
		};
	},
});
```

**How pagination works:**
1. Return a batch of changes with `hasMore: true` and a `nextState` value
2. The runtime calls `execute` again with that state
3. Continue until you return `hasMore: false`
4. At the start of the next cycle, Notion calls `execute` with `state` undefined

**State types:** The `nextState` can be any serializable value — a cursor string, page number, timestamp, or complex object. Type your execute function's `state` to match.

#### Incremental Sync (with Deletes)

```ts
worker.sync("incrementalSync", {
	primaryKeyProperty: "ID",
	mode: "incremental",
	schema: {
		defaultName: "Records",
		properties: { Name: Schema.title(), ID: Schema.richText() },
	},
	execute: async (state, { notion }) => {
		const { upserts, deletes, nextCursor } = await fetchChanges(state?.cursor);
		return {
			changes: [
				...upserts.map((item) => ({
					type: "upsert",
					key: item.id,
					properties: {
						Name: Builder.title(item.name),
						ID: Builder.richText(item.id),
					},
				})),
				...deletes.map((id) => ({ type: "delete", key: id })),
			],
			hasMore: Boolean(nextCursor),
			nextState: nextCursor ? { cursor: nextCursor } : undefined,
		};
	},
});
```

**Delete markers:**
```ts
changes: [
	{ type: "upsert", key: item.id, properties: { ... } },
	{ type: "delete", key: deletedId },
]
```

#### Pagination Best Practices
- Always use pagination, when available. Returning too many changes in one execution will fail.
- Start with batch sizes of ~100 changes.
- `mode=replace` is simpler, and fine for smaller syncs (<10k).
- Use `mode=incremental` when the sync could return a lot of data (>10k), e.g., for SaaS tools like Salesforce or Stripe.
- When using `mode=incremental`, emit delete markers as needed if easy to do.

#### Relations

Two syncs can relate to one another using `Schema.relation(relatedSyncKey)` and `Builder.relation(primaryKey)` entries inside an array.

```ts
worker.sync("projectsSync", {
	primaryKeyProperty: "Project ID",
	schema: {
		defaultName: "Projects",
		properties: {
			"Project Name": Schema.title(),
			"Project ID": Schema.richText(),
		},
	},
	execute: async () => {
		return {
			changes: [{
				type: "upsert" as const,
				key: "project-1",
				properties: {
					"Project Name": Builder.title("Example Project"),
					"Project ID": Builder.richText("project-1"),
				},
			}],
			hasMore: false,
		};
	},
});

worker.sync("tasksSync", {
	primaryKeyProperty: "Task ID",
	schema: {
		defaultName: "Tasks",
		properties: {
			Title: Schema.title(),
			ID: Schema.richText(),
			Project: Schema.relation("projectsSync", {
				twoWay: true,
				relatedPropertyName: "Tasks",
			}),
		},
	},
	execute: async () => {
		const tasks = fetchTasks();
		const changes = tasks.map((task) => ({
			type: "upsert" as const,
			key: task.id,
			properties: {
				Title: Builder.title(task.title),
				ID: Builder.richText(task.id),
				Project: [Builder.relation(task.projectId)],
			},
		}));
		return { changes, hasMore: false };
	},
});
```

---

### 3.3 Automations

Automations run from Notion database buttons or automations.

> **Note:** Automations are in private alpha.

```ts
worker.automation("sendWelcomeEmail", {
	title: "Send Welcome Email",
	description: "Runs from a database automation",
	execute: async (event, { notion }) => {
		const { pageId } = event;
		console.log("Triggered for page", pageId);
	},
});
```

#### Full Automation Example

```ts
type RichTextProperty = {
	type: "rich_text";
	rich_text: Array<{ plain_text: string }>;
};

worker.automation("questionAnswerAutomation", {
	title: "Question Answer Automation",
	description: "Reads questions from database pages and updates them with answers",
	execute: async (event, { notion }) => {
		const { pageId, pageData } = event;
		const emailProperty = pageData?.properties?.Email as RichTextProperty | undefined;

		let emailValue = "";
		if (emailProperty?.type === "rich_text") {
			emailValue = emailProperty.rich_text.map((rt) => rt.plain_text).join("");
		}

		if (!emailValue || !pageId) {
			return;
		}

		await sendEmail(emailValue);

		await notion.pages.update({
			page_id: pageId,
			properties: {
				EmailSent: { checkbox: true },
			},
		});
	},
});

async function sendEmail(email: string): Promise<void> {
	console.log(`Sending email to ${email}`);
}
```

---

### 3.4 OAuth

OAuth capabilities let your worker access third-party APIs.

#### Notion-Managed Provider (Private Alpha)

Notion owns the OAuth app credentials and the backend has pre-configured provider settings.

```ts
const googleAuth = worker.oauth("googleAuth", {
	name: "google-calendar",
	provider: "google",
});
```

#### User-Managed Provider (Generally Available)

You own the OAuth app credentials. Keep client credentials in worker secrets and read them from `process.env`.

```ts
const myCustomAuth = worker.oauth("myCustomAuth", {
	name: "my-custom-provider",
	authorizationEndpoint: "https://provider.example.com/oauth/authorize",
	tokenEndpoint: "https://provider.example.com/oauth/token",
	scope: "read write",
	clientId: "1234567890",
	clientSecret: process.env.MY_CUSTOM_OAUTH_CLIENT_SECRET ?? "",
	authorizationParams: {
		access_type: "offline",
		prompt: "consent",
	},
});
```

**Parameters:** `name`, `authorizationEndpoint`, `tokenEndpoint`, `clientId`, `clientSecret`, and `scope` (optional: `authorizationParams`, `callbackUrl`, `accessTokenExpireMs`).

#### Using OAuth in Capabilities

After deploying, start OAuth from the CLI:
```shell
npx workers oauth start <capabilityKey>
```

Where `capabilityKey` is the OAuth capability's key (see `npx workers capabilities list`). Once OAuth completes, the worker runtime exposes the access token via an environment variable and `accessToken()` reads it.

```ts
// In a sync
worker.sync("googleCalendarSync", {
	primaryKeyProperty: "eventId",
	schema: {
		defaultName: "Calendar Events",
		properties: {
			eventId: { type: "text" },
			title: { type: "title" },
		},
	},
	execute: async () => {
		const token = await googleAuth.accessToken();
		console.log("Using Google token:", `${token.slice(0, 10)}...`);
		return { changes: [], hasMore: false };
	},
});

// In a tool
worker.tool("customApiTool", {
	title: "Custom API Tool",
	description: "Calls a custom API using OAuth",
	schema: {
		type: "object",
		properties: {},
		required: [],
		additionalProperties: false,
	},
	execute: async () => {
		const token = await myCustomAuth.accessToken();
		console.log("Using custom provider token:", `${token.slice(0, 10)}...`);
		return { success: true };
	},
});
```

---

### Complete Capability Registration Example

```ts
import { Worker } from "@project-ajax/sdk";
import * as Builder from "@project-ajax/sdk/builder";
import * as Schema from "@project-ajax/sdk/schema";

const worker = new Worker();
export default worker;

// Sync
worker.sync("tasksSync", {
	primaryKeyProperty: "ID",
	schema: {
		defaultName: "Tasks",
		properties: { Name: Schema.title(), ID: Schema.richText() },
	},
	execute: async (_state, { notion }) => ({
		changes: [{
			type: "upsert",
			key: "1",
			properties: {
				Name: Builder.title("Write docs"),
				ID: Builder.richText("1"),
			},
		}],
		hasMore: false,
	}),
});

// Tool
worker.tool("sayHello", {
	title: "Say Hello",
	description: "Return a greeting",
	schema: {
		type: "object",
		properties: { name: { type: "string" } },
		required: ["name"],
		additionalProperties: false,
	},
	execute: ({ name }, { notion }) => `Hello, ${name}`,
});

// Automation
worker.automation("sendWelcomeEmail", {
	title: "Send Welcome Email",
	description: "Runs from a database automation",
	execute: async (event, { notion }) => {},
});

// OAuth
worker.oauth("googleAuth", { name: "my-google-auth", provider: "google" });
```

---

## 4. Build, Test & Deploy

```shell
npm run dev    # run src/index.ts with live reload
npm run build  # compile TypeScript to dist/
npm run check  # type-check only (no emit)
```

```shell
npx workers auth login [--env=dev]   # connect to a Notion workspace
npx workers deploy                   # build and publish capabilities
npx workers exec <capability>        # run a sync or tool (run after deploy)
npx workers pack                     # create a tarball
```

**`npx workers pack`:** Creates a tarball; uses Git when available (respects `.gitignore`), always skips `node_modules`, `dist`, `workers.json`, `workers.*.json`, `.env`, and `.env.*`, and works in non-git repos.

---

## 5. Workers CLI — Complete Command Reference

### Authentication

```shell
npx workers auth login [--env=dev]     # Log in (auto-handled by deploy)
npx workers auth show                   # Show active auth token
npx workers auth logout                 # Clear stored auth token
```

### Deploy & List

```shell
npx workers deploy                      # Build and upload worker bundle
npx workers deploy --env=dev            # Deploy to dev environment
npx workers list                        # List workers in active space
npx workers list --plain                # Tab-separated output
npx workers list --json                 # JSON output
npx workers list --human                # Human-friendly output (default for TTY)
```

### Execute Capabilities

```shell
npx workers exec tasksSync              # Run a sync or tool capability
npx workers capabilities list           # List deployed capabilities
npx workers capabilities enable tasksSync    # Enable a sync capability
npx workers capabilities disable tasksSync   # Disable a sync capability
```

### Secrets Management

```shell
npx workers secrets set API_KEY=my-secret                # Store a secret
npx workers secrets set FOO=bar BAZ="qux" ASDF="x=y"     # Multiple secrets
npx workers secrets list                                  # List secret keys
npx workers secrets rm API_KEY                            # Remove a secret
```

### OAuth

```shell
npx workers oauth start googleAuth      # Start an OAuth flow for a capability
```

### Environment

```shell
npx workers env pull .env               # Write remote env vars to local .env file
```

### Runs & Logs

```shell
npx workers runs list                   # List recent runs
npx workers runs logs <runId>           # Fetch logs for a run
```

### Bundle

```shell
npx workers bundle download             # Download the deployed bundle
```

---

## 6. Debugging & Monitoring

Use `npx workers runs` to inspect run history and logs.

**List recent runs:**
```shell
npx workers runs list
```

**Get logs for a specific run:**
```shell
npx workers runs logs <runId>
```

**Get logs for the latest run (any capability):**
```shell
npx workers runs list --plain | head -n1 | cut -f1 | xargs npx workers runs logs
```

**Get logs for the latest run of a specific capability:**
```shell
npx workers runs list --plain | grep tasksSync | head -n1 | cut -f1 | xargs npx workers runs logs
```

The `--plain` flag outputs tab-separated values without formatting, making it easy to pipe to other commands.

---

## 7. Coding Style & Conventions

- TypeScript with `strict` enabled; keep types explicit when shaping I/O.
- Use tabs for indentation; capability keys in lowerCamelCase.
- No test runner configured; validate with `npm run check` and a deploy/exec loop.

### Commit & Pull Request Guidelines
- Messages typically use `feat(scope): ...`, `TASK-123: ...`, or version bumps.
- PRs should describe changes, list commands run, and update examples if behavior changes.

---

## 8. Configuration Reference

### package.json
```json
{
	"name": "@project-ajax/template",
	"version": "0.0.0",
	"private": true,
	"scripts": {
		"build": "tsc",
		"check": "tsc --noEmit"
	},
	"engines": {
		"node": ">=22.0.0",
		"npm": ">=10.9.2"
	},
	"devDependencies": {
		"@project-ajax/cli": ">=0.0.0",
		"@types/node": "^22.9.0",
		"tsx": "^4.20.6",
		"typescript": "^5.8.0"
	},
	"dependencies": {
		"@project-ajax/sdk": ">=0.0.0"
	}
}
```

### tsconfig.json
```json
{
	"compilerOptions": {
		"target": "ES2020",
		"module": "nodenext",
		"outDir": "./dist",
		"rootDir": "./src",
		"strict": true,
		"esModuleInterop": true,
		"skipLibCheck": true,
		"forceConsistentCasingInFileNames": true,
		"resolveJsonModule": true,
		"moduleResolution": "nodenext"
	},
	"include": ["src/**/*"],
	"exclude": ["node_modules", "dist"]
}
```

### workers.json
```json
{
  "version": "1",
  "environment": "prod",
  "spaceId": "40f571c9-e3e6-4003-973a-0ccb1594dc70",
  "workerId": null
}
```

---

## 9. Example Workers

### Tool Example (`.examples/tool-example.ts`)
```ts
import { Worker } from "@project-ajax/sdk";

const worker = new Worker();
export default worker;

worker.tool<
	{ query: string | null; limit: number | null },
	{ results: string[] }
>("myTool", {
	title: "My Tool",
	description: "Search for items by keyword or ID",
	schema: {
		type: "object",
		properties: {
			query: {
				anyOf: [{ type: "string" }, { type: "null" }],
				description: "The search query",
			},
			limit: {
				anyOf: [{ type: "number" }, { type: "null" }],
				description: "Maximum number of results",
			},
		},
		required: ["query", "limit"],
		additionalProperties: false,
	},
	outputSchema: {
		type: "object",
		properties: {
			results: { type: "array", items: { type: "string" } },
		},
		required: ["results"],
		additionalProperties: false,
	},
	execute: async (input, { notion: _notion }) => {
		const { query: _query, limit: _limit = 10 } = input;
		const results: string[] = [];
		return { results };
	},
});
```

### Sync Example (`.examples/sync-example.ts`)
```ts
import { Worker } from "@project-ajax/sdk";
import * as Builder from "@project-ajax/sdk/builder";
import * as Schema from "@project-ajax/sdk/schema";

const worker = new Worker();
export default worker;

const projectId = "project-1";
const projectName = "Example Project";

worker.sync("projectsSync", {
	primaryKeyProperty: "Project ID",
	schema: {
		defaultName: "Projects",
		properties: {
			"Project Name": Schema.title(),
			"Project ID": Schema.richText(),
		},
	},
	execute: async () => {
		return {
			changes: [{
				type: "upsert" as const,
				key: projectId,
				properties: {
					"Project Name": Builder.title(projectName),
					"Project ID": Builder.richText(projectId),
				},
			}],
			hasMore: false,
		};
	},
});

worker.sync("mySync", {
	primaryKeyProperty: "ID",
	schema: {
		defaultName: "My Data",
		properties: {
			Title: Schema.title(),
			ID: Schema.richText(),
			Project: Schema.relation("projectsSync"),
		},
	},
	execute: async (_state, { notion: _notion }) => {
		return {
			changes: [{
				type: "upsert" as const,
				key: "1",
				properties: {
					Title: Builder.title("Item 1"),
					ID: Builder.richText("1"),
					Project: [Builder.relation(projectId)],
				},
			}],
			hasMore: false,
		};
	},
});
```

### OAuth Example (`.examples/oauth-example.ts`)
```ts
import { Worker } from "@project-ajax/sdk";

const worker = new Worker();
export default worker;

// Option 1: Notion-managed provider (private alpha)
const googleAuth = worker.oauth("googleAuth", {
	name: "google-calendar",
	provider: "google",
});

// Option 2: User-managed provider (generally available)
const myCustomAuth = worker.oauth("myCustomAuth", {
	name: "my-custom-provider",
	authorizationEndpoint: "https://provider.example.com/oauth/authorize",
	tokenEndpoint: "https://provider.example.com/oauth/token",
	scope: "read write",
	clientId: "1234567890",
	clientSecret: process.env.MY_CUSTOM_OAUTH_CLIENT_SECRET ?? "",
	authorizationParams: {
		access_type: "offline",
		prompt: "consent",
	},
});

// Use OAuth in capabilities
worker.sync("googleCalendarSync", {
	primaryKeyProperty: "eventId",
	schema: {
		defaultName: "Calendar Events",
		properties: {
			eventId: { type: "text" },
			title: { type: "title" },
		},
	},
	execute: async () => {
		const token = await googleAuth.accessToken();
		console.log("Using Google token:", `${token.slice(0, 10)}...`);
		return { changes: [], hasMore: false };
	},
});

worker.tool("customApiTool", {
	title: "Custom API Tool",
	description: "Calls a custom API using OAuth",
	schema: { type: "object", properties: {}, required: [], additionalProperties: false },
	execute: async () => {
		const token = await myCustomAuth.accessToken();
		console.log("Using custom provider token:", `${token.slice(0, 10)}...`);
		return { success: true };
	},
});
```

### Automation Example (`.examples/automation-example.ts`)
```ts
import { Worker } from "@project-ajax/sdk";

const worker = new Worker();
export default worker;

type RichTextProperty = {
	type: "rich_text";
	rich_text: Array<{ plain_text: string }>;
};

worker.automation("questionAnswerAutomation", {
	title: "Question Answer Automation",
	description: "Reads questions from database pages and updates them with answers",
	execute: async (event, { notion }) => {
		const { pageId, pageData } = event;
		const emailProperty = pageData?.properties?.Email as RichTextProperty | undefined;

		let emailValue = "";
		if (emailProperty?.type === "rich_text") {
			emailValue = emailProperty.rich_text.map((rt) => rt.plain_text).join("");
		}

		if (!emailValue || !pageId) return;

		await sendEmail(emailValue);

		await notion.pages.update({
			page_id: pageId,
			properties: { EmailSent: { checkbox: true } },
		});
	},
});

async function sendEmail(email: string): Promise<void> {
	console.log(`Sending email to ${email}`);
}
```

### Current Worker (`src/index.ts`)
```ts
import { Worker } from "@project-ajax/sdk";

const worker = new Worker();
export default worker;

type HelloInput = { name: string };

worker.tool<HelloInput, string>("sayHello", {
	title: "Say Hello",
	description: "Returns a friendly greeting for the given name.",
	schema: {
		type: "object",
		properties: {
			name: { type: "string", description: "The name to greet." },
		},
		required: ["name"],
		additionalProperties: false,
	},
	execute: ({ name }) => `Hello, ${name}!`,
});
```

---

## 10. Notion Agents & Templates — Business Analysis

> Full standalone analysis saved in: [`notion-agents-templates-business-analysis.md`](./notion-agents-templates-business-analysis.md)

### Market Snapshot (April 2026)
- **Notion valuation:** $11–12 billion (Dec 2025)
- **ARR:** $600M+ (late 2025)
- **Custom agents built in beta:** 21,000+
- **Custom Agents launched:** Feb 24, 2026 (Notion 3.3)
- **Agent run cost:** ~$0.11–$0.22 per run ($10/1,000 credits starting May 4, 2026)
- **Real-world adoption:** Ramp runs 300+ agents; Remote saves 20 hrs/week; Notion internal runs 2,800 agents

### Two Revenue Streams

| Stream | Status | Revenue Potential |
|--------|--------|-------------------|
| **Templates** | Mature market | $500–$5,000+/month in 3–6 months |
| **Custom Agents** | Emerging (Feb 2026) | First-mover consulting opportunity |
| **Workers (@project-ajax/sdk)** | Infrastructure phase | Build skills now; marketplace likely coming |

### Best-Selling Template Niches (Saturated vs. Open)

| Saturated (Avoid) | High-Converting (Target) |
|---|---|
| Generic productivity dashboards | Freelancer Client Management / Invoicing |
| Basic habit trackers | Content Creator Workflows |
| Simple to-do lists | ADHD Daily Planning Systems |
| | Real Estate Deal Trackers / CRMs |
| | Therapist / Coach Client Management |
| | SOPs & Operations Manuals for small biz |

### Pricing Strategy

| Tier | Product | Price |
|------|---------|-------|
| Entry | Single-use case template | $7–$12 |
| Mid | Multi-database, documented system | $15–$25 |
| Premium | Bundles (5+ templates) | $35–$79 |
| Elite | Complete workspace + training | $75–$200 |

**Launch strategy:** Start 30% below target price, raise 20–30% after 10–20 reviews.

### Proven Creator Revenue Numbers

| Stage | Timeline | Monthly Revenue |
|-------|----------|-----------------|
| Beginner | Days 1–30 | $0–$200 |
| Early | Days 46–90 | $200–$800 |
| Growing | 6 months (5–10 templates + Pinterest) | $500–$2,000 |
| Established | 12 months | $800–$2,500 |
| Pro | 20+ templates + audience | $5,000–$15,000+ |
| Top tier | Easlo | $239K in one year |
| Top tier | Thomas Frank | $1M+ from 2 templates |

### Where to Sell — Platform Comparison

| Platform | Fees | Best For |
|----------|------|----------|
| **Gumroad** | 10% | Direct sales, automated delivery, built-in email marketing |
| **Etsy** | ~6.5% + $0.20 listing + 3% processing | Organic search traffic, discovery |
| **Notion Marketplace** | 10% + $0.40/transaction | Official platform credibility, featured program |
| **Payhip** | 5% (free tier) | Low-fee alternative |
| **Own storefront** | 0% transaction + platform cost | Full brand control, own customer data |

**Cross-listing strategy:** List on Gumroad + Etsy + Notion Marketplace simultaneously. No policy restrictions prevent this.

### Quick-Start: Build & Sell This Week

| Day | Action |
|-----|--------|
| 1–2 | Research pain points on Reddit (r/Notion, r/freelance, r/smallbusiness). Pick specific profession + specific problem. Build template. |
| 3 | Set sharing permissions (disable editing/comments, enable duplicates). Take screenshots (1280×720). Price at $7–$12. Write listing. |
| 4 | List on Gumroad (< 10 min setup). Create Etsy listing ($0.20 fee). Submit to Notion Marketplace. |
| 5–7 | Post 3–5 Pinterest pins per template. Share in relevant subreddits. Document build on X/Twitter. |
| Weeks 2–4 | After 10–20 reviews, raise price 20–30%. Bundle 3+ templates at $35–$59. Build second template. |

### Custom Agents — Consulting Opportunity

**No public marketplace exists yet.** Agents are workspace-scoped and cannot be externally shared. But the consulting/implementation opportunity is wide open:

- Workflow auditing and agent design
- Prompt/instruction engineering
- Permission mapping and enterprise rollout
- Managed agent services and ongoing optimization
- Training programs for teams

**Enterprise proof points:**
- Ramp: 300+ agents, "Product Oracle" answers dozens of daily questions
- Remote: 20 hrs/week saved, 95% triage accuracy, 25% auto-resolved tickets
- Braintrust: Competitive intel agent saves marketing VP 20 mins/day

### Workers Platform — Future Monetization

- Workers run in isolated Firecracker microVMs on Vercel Sandbox
- API keys injected at network level via firewall proxy — credentials never touch execution environment
- Active-CPU billing: costs only during actual code execution, not I/O wait
- **Monetization paths now:**
  1. Build Workers as part of consulting engagements
  2. Use Workers to power Custom Agents you configure for clients
  3. Package Workers + Agents + Templates as complete workspace solutions
  4. Future: Workers marketplace (infrastructure is being built for it)

### Quick-Start Product Ideas

| Product | Price | Effort |
|---------|-------|--------|
| Freelancer Client Management System | $29 | 8–16 hours |
| Content Creator OS | $25 | 8–16 hours |
| ADHD Daily Planner | $15 | 4–8 hours |
| Deal Alert Agent (Custom Agent config) | $49 | 2–4 hours |
| Sales OS (template + agent + training) | $99 | 20–30 hours |
| Consulting: Agent/Worker implementation | $250–$500/session | 2 hours |

---

*End of combined reference.*
