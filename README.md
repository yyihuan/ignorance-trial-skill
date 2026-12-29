# 无知审判 · Ignorance Trial

想法还比较模糊时，让 Agent 帮你找出**哪件事一旦想错，下一步就得换个做法**。聊完能决定先做什么、先查什么，哪些问题可以留到以后。

[English](#english) · [调用示例](prompts.md) · [设计缘由](draft.md)

## “我想做个帮我练唱歌的工具”

这句话很容易接着写成一份功能清单。可我更想先问一句，**你唱的时候就想知道哪里偏了，还是唱完以后想知道下一遍该练哪一句？**

如果要边唱边看，第一件值得试的事是对着麦克风唱一个长音，看看反馈能否跟得上。如果要找下一遍练什么，可以先拿一小段录音，看看回放时能不能定位到唱偏的那个跳音。两种工具都可能画音高曲线，第一版要做的事却差得很远。

这里有些事问本人就知道，有些得翻已有材料，还有些双方都得试过才知道。比如“唱的时候看曲线会不会分心”，再聊半小时也未必比唱一遍更有用。

“无知审判”这个名字取意于苏格拉底式的自省。我也想让 Agent 检查一下，它刚才那么自然地接下去的半句话，究竟是谁决定的。

## 什么时候停

能选出值得做的下一步，剩下的问题也知道该怎样查，就可以停了。已经在写稿或开发时，可以只澄清刚出现的分歧，保留前面做过的决定。

```text
请用 $ignorance-trial 对“做个帮我练唱歌的工具”开始无知审判。
手头有一段练习录音。帮我决定第一版先试什么。
```

明确指定了对象并要求开始，就直接进入。Agent 自己注意到歧义时，会先说明它影响哪个决定，等你同意再启动。已有答案先从材料里找。

## 安装和阅读

在默认的 Codex 个人 Skill 目录中，可以这样安装。已有同名目录时先核对原来的安装位置。

```bash
git clone https://github.com/yyihuan/ignorance-trial-skill.git ~/.codex/skills/ignorance-trial
```

自定义了 `CODEX_HOME` 时使用它下面的 `skills/ignorance-trial`。其他兼容宿主保留相同目录结构即可。基本澄清过程无需 gstack。

[行为规则](SKILL.md) · [离线阅读页](index.html) · [更多 Skill](https://github.com/yyihuan/agent-skills)

<details>
<summary>什么时候交回原任务，什么时候再问一次</summary>

通常由当前领域的工作流程接着做。只有新信息会改变整体目标或边界，且当前阶段难以解决时，才提议再澄清一次。

![手动和自动启动的区别，以及出现新分歧后怎样回到原任务](docs/diagrams/ignorance-trial-ownership.svg)

下载仓库后，可直接在浏览器里打开 `index.html`。更新说明、行为规则、调用示例或图表后，装有 Python 3 和 Pandoc 的环境可在仓库根目录运行 `python3 build-reading-page.py` 重建阅读页。

</details>

## English

Ignorance Trial helps you and an agent find the unanswered question that changes what you should do next. For a singing practice tool, do you need feedback during a note or help choosing a passage to practise afterwards? Each answer suggests a different first experiment.

```text
Use $ignorance-trial to examine my idea for a singing practice tool.
I have a short practice recording. Help me choose what to try first.
```

The agent checks existing material, asks about decisions only you can make, and suggests a small test where neither side knows the answer. It stops once you can choose a reasonable next step. If the agent spots an ambiguity on its own, it asks before starting.

Use the clone command above or install the repository as `ignorance-trial` in your agent’s skill directory. The [instructions](SKILL.md) and [examples](prompts.md) are in Chinese.
