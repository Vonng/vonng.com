---
title: "Claude Code Observability"
date: 2026-01-25
description: "Export Claude Code's OTEL logs and metrics to Victoria stack, visualize with Grafana dashboards."
tags: [Agent, Monitoring]
ai: true
aliases: ["/db/claude-observability/"]
---
Yesterday I [tweeted](https://x.com/RonVonng/status/2014972720489091514): "Built a Claude Code Grafana dashboard to see how it makes decisions, uses tools, and burns through API credits." Didn't expect so much interest.

> [!SOCIAL] Vonng `@RonVonng`
>
> Built a Claude Code Grafana dashboard to see how it makes decisions, uses tools, and spends money calling APIs.
>
> ![Claude Code Grafana dashboard](tweet-dashboard-media.webp)
{avatar="img/vonng.jpg" date="2026-01-24" url="https://x.com/RonVonng/status/2014972720489091514" platform="x"}

So let's talk about Claude Code observability.

## Why Observability?

Simple idea: I want to understand Claude Code's internals. It's not open source ([well, it was leaked once](https://mp.weixin.qq.com/s/xaeVafPxUfAgQSzl-n3w2w)), but you can reverse-engineer its behavior through metrics and logs.

![Grafana dashboard](grafana-dashboard.webp)

Claude Code exports OTEL-format metrics and logs. Config is straightforward — set a few env vars and it pushes to any OTEL-compatible backend. Then visualize with Grafana.

```bash
# Claude Code OTEL config
export CLAUDE_CODE_ENABLE_TELEMETRY=1             # Enable telemetry
export OTEL_METRICS_EXPORTER=otlp
export OTEL_LOGS_EXPORTER=otlp
export OTEL_EXPORTER_OTLP_PROTOCOL=http/protobuf
export OTEL_LOG_USER_PROMPTS=1                    # Set to 0 to hide prompts
export OTEL_RESOURCE_ATTRIBUTES="job=claude"      # Add your own labels
export OTEL_EXPORTER_OTLP_METRICS_ENDPOINT=http://10.10.10.10:8428/opentelemetry/v1/metrics     # VictoriaMetrics
export OTEL_EXPORTER_OTLP_LOGS_ENDPOINT=http://10.10.10.10:9428/insert/opentelemetry/v1/logs    # VictoriaLogs
export OTEL_EXPORTER_OTLP_METRICS_TEMPORALITY_PREFERENCE=cumulative
```

> Put this in `.bash_profile`, `/etc/profile.d/claude.sh`, or the `env` field in `~/.claude/settings.json`.

The hard part: where do you get a monitoring stack and Grafana? Seeing the demand, I built a turnkey config template.

## The Monitoring Stack

Grab a Linux box, run a few commands, and you get a complete Claude Code environment with everything pre-configured — including monitoring. Or just point your existing Claude Code at it.

![Piglet sandbox docs](piglet-doc.webp)

Here's the thing: if you already use Claude Code, you don't need to understand the details. Just tell it "there's this thing that does this" and give it a VM. It'll figure out the rest. Saw someone in the comments say exactly that:

> [!SOCIAL] 街边看漫画 `@deletexiumu`
>
> Thanks for sharing! Already installed and up and running—the whole thing took just two prompts from start to finish:
>
> 1. Read [pigsty.cc/docs/](https://pigsty.cc/docs/)—we're going to deploy this now.
> 2. Read the Pigsty Claude Code observability doc and hook this Claude telemetry up to the Grafana instance we just installed.
>
> And then the whole thing just worked. In the age of AI you really don't have to worry about how to set anything up manually 😂
>
> ![User's deployed Claude Code Grafana dashboard](tweet-user-feedback-media.webp)
{avatar="avatar-deletexiumu.webp" date="2026-01-25" platform="x"}

## Event Types

- [Claude Code observability docs](https://code.claude.com/docs/en/monitoring-usage)

The dashboard is simple: select a session ID at the top, events appear below. Drag the timeline to see what happened during task execution.

Four main event types:

1. **User Prompt**: What you said or the prompt you gave
2. **API Request**: Calls to the model API
3. **Tool Decision**: System decides which tool to use
4. **Tool Result**: What the tool returned

Each event has its own fields. One glance at the dashboard and you understand the entire task flow.

Example: the simplest event is User Prompt. Send Claude Code a message, get an event:

![User Prompt event](event-user-prompt.webp)

After **User Prompt** comes **API Request** — the model call. Note the `model` field: Claude Code distinguishes between fast and quality models. Here I'm using GLM-4.7 as an example; simple quick requests go to GLM-4.5-air.

API Request has key fields: `Cost`, plus four token metrics. `Token.In/Out` for input/output tokens, `Token Cache Read` for cache hits.

![API Request event](event-api-request.webp)

After **API Request** comes **Tool Decision**: which tool to use. Bash, Read, Write, Search, etc. Includes `Decision Source/Result` — what criteria (config file, user prompt, etc.) led to "approve" or "reject."

After **Tool Decision** comes **Tool Result**. The key tool execution event. Fields include: command, description, error, arguments, user ID, success status.

![Tool Result event](event-tool-result.webp)

There are other event types, but these four are the main ones. More details: https://code.claude.com/docs/en/monitoring-usage

## The Sandbox

"Give a man a fish vs. teach a man to fish" — I know. But theory without a working example is useless. So I built a turnkey sandbox with a complete Victoria monitoring stack and Grafana dashboards. Spin it up on any 1C2G Linux VM in minutes.

Beyond Claude Code monitoring, this sandbox does more. It comes pre-configured with common web coding tools: Claude Code, VS Code, Open Code. Includes PostgreSQL and Nginx. Need a cloud dev environment? This works.

![VS Code Vibe](vscode-vibe.webp)

You can also use GLM models without a VPN — just add one config line. The beauty of Claude Code: if you're already using it, you don't need to sweat the details. **Just tell it what you want and let it vibe.**

```yaml
# Switch to other models, e.g., GLM 4.7
claude_env:
  ANTHROPIC_BASE_URL: https://open.bigmodel.cn/api/anthropic
  ANTHROPIC_API_URL: https://open.bigmodel.cn/api/anthropic
  ANTHROPIC_AUTH_TOKEN: your_api_service_token  # Your API key
  ANTHROPIC_MODEL: glm-4.7
  ANTHROPIC_SMALL_FAST_MODEL: glm-4.5-air
```

The real power of PIGLET.RUN: provide deterministic infrastructure, and Claude Code can handle most of the work. It plays the role of a mid-level DBA or developer — writing code, debugging, testing, deploying. Extremely productive. I'll write a dedicated DBA Agent post later.

> [!SOCIAL] Vonng `@RonVonng`
>
> Building an ops Agent or SRE Agent isn't actually all that complicated. The genuinely hard part is preparing a standardized context and runtime environment. Once that's in place, you just write a `CLAUDE.md` telling it what's in the environment and where to find the docs. Give it a solid CLI and a good documentation index, and it already significantly outperforms a mid-level DBA.
>
> ![Database needs pyramid](tweet-pyramid-media.webp)
>
> > [!SOCIAL] 舟方 `@zhoufan44799671`
> >
> > This feels awesome—both `CLAUDE.md` and `AGENTS.md` are already written, so whenever I hit an issue configuring Pigsty I just hand it straight to Claude Code. Take the Anolis OS 8 conflict I ran into: it pinpointed the root cause in minutes. You really don't realize how good this is until you try it.
> >
> > ![Claude Code diagnosing an llvm-toolset module conflict on Anolis OS 8.10](tweet-pyramid-reply-media.webp)
> {avatar="img/social/zhoufan.webp"}
{avatar="img/vonng.jpg" platform="x"}
