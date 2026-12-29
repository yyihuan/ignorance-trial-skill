# 无知审判 · Ignorance Trial

[中文](#中文) · [English](#english)

## 中文

**用 Agent 工作前，你得先知道自己有多无知，才能把事情做好。**

一个帮助用户和 Agent 识别关键未知的 Skill。名字取意于苏格拉底式的自省：承认自己还不知道什么，才有机会提出更好的问题、找到证据，选对下一步。

很多任务开始时，目标、方案和假设混在一起。Agent 很快就能写出计划、代码或文稿，但它可能一直在解决一个被误解的问题。无知审判帮助双方找出那些会改变目标、方向、边界或成功标准的信息缺口。

### 它会做什么

- 区分事实、用户已经作出的决定、候选方案和未经验证的假设，也检查 Agent 自己带入的默认理解。
- 分清用户还没决定、用户知道但尚未提供，以及双方都缺乏证据的情况。
- 优先处理最影响下一步的少量问题；已有材料能回答的先查，需要证据的安排小样、比较或低成本探测。
- 当信息足以选择下一步，就结束澄清，将剩余未知及其处理方式交接给后续工作。

它可以用于编程、写作、学习、提示词和工具优化，既能在初步设想或草案阶段使用，也能在推进中做一次局部澄清。

### 怎么用

```text
请用 $ignorance-trial 对下面的新设想开始无知审判，
帮助我弄清目标和影响下一步的关键未知。

设想：[我想做什么，以及目前为什么想做]
已有材料：[相关材料；没有则省略]
```

[更多调用示例](prompts.md)包含已有草案和推进中的局部澄清。

用户明确指定对象并要求启动时，Agent 可以直接开始。Agent 自己发现实质性歧义时，应说明具体问题和影响，提议启动并等待用户确认；不会因为任务是新的就例行发一张前置问卷。

它也不要求消除所有未知。足以选择成本和风险可接受的下一步时，本轮就可以结束。进入具体领域后，由对应流程继续推进；若后来出现改变整体方向的新信息，再按需要进行有限澄清。

### 安装

在 Codex 默认个人 Skill 目录安装：

```bash
git clone https://github.com/yyihuan/ignorance-trial-skill.git ~/.codex/skills/ignorance-trial
```

如果设置了 `CODEX_HOME`，使用其 `skills/ignorance-trial` 目录。其他兼容 Agent 按各自的 Skill 加载方式使用，并保留目录结构。已经安装同名 Skill 时，先确认已有目录，避免重复安装。

- [完整行为规则](SKILL.md)
- [调用示例](prompts.md)
- [流程归属图](docs/diagrams/ignorance-trial-ownership.svg)

gstack 是可选的领域流程之一；本 Skill 的基本澄清方法不依赖它。

## English

**Before working with an agent, understand how much you do not know. That is where better work begins.**

Ignorance Trial is an Agent Skill for identifying the unknowns that matter. Its name draws on Socratic self-examination: acknowledging what you do not know helps you ask better questions, seek evidence, and choose a sound next step.

Early requests often mix goals, proposed solutions, and assumptions. An agent can quickly produce a plan, code, or a draft while solving a misunderstood problem. This Skill helps the user and agent identify information gaps that could change the goal, direction, scope, or definition of success.

### What it does

- Separates facts, user decisions, candidate approaches, and untested assumptions, including assumptions introduced by the agent.
- Distinguishes decisions the user has not made, information the user knows but has not supplied, and questions for which neither side has evidence.
- Focuses on a few consequential unknowns. Checks existing material first and uses small samples, comparisons, or inexpensive probes where evidence is needed.
- Ends clarification when there is enough information to choose a reasonable next step, handing over the remaining unknowns and how to handle them.

Use it for coding, writing, learning, prompts, or tool improvements. It works with an initial idea, an existing draft, or a specific uncertainty that emerges during ongoing work.

### Usage

```text
Use $ignorance-trial to examine this idea. Help me clarify the goal
and the key unknowns that could change our next decision.

Idea: [what I want to do and why]
Existing material: [relevant material, if any]
```

See [prompts.md](prompts.md) for additional examples covering drafts and focused clarification during ongoing work.

An explicit user request with a clear subject starts the process directly. When the agent spots a consequential ambiguity on its own, it explains the issue, proposes a bounded clarification, and waits for confirmation. A new task alone does not trigger a questionnaire.

The aim is not to eliminate every unknown. Stop once there is enough information to choose a next step with acceptable cost and risk. Domain-specific workflows then take over; a later change to the overall direction may warrant another focused clarification.

### Installation

For Codex with its default personal Skill directory:

```bash
git clone https://github.com/yyihuan/ignorance-trial-skill.git ~/.codex/skills/ignorance-trial
```

If you set `CODEX_HOME`, use its `skills/ignorance-trial` directory. Other compatible agents can use their own Skill-loading mechanism; preserve the folder structure. Check an existing installation before cloning into the same destination.

The Skill instructions and prompt examples are written in Chinese. gstack is an optional domain workflow; the core clarification method works without it.

- [Full behavior rules](SKILL.md)
- [Prompt examples](prompts.md)
- [Workflow ownership diagram](docs/diagrams/ignorance-trial-ownership.svg)

## 离线阅读

见[使用说明](draft.md)和[离线阅读页](index.html)。更新规则、说明、调用示例或流程图后，在仓库根目录用已安装 Pandoc 的环境运行 `python3 build-reading-page.py`。
