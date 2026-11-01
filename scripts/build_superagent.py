# -*- coding: utf-8 -*-
"""
生成《Super-agent 设计探索：迈向更自主的 Agent 系统》中英对照网页。
中文原文：微信公众平台《Super-agent 设计探索》（DeepSeek 产品部 / DeepSeek Harness 团队，2026-10-31）
英文版本：DeepSeekHarness @ X（2026，官方机器翻译版）
方向：中文原文（上，深色）/ 英文官方译文（下，蓝色竖线），与站内知乎报告页一致。
"""
import html, re, datetime, pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "Super-agent-设计探索-中英对照.html"

def md(s: str) -> str:
    """转义 HTML，再支持 **粗体**、`代码`、[文本](url)。"""
    s = html.escape(s, quote=True)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return s

# 内容块：('p', zh, en) / ('list', [zh...], [en...], kind) / ('h2', zh, en, id)
#         ('h3', zh, en, id) / ('table', h_zh, h_en, rows_zh, rows_en)
#         ('fig', path, zh_cap, en_cap) / ('quote', zh, en) / ('rawtable', html)
DOC = []

# ---------------- 前言 ----------------
DOC.append(('quote',
"本文是一篇面向工程实践的架构思路探讨，并非对 DeepSeek Harness 现有产品功能的介绍。",
"This article discusses architectural ideas. It is not an introduction to existing features of DeepSeek Harness."))

# ---------------- 1. Super-agent ----------------
DOC.append(('h2', "1. Super-agent", "1. Super-agent", "s1"))
DOC.append(('p',
"过去一年里，以 Coding Agent 为代表的单任务 Agent 已经证明，模型能够使用工具解决复杂问题，且越来越少需要人类持续监控和逐步干预。与此同时，模型的多 Agent 协同能力也在提升，使跨会话的组织与调度变得可行。随着人类在底层执行中的参与减少，人的角色正逐步上移到更高层的决策与验收。",
"""Over the past year, coding agents and other single-task agents have shown that models can use tools to solve complex problems while needing less and less continuous monitoring and step-by-step intervention from humans. Models have also become better at coordinating multiple agents, which makes it practical to organize and schedule work across sessions. As people take less part in low-level execution, their role is gradually moving up to higher-level decisions and sign-off."""))
DOC.append(('p',
"模型能力的这一提升，也催生了新的应用形态。近期个人助手（Personal Agent）开始集中涌现，它们直接接入日常的消息、日程、邮件与工作平台，持续观察信息流并协助处理事务。这种持续在线、事件驱动的工作模式并不局限于个人场景，个人助手只是其中一类应用；在软件开发等商业场景中，它同样很有价值。",
"""Better models have also enabled new applications. Recently, many personal agents have appeared. They connect directly to everyday messaging, calendar, email, and work platforms, monitor the feeds, and help with tasks. Personal agents are only one application of this always-online, event-driven way of working. This way of working is not specific to personal use and is also valuable in commercial work such as software development."""))
DOC.append(('p',
"然而，现有的主流 Agent 设计还难以在多任务和团队协作的规模上支撑这一模式。Agent 的工作模式仍然以单一 Session 为基本单位，不同 Session 之间彼此独立。当用户并行推进多项工作时，必须手动切换并记住各个 Session 的上下文，而据我们观察，一个人通常只能同时跟进 3 到 5 个活跃 Session。在这种设计下，单任务的上限取决于模型能力，多任务的上限取决于人的注意力。",
"""However, today's mainstream agent designs struggle to support this way of working across many tasks or a whole team. Agents still use a single session as the basic unit of work, and sessions are isolated from one another. A user running several tasks in parallel has to switch between sessions by hand and remember what each one contains. In our experience, a person can usually follow only 3 to 5 active sessions at once. With these designs, a single task is limited by model capability, but multi-tasking is limited by human attention."""))
DOC.append(('p',
"如果只在现有的本地单会话 Agent 上借助 CLI、MCP 或外部连接器做简单扩展，Agent 虽然也能接入外部消息，但仍受制于单会话同步阻塞、多任务上下文混乱、本地设备离线即停止运行等问题，需要大量人工维护。",
"""Adding CLIs, MCP, or external connectors to an existing local single-session agent lets it receive external messages, but its basic limitations remain. It still runs in one synchronous session that blocks on long operations, contexts from different tasks get mixed together, and everything stops whenever the local device goes offline. Keeping such a setup running takes a lot of manual effort."""))
DOC.append(('p',
"要突破这些限制，需要打破 Agent 与单次手动会话的绑定，使其成为一个能跨会话保持上下文、同时推进多项复杂任务且互不干扰的连续实体。我们把这种 Agent 形态及其系统架构称为 **Super-agent**。",
"""Getting past these limits means decoupling the agent from any single, manually driven session. Instead, the agent should be one continuous entity that keeps its context across sessions and works on several complex tasks at once, without the tasks interfering with each other. We call this kind of agent and its system architecture a **Super-agent**."""))
DOC.append(('p',
"例如，在我们内部基于 DeepSeek Harness 运行的 Super-agent 实例中，同一个开发任务可以在 IM 和 GitHub 之间连续推进；这个实例还会持续观察公共群聊中的反馈，在无人 @ 的情况下主动定位根因并提交修复 Pull Request：",
"""For example, our internal Super-agent instance, which runs on DeepSeek Harness, can continue the same development task across IM and GitHub. It also monitors feedback in public group chats and, even when no one @-mentions it, finds root causes on its own and opens Pull Requests to fix them:"""))
DOC.append(('fig',
"figs/superagent/01-im-github.png",
"图 1 · 同一个任务在 IM 群聊与 GitHub Pull Request 评审之间连续推进。",
"Figure 1 · The same task continues across an IM group chat and a GitHub Pull Request review."))
DOC.append(('fig',
"figs/superagent/02-groupchat-fix.png",
"图 2 · 持续关注公共群聊，在无人 @ 的情况下主动识别缺陷并提交修复 Pull Request。",
"Figure 2 · The agent monitors a public group chat and, without being @-mentioned, finds a bug and opens a Pull Request to fix it."))
DOC.append(('p',
"具体来说，我们认为 Super-agent 具备以下四个基础特征：",
"""We believe a Super-agent has four basic characteristics:"""))
DOC.append(('list',
["**连续（Continuous）：**用户可以直接在 IM 聊天、GitHub 评论等熟悉的工作界面与它交互，感觉始终只存在一个 Agent，不需要去想“Session X 的上下文中是否有 Y 信息”。例如，用户先在 IM 上提出采用方案 A、随后在 GitHub Pull Request 评论里改为方案 B，它能理解并调整执行方向。",
 "**高效（Productive）：**交互响应迅速，同时能并行、高质量地完成多个复杂任务。无需等上一个命令或任务完成，就能接受下一条指令。",
 "**主动（Proactive）：**无需等待用户逐条下达指令，能持续观察环境事件并主动推进值得处理的事项，不需要介入时则保持安静。",
 "**持久（Persistent）：**始终在线、直接接入用户真实的工作环境，并在长期运行中遇到异常时自动恢复。"],
["**Continuous:** Users can interact with it directly where they already work, such as IM chats and GitHub comments, and it always feels like one agent. They never have to wonder whether session X has information Y in its context. For example, if a user asks for Plan A in IM and later switches to Plan B in a GitHub Pull Request comment, the agent understands the change and adjusts what it is doing.",
 "**Productive:** It responds quickly and completes several complex tasks in parallel, each to a high standard. It can take the next instruction before the previous command or task has finished.",
 "**Proactive:** It does not wait for step-by-step instructions. It monitors events in its environment, acts on anything worth handling, and stays quiet otherwise.",
 "**Persistent:** It is always online, connects directly to the user's real working environments, and recovers automatically from anomalies during long-running operation."],
"ul"))
DOC.append(('p',
"单个 ReAct Loop 无法同时支持上述四个特征，底层需要一套相应的架构。相似的设计约束会导出相似的架构选择。我们认为，无论是面向个人的助手，还是面向软件开发等商业场景的 Agent，如果目标是构建一个持续在线、并发响应环境事件的系统，那么在底层就可能会采用相近的架构。同时，这一过程中面临的许多问题与传统计算机系统长期探讨的问题具有很高的相似性，因此计算机系统中的许多经典设计思想在这里同样适用。",
"""No single ReAct loop can provide all four characteristics at once, so they have to come from the system architecture around it. Similar design constraints tend to produce similar architectures. When the goal is an always-online system that responds to environmental events concurrently, we expect personal agents and agents for commercial work such as software development to end up with similar designs. Building such a system also raises many problems much like those long studied in computer systems, so many classic design ideas from that field apply here too."""))
DOC.append(('p',
"在具体落地中，这套架构会有不同的变体，但我们认为以下五个模块构成了支撑上述四个基础特征的基本框架：通过双层架构（第 2 节）兼顾 *连续* 交互与 *高效* 并发，通过事件驱动（第 3 节）实现 *主动* 响应，通过面向人的交互（第 4 节）在交互过程中同时做到 *连续* 与 *高效*，并通过计算、状态与环境的分离（第 5 节）及 Watchdog（第 6 节）实现跨设备的 *持久* 在线与异常自愈。",
"""Implementations will vary, but we think five modules form the basic framework that supports these characteristics. The two-level architecture (Section 2) provides both **continuous** interaction and **productive** concurrency. The event-driven design (Section 3) makes the agent **proactive**. Full-duplex multi-channel interaction (Section 4) keeps each exchange with users both **continuous** and **productive**. Separating compute, state, and environments (Section 5), together with a Watchdog (Section 6), keeps the agent **persistently** online across devices and lets it recover from anomalies on its own."""))
DOC.append(('p',
"下图展示了 Super-agent 的整体系统架构，图中各模块的标号 [2] 至 [6] 分别对应下文第 2 至第 6 节：",
"""The diagram below gives an overview of the Super-agent architecture. The modules labeled [2] through [6] are covered in Sections 2 through 6:"""))
DOC.append(('fig',
"figs/superagent/03-architecture.png",
"图 3 · Super-agent 整体系统架构，标号 [2] 至 [6] 对应下文第 2 至第 6 节。",
"Figure 3 · Overall architecture of a Super-agent, with labels [2] through [6] corresponding to Sections 2 through 6."))

# ---------------- 2. 双层架构 ----------------
DOC.append(('h2', "2. 双层架构", "2. Two-Level Architecture", "s2"))
DOC.append(('p',
"要同时实现跨信道的 *连续* 交互与多任务的 *高效* 并发，系统在底层会话组织上面临连续性与吞吐量之间的根本权衡（Trade-off）。",
"""Supporting both **continuous** interaction across channels and **productive** concurrency across tasks forces a fundamental trade-off between continuity and throughput in how the system organizes its sessions."""))
DOC.append(('p',
"如果每条事件都交给同一个 Session 处理，虽然上下文最连续，但受限于单个 ReAct Loop 串行执行的速度上限，任务完成耗时长、吞吐低，且多任务的中间细节混杂在一起也会影响完成效果。",
"""Routing every event to one session gives the most continuous context, because that session sees everything. But a ReAct loop runs one step at a time, which caps how fast a single session can work: tasks take a long time and throughput stays low. The intermediate details of different tasks also end up interleaved in one context, which degrades the results."""))
DOC.append(('p',
"反过来，如果每条事件都直接新开独立的 Session 去处理，虽然并发吞吐最高，但一旦任务之间并不完全独立，缺少全局上下文会让各个 Session 的结果彼此割裂，同时多个 Session 各自向用户响应也会造成交互混乱。",
"""Giving every event its own new session reverses the trade-off. It maximizes concurrent throughput, but when tasks are not fully independent, the lack of a shared global context leaves their results disconnected. Several sessions replying to the user separately also make the interaction confusing."""))
DOC.append(('p',
"为了兼顾连续性与吞吐量，我们可以将“维护全局连续性”与“高并发执行”拆分到两个不同的层级中：由常驻的 **Router 层**（2.1 节）统一承接人类交互与全局协调，由上下文隔离的 **Worker 层**（2.2 节）并发执行具体任务，如下图所示：",
"""To get both continuity and throughput, we can split the work between two layers. A long-lived **Router layer** (Section 2.1) maintains global continuity by handling all human interaction and global coordination, while a context-isolated **Worker layer** (Section 2.2) runs tasks with high concurrency, as shown below:"""))
DOC.append(('fig',
"figs/superagent/04-two-level.png",
"图 4 · 双层架构：Router 层统一负责路由与对外交互，多个 Worker Session 隔离并发执行任务。",
"Figure 4 · Two-level architecture: the Router layer handles all routing and external interaction, while multiple isolated Worker Sessions execute tasks concurrently."))
DOC.append(('p',
"通过这一双层架构，系统在底层接管了上下文管理与并发执行，从而在用户侧淡化了 Session 的存在，使用户面对的始终是同一个 Super-agent。从这个角度看，让用户手动管理 Session，在很大程度上是从底层 LLM API 延续下来的设计惯性；Session 应当是系统的实现细节，而不应是用户的认知负担。",
"""With the two-level architecture, the system takes over context management and concurrent execution, so users seldom have to think about sessions and always work with the same Super-agent. Making users manage sessions by hand, then, is largely a design habit carried over from low-level LLM APIs. Sessions should be an implementation detail of the system, not a mental burden on its users."""))
DOC.append(('p',
"在现有设计中，Session 同时承载了技术上的上下文管理与面向用户的项目管理。将产品形态与底层 Session 解耦后，面向用户的项目管理便不再受 Session 的限制，向用户暴露怎样的交互与任务管理方式成为了一个独立的产品问题。我们将在后文讨论这个问题。",
"""In existing designs, a session does two jobs: it manages the model's context, and it is the user's unit of project management. Once the product is decoupled from the underlying sessions, project management no longer has to follow session boundaries. What interaction and task management to offer users becomes a separate product question, which we return to later."""))
DOC.append(('p',
"这里的“双层”是逻辑上的职责划分，每一层在实现上都不必局限于单个 Session，而是可以有各自的内部结构。下文将分别介绍 Router 层与 Worker 层的设计。",
"""The two levels are a logical division of responsibilities. Neither layer has to be implemented as a single session, and each can have its own internal structure. The next two subsections describe the two layers in turn."""))

DOC.append(('h3', "2.1 Router 层", "2.1 Router Layer", "s2-1"))
DOC.append(('p',
"Router 层是常驻的全局路由层，负责承接所有入口的人类交互。所有跨任务的信息与决策都在 Router 层中汇总，由它充当全局的序点（Sequence Point）、协调点和记忆。为了避免这一全局节点成为系统的性能瓶颈，Router 层在设计上不直接执行具体任务，只负责人类交互与任务分派，甚至可以不配备 Bash 工具。",
"""The Router layer is a long-lived global routing layer that receives human interaction from every entry point. All cross-task information and decisions come together there, so it serves as the system's global sequence point, coordination point, and memory. To keep this single global node from becoming a performance bottleneck, the Router layer is designed not to execute tasks itself. It only interacts with humans and dispatches tasks, and it can run without a Bash tool at all."""))
DOC.append(('p',
"这种由一个中心节点分派多个执行节点的结构，表面上看与常见的 Agent Team 相似，但两者的侧重点不同。常见的 Agent Team 主要用于单个复杂任务内部的步骤拆解与角色协作，由于子步骤通常耦合较紧，Team Lead 往往需要深入理解任务细节、规划子任务并高频协调各个成员，自身承担了很重的推理负载。而在 Super-agent 中，Router 层只处理任务之间的高层关联与分派，无需介入单任务内部的拆解；相反，如果通过提示词约束一个 Agent Team 的主会话不亲自执行具体任务，仅负责对外交互并将不同任务分派给各成员独立推进，那么它也可以视为这种双层架构。从我们的实践来看，Router 层的任务常常没有想象中复杂，使用较轻量的模型往往就能兼顾速度与效果。",
"""With one central node dispatching tasks to several execution nodes, this structure looks like a typical Agent Team, but the two focus on different things. An Agent Team usually breaks one complex task into steps and coordinates the roles that work on them. Because those steps tend to be tightly coupled, the Team Lead often has to understand the task in depth, plan subtasks, and coordinate members frequently, which adds up to a heavy reasoning load. In a Super-agent, the Router layer only dispatches tasks and tracks how they relate to each other at a high level. It does not break down individual tasks. Conversely, an Agent Team can also work as a two-level architecture. For that, its prompts must keep the main session from executing tasks itself and limit it to external interaction and to dispatching separate tasks to members, who work on them independently. In our experience, the Router layer's work is often simpler than expected, and a lighter model can usually provide both speed and quality."""))
DOC.append(('p',
"在内部实现上，Router 层同样不必局限于单个 Session，甚至部分逻辑未必需要调用 LLM。我们选择了最直接的单个常驻 LLM Session 作为 Router 层的核心实现，并发现它并没有表面看起来那么容易成为吞吐瓶颈，因为上一轮推理期间到达的环境事件（即第 3 节的 Trigger）会积压下来、在下一轮一并处理，形成 **批处理（Batching）**，而合并处理的额外开销很小：",
"""Internally, the Router layer does not have to be a single session either, and some of its logic may not need an LLM at all. We chose the most direct design, a single long-lived LLM session, and found that it is less likely to become a throughput bottleneck than it might seem. The reason is that environmental events (the Triggers of Section 3) that arrive during one inference turn queue up and are processed together in the next turn. The result is **batching**, and processing the events together adds little overhead:"""))
DOC.append(('list',
["当外部事件流平稳时，Trigger 逐条进入 Router Session，此时单次响应延迟较低；",
 "当事件密集涌入、Router Session 开始出现排队拥堵时，上一轮推理期间积压的多条 Trigger 会自动合并，在下一次 LLM 调用中一并注入。Router Session 只做轻量的交互与分派，每步通常是长输入、短输出。把积压的多条 Trigger 合并进一次 LLM API 调用，会在 Prefill 阶段并行计算，单次请求耗时的增长远慢于批处理大小。因此在一定范围内，积压越多，单个决定分摊的推理时间越低；上限取决于上下文长度，以及模型在一轮中能准确处理多少条 Trigger。"],
["When external events arrive at a steady rate, Triggers reach the Router Session one at a time, and each response comes back quickly.",
 "When events arrive in bursts and start to queue at the Router Session, the Triggers that built up during the previous turn are merged automatically and injected together into the next LLM call. Because the Router Session only does lightweight interaction and dispatch, each step usually has a long input and a short output. Triggers merged into one LLM API call are computed in parallel during Prefill, so the time per request grows much more slowly than the batch size. Up to a point, then, the larger the backlog, the lower the amortized inference time per decision. The limit depends on the context length and on how many Triggers the model can handle accurately in one turn."],
"ul"))
DOC.append(('p',
"我们将在 7.2 节通过实验定量展示这一批处理机制的效果。加上后文将介绍的订阅与直通机制以及链式召回（见 3.2、3.3 节），单个常驻 Router Session 在保持上下文连续的同时，在我们目前的团队规模下已经够用。",
"""Section 7.2 quantifies the effect of batching with an experiment. Combined with subscription and pass-through (Section 3.2) and Chain of Recall (Section 3.3), a single long-lived Router Session keeps the context continuous and is already enough for a team of our current size."""))
DOC.append(('p',
"当规模进一步扩大、单个会话确实不足以承载时，Router 层内部也可以设计为多层过滤结构，或 **水平切分（Sharding）** 为多个会话。此时，Router 层的内部设计本质上是连续性与吞吐量的权衡。切分粒度越细，Router 层的并发吞吐量就越高，但分片之间的记忆与上下文连续性就会越低。在全局记忆问题被解决之前，这一权衡始终存在。",
"""If the system grows to the point where one session really cannot keep up, the Router layer can use a multi-stage filtering structure internally, or be split into several sessions by **horizontal sharding**. Its internal design then comes down to the same trade-off between continuity and throughput. The finer the sharding, the more concurrent throughput the Router layer gets, but the less memory and context the shards share. This trade-off will remain until the global memory problem is solved."""))

DOC.append(('h3', "2.2 Worker 层", "2.2 Worker Layer", "s2-2"))
DOC.append(('p',
"Worker 层由负责具体执行的会话组成，各个 Worker 彼此上下文隔离，挂载完整的执行工具，在独立上下文中专注完成单一任务。由于 Worker Session 直接决定任务结果与代码质量，通常需要配置能力最强的模型。",
"""The Worker layer consists of the sessions that execute tasks. Each Worker has an isolated context and a full set of execution tools, and is dedicated to a single task. Worker Sessions directly determine the result of each task and the quality of its code, so they usually need the most capable models."""))
DOC.append(('p',
"Worker 不会直接与人类交互，其推理过程和工具调用不会直接输出到外部信道，而是向 Router 层汇报状态、由 Router 层统一向用户回复，从而在保障并发度与交付质量的同时避免多个会话各自回复带来的混乱。",
"""Workers never interact with humans directly. Their reasoning process and tool calls stay out of external channels. Instead, each Worker reports its status to the Router layer, which handles all replies to the user. This way, the system keeps both its concurrency and the quality of its output, without the confusion of several sessions replying separately."""))
DOC.append(('p',
"在多任务并发执行时，各个 Worker 独立推进任务，同层 Worker 之间通常也不需要直接通信。多个 Worker 在具体执行中的冲突往往出现在同一个 Pull Request 等共享工作环境中；只要它们都订阅了对应的 Thread，就会收到相同的事件通知（见 3.2 节），从而有机会自行发现和解决冲突，少数跨任务协同则由 Router 层中转。",
"""When tasks run concurrently, each Worker works on its own task, and peer Workers usually do not need to communicate directly. Conflicts between Workers tend to arise in a shared working environment, such as the same Pull Request. As long as the Workers involved all subscribe to that environment's Thread, they receive the same event notifications (Section 3.2) and have a chance to spot and resolve the conflict on their own. The Router layer relays the few cases that need coordination across tasks."""))
DOC.append(('p',
"与 Router 层类似，每个 Worker Session 在内部也不必局限于单个会话：在执行复杂单任务时，Worker 内部可以再创建 Subagent，也可以本身就是一个 Agent Team，这些对上层的 Router 层保持透明。这一结构既适用于代码协作场景（同时推进多个独立的问题复现、Pull Request 评审与特性开发而互不阻塞），也适用于个人助手场景：虽然个人助手在界面上通常只提供一个单会话的聊天页面，但当用户在同一对话框中同时讨论多个不同话题时，前端的单一聊天页负责维持交互的连续性，而底层可以为每个话题分别分派 Worker，并行推进任务、起草回复。",
"""Like the Router layer, a Worker does not have to be a single session internally. For a complex task, a Worker can create subagents or be an Agent Team itself, and this is transparent to the Router layer above it. The same structure fits code collaboration, where independent tasks such as reproducing issues, reviewing Pull Requests, and developing features can proceed at once without blocking each other. It also fits personal agent scenarios, even though a personal agent usually offers only a single chat page. When a user discusses several topics at once in that chat, the page keeps the conversation continuous. Meanwhile, the backend can dispatch a separate Worker for each topic to work on tasks and draft replies in parallel."""))

# ---------------- 3. 事件驱动 ----------------
DOC.append(('h2', "3. 事件驱动", "3. Event-Driven Triggers", "s3"))
DOC.append(('p',
"要让 Super-agent 具备 *主动* 性，首先需要改变系统的驱动方式。驱动 Agent 的主要输入不再是人类在 Session 中逐条键入的提示词，而是环境中的半结构化事件。在 Super-agent 中，群聊消息、邮件与日程提醒、代码审查评论、CI 运行结果等环境事件被称为 **Trigger**。通过监听并响应 Trigger，Agent 不必再像单 Session 模式下那样，等人类下达指令才被动执行一次。",
"""To make a Super-agent **proactive**, we first need to change what drives the system. The agent's main input is no longer prompts that a human types into a session one at a time, but semi-structured events from the environment. In a Super-agent, these environmental events, such as group chat messages, emails, calendar reminders, code review comments, and CI results, are called **Triggers**. Because the agent listens for and responds to Triggers, it no longer has to wait for a human command before each run, as a single-session agent must."""))
DOC.append(('p',
"围绕一条环境事件从进入到处理的生命周期，下文将依次讨论四个递进的问题：如何通过程序与模型结合的 **两级策略** 过滤大量噪音（3.1 节）、如何通过 **订阅与直通** 机制将事件路由给 Worker（3.2 钮）、如何利用 **Inline & Spill 与链式召回** 向模型高密度地注入与按需召回上下文（3.3 节），以及如何利用 **投机执行** 根据环境信号在后台提前行动（3.4 节）。",
"""The subsections below follow an environmental event from arrival to processing, in four steps that build on each other. First, **two-stage policies** that combine code and models filter out the large volume of noise (Section 3.1). Next, the **subscription and pass-through** mechanism routes events to Workers (Section 3.2). **Inline & Spill and Chain of Recall** then inject dense context into the model and recall more of it on demand (Section 3.3). Finally, **speculative execution** lets the agent act ahead in the background based on environmental signals (Section 3.4)."""))
DOC.append(('h3', "3.1 事件过滤", "3.1 Event Filtering", "s3-1"))
DOC.append(('p',
"在接入真实的群聊与代码平台后，环境事件流呈现出显著的“高噪音、低触发率”特征，绝大多数日常消息并不需要 Agent 介入。如果对每个事件都调用大模型从头判断，延迟和算力成本都会难以承受。借鉴计算机系统中的 **Fast Path / Slow Path** 思想，大模型推理可以看作一条灵活但高成本的 Slow Path，而将已经明确且稳定的高频判断固化为确定性代码，则构成了低延迟、低成本的 Fast Path。",
"""Once connected to real group chats and code platforms, the system sees a noisy event stream with a low trigger rate: the vast majority of everyday messages need no action from the agent. Having a large model judge every event from scratch would add too much latency and use too much compute. Borrowing the **Fast Path / Slow Path** idea from computer systems, we treat large-model reasoning as a flexible but expensive Slow Path. Frequent, well-defined, stable judgments can instead become deterministic code, which serves as a low-latency, low-cost Fast Path."""))
DOC.append(('p',
"因此，事件进入系统后的第一步是过滤，目标是在调用大模型之前先用确定性策略筛除噪音，只将需要语义理解的候选事件交给模型判断。我们采用程序策略与大模型相结合的 **两级过滤** 机制：",
"""So the system filters every incoming event first. Deterministic policies remove noise before any large model is called, and only candidate events that need semantic understanding go to the model. We use **two-stage filtering** that combines programmatic policies with a large model:"""))
DOC.append(('list',
["**程序层策略（作为 Fast Path）：**针对事件来源、群组范围、用户或机器人白名单等确定性条件，直接通过代码进行快速准入检查，例如对不同来源分别设置“仅响应明确请求”“作为候选事件”或“直接忽略”，在调用模型前滤除大部分无关消息。",
 "**语义层策略（作为 Slow Path）：**通过程序层准入的候选事件交给 LLM，由它根据用提示词编写的策略和上下文判断是否需要行动。语义层同时作为面向人类的自然语言扩展点，方便随时通过提示词开关或新增策略，如下图所示："],
["**Programmatic policies (Fast Path):** Code runs fast admission checks on deterministic conditions such as the event source, the group, and user or bot allowlists. For example, each source can be set to \"respond only to explicit requests\", \"treat as candidate events\", or \"ignore\". These checks drop most irrelevant messages before any model is called.",
 "**Semantic policies (Slow Path):** Candidate events that pass the programmatic checks go to the LLM, which decides whether to act based on the context and on policies written as prompts. The semantic stage also serves as a natural-language extension point, so humans can turn policies on or off, or add new ones, through prompts at any time, as shown below:"],
"ul"))
DOC.append(('fig',
"figs/superagent/05-two-stage-filter.png",
"图 5 · 两级过滤：先由程序层策略筛除大部分无关消息，再交由语义层策略判断。",
"Figure 5 · Two-stage filtering: programmatic policies first screen out most irrelevant messages, and semantic policies judge the rest."))
DOC.append(('h3', "3.2 事件路由", "3.2 Event Routing", "s3-2"))
DOC.append(('p',
"第 2 节引入的全局 Router 层负责维持跨信道的连续性，但如果已分配任务的每个后续事件仍需经由 Router 层转发，这一全局节点依然会承受大量负载，推高系统的响应延迟。因此，Fast / Slow Path 同样适用于过滤后的事件路由。全局 Router 层仅负责新任务的冷启动与跨任务协调，而已确定归属关系的后续事件由程序直接发往对应的 Worker 会话，无需经由 Router 层转发。",
"""The global Router layer from Section 2 keeps interaction continuous across channels. But if every follow-up event for an assigned task still had to pass through the Router layer, this single global node would carry a heavy load and slow down responses. So the Fast / Slow Path split also applies to routing filtered events. The Router layer handles only cold starts of new tasks and cross-task coordination, while code sends follow-up events directly to the Worker Session that owns them."""))
DOC.append(('p',
"在实际工作流中，同一个 GitHub Pull Request、同一个 IM 话题或同一封往来邮件串下的连续事件构成一条事件流，即 **Thread**：",
"""In a real workflow, consecutive events on the same GitHub Pull Request, IM topic, or email chain form an event stream, which we call a **Thread**:"""))
DOC.append(('fig',
"figs/superagent/06-thread.png",
"图 6 · Thread 示例：同一个 IM 话题或同一个 GitHub Pull Request 下的连续 Trigger 构成一条 Thread。",
"Figure 6 · Thread example: consecutive Triggers under the same IM topic or GitHub Pull Request form a Thread."))
DOC.append(('p',
"在 Router 层根据某个 Thread 的初始事件创建 Worker Session 后，该 Worker 会直接订阅对应的 Thread，从而将事件路由分为如下图所示的两条路径：",
"""When the Router layer creates a Worker Session for the first event in a Thread, that Worker subscribes to the Thread directly. From then on, event routing follows one of the two paths shown below:"""))
DOC.append(('list',
["**已订阅（Fast Path）：**同一 Thread 下的后续事件由程序直通已订阅的 Worker，无需 Router 层再次调用工具转发。若新事件超出了当前任务的范围，Worker 也可取消订阅或交回 Router 层重新分派。",
 "**未订阅（Slow Path）：**Router 层仍可观测所有事件以掌握全局状态，但仅负责判断和分派尚未被订阅的新事件。"],
["**Subscribed (Fast Path):** Code passes follow-up events in the Thread straight through to the subscribed Worker, so the Router layer does not need another tool call to forward them. If a new event falls outside the current task, the Worker can unsubscribe or hand the event back to the Router layer to be dispatched again.",
 "**Unsubscribed (Slow Path):** The Router layer can still see every event, which lets it track global state, but it only evaluates and dispatches new events that have no subscriber yet."],
"ul"))
DOC.append(('fig',
"figs/superagent/07-sub-pass.png",
"图 7 · 订阅与直通：初始事件经由 Router 层创建 Worker 并建立订阅，同一 Thread 的后续事件直接发往该 Worker。",
"Figure 7 · Subscription and pass-through: the initial event goes through the Router layer to create a subscribed Worker, and follow-up events in the same Thread go directly to that Worker."))
DOC.append(('p',
"此外，Thread 与 Worker 之间的订阅是多对多的关系。一个 Worker 可以同时订阅多个相关的 Thread，同一个 Thread 也可以被多个 Worker 订阅。当多个 Worker 在同一个工作环境或讨论中发生交集时，该 Thread 下的新事件会同时直通给所有订阅它的 Worker，使它们无需点对点通信，也有机会获知彼此的操作并自行解决冲突。而在输出侧，Worker 仍将关键结论汇报给 Router 层，由 Router 层统一向用户回复并同步全局记忆。",
"""Subscriptions between Threads and Workers are many-to-many. A Worker can subscribe to several related Threads, and a Thread can have several subscribed Workers. When Workers overlap in the same working environment or discussion, each new event in the shared Thread passes straight through to all of its subscribers at once. The Workers then have a chance to learn what the others are doing and resolve conflicts themselves, without point-to-point communication. On the output side, Workers still report key conclusions to the Router layer, which handles all replies to the user and keeps global memory in sync."""))
DOC.append(('h3', "3.3 上下文组织", "3.3 Context Organization", "s3-3"))
DOC.append(('p',
"在事件经过过滤与路由、进入目标 Session 后，下一个问题是应当向模型的上下文窗口注入多少信息。由于系统输入从有限的人类提示词转向了环境持续产生的半结构化事件，工具调用与事件注入的结构设计变得更加重要。注入过多会挤占窗口、稀释模型注意力，注入过少又会迫使模型反复调用工具读取，增加执行步数。浪费上下文窗口，就是浪费模型的智能。",
"""After an event has been filtered and routed to its target session, the next question is how much information to put into the model's context window. The input is no longer a limited number of human prompts but semi-structured events that the environment produces continuously, so the design of tool calls and event injection matters more. Inject too much, and the window fills up, diluting the model's attention. Inject too little, and the model has to call tools again and again to read context, which adds execution steps. Wasting the context window is wasting the model's intelligence."""))
DOC.append(('p',
"为此，我们可以将有限的上下文窗口当作 Cache 来管理。借用编译优化与计算机系统中的概念，上下文注入的设计可以归纳为两个基本操作。**Inline** 是指将近期很可能用到的信息直接内联进当前上下文窗口，以省去额外的工具调用往返。**Spill** 则是指将超出窗口预算或低频使用的完整信息留在上下文窗口之外，仅在窗口内保留引用或摘要，供模型按需读取。",
"""We can therefore treat the limited context window as a cache. In terms borrowed from compiler optimization and computer systems, context injection comes down to two basic operations. **Inline** puts information likely to be needed soon directly into the current context window, saving extra tool-call round trips. **Spill** keeps full information outside the window when it exceeds the budget or is rarely used, and leaves only a reference or summary in the window, through which the model can read the full information on demand."""))
DOC.append(('p',
"结合计算机系统设计中经典的 **局部性（Locality）** 思想，我们可以用 **Inline & Spill** 对事件注入和工具调用逐步优化：",
"""Combined with **locality**, a classic idea in computer systems design, **Inline & Spill** can improve event injection and tool calls step by step:"""))
DOC.append(('list',
["**从最少信息开始：**最初只提供当前对象的 ID 和内容摘要。",
 "**利用局部性逐步 Inline 关联信息：**将近期很可能用到的信息 Inline 到上下文中，先附上紧密关联对象的 ID，再附带时空相邻的内容，例如内容前 50 字、IM 消息的前后相邻消息与所回复的消息，或代码评论所在评审讨论中的相邻评论。",
 "**超出上限则 Spill：**对无法全部 Inline 的长内容设定较小的长度上限，将超出部分 Spill 到窗口之外。一种简单直接的做法是截断超出部分并保留续读入口，模型需要完整内容时再调用工具读取。"],
["**Start with minimal information:** At first, give the model only the current object's ID and a summary of its content.",
 "**Progressively Inline related information via locality:** Inline what the model is likely to need soon. Start with the IDs of closely related objects, then add content that is adjacent in space or time. Examples are the first 50 characters of the content, the IM messages around a message and the one it replies to, and neighboring comments in the same code review discussion.",
 "**Spill content over the limit:** Set a small length cap for long content that cannot be inlined in full, and Spill the excess outside the window. A simple way to do this is to truncate the content and leave a pointer to where it continues, so the model can call a tool to read the rest when it needs to."],
"ol"))
DOC.append(('p',
"此外，在大量后续事件直通 Worker、且系统在长期运行中累积了许多历史任务后，Router 层既不能把所有任务的全量历史都放入自己的上下文窗口，又需要在用户跨信道提起某个旧任务时找回上下文。将 Inline & Spill 一致地应用到系统中的各类对象后，就得到了一种按需展开的多跳检索机制，即 **链式召回（Chain of Recall）**。这种链式召回过程缓解了 Router 层在长程中丢失先前信息的问题，如下图所示：",
"""The Router layer has a context problem of its own. Many follow-up events pass straight through to Workers, and past tasks build up over long-running operation, so the Router layer cannot keep every task's full history in its context window. Yet when a user brings up an old task in another channel, the Router layer still has to recover that task's context. Applying Inline & Spill consistently to every kind of object in the system gives an on-demand, multi-hop retrieval mechanism: **Chain of Recall**. It reduces how much earlier information the Router layer loses over long runs, as shown below:"""))
DOC.append(('fig',
"figs/superagent/08-chain-recall.png",
"图 8 · 链式召回：每次召回的对象均内联下一跳关联对象的 ID，支持沿引用关系逐跳展开上下文。",
"Figure 8 · Chain of Recall: each recalled object inlines the IDs of next-hop objects, letting context expand hop by hop along references."))
DOC.append(('p',
"具体来说，系统为 Trigger、Thread 和 Worker Session 等对象赋予唯一 ID，并在注入时内联紧密关联对象的 ID，使这些对象在底层构成一张引用图。由于每一次调用工具召回的对象本身同样遵循 Inline & Spill，其返回结果中又会内联下一跳关联对象的摘要与 ID，模型便可以从当前事件出发，顺着引用关系逐步按需召回上下文。",
"""The system gives objects such as Triggers, Threads, and Worker Sessions unique IDs, and inlines the IDs of closely related objects when it injects one. These IDs link the objects into a reference graph. Each object recalled through a tool call also follows Inline & Spill, so the returned result inlines the summaries and IDs of the next-hop objects. Starting from the current event, the model can then follow these references and recall context hop by hop, as far as it needs."""))
DOC.append(('p',
"例如从一条当前消息读取所在 Thread，再从 Thread 内联的 ID 追踪到相关的 Worker Session，进而找到该 Worker 关联的另一个代码评审 Thread。",
"""For example, the model can start from the current message's Thread, follow an inlined ID to a related Worker Session, and then find another code review Thread linked to that Worker."""))
DOC.append(('h3', "3.4 提前行动", "3.4 Acting Ahead", "s3-4"))
DOC.append(('p',
"借鉴计算机系统中的 **投机执行（Speculative Execution）** 思想，Agent 可以在还不确定结果是否会被采用时，根据环境信号在后台提前尝试，通过消耗额外的后台算力来减少人类的等待与介入成本。结果有价值就交付，没有价值就丢弃。",
"""We also borrow **speculative execution** from computer systems. Based on environmental signals, the agent starts work in the background before it knows whether the result will be used. It uses extra background compute so that people wait less and need to step in less often. Results that turn out to be useful are delivered, and the rest are discarded."""))
DOC.append(('p',
"在个人助手场景下，当收到一封会议邀约邮件或待办消息时，Agent 可以先在后台核对日程冲突、搜集相关背景资料并备好回复草稿，待用户过目后即可直接确认发出。在研发协作场景下同样如此，例如我们在公司的 DeepSeek Harness 内部用户群中配置了一条“静默复现并修复”策略：当群里有人反馈问题或讨论改动方案时，Agent 先在后台尝试复现并寻找修复方案，只有在确认问题并找到简单的修复方案后，才会把结果交付给用户，否则全程保持安静。",
"""In personal agent scenarios, when a meeting invitation email or a to-do message arrives, the agent can check for calendar conflicts, gather background information, and draft a reply in the background. The user then only needs to look over the draft and send it. The same approach works for R&D collaboration. In our internal DeepSeek Harness user group, for example, we configured a \"silently reproduce and fix\" policy. When someone reports an issue or discusses a proposed change, the agent first tries to reproduce the issue and find a fix in the background. It delivers a result only after it has confirmed the issue and found a simple fix. Otherwise, it stays quiet the whole time."""))
DOC.append(('fig',
"figs/superagent/09-speculative.png",
"图 9 · 投机执行示例：群内还在讨论解决方案时，Super-agent 已在后台提交了修复 Pull Request。",
"Figure 9 · Speculative execution example: while the group is still discussing a solution, the Super-agent has already opened a Pull Request with a fix in the background."))

# ---------------- 4. 面向人的交互 ----------------
DOC.append(('h2', "4. 面向人的交互", "4. Full-Duplex Multi-Channel Interaction", "s4"))
DOC.append(('p',
"第 2 节的双层架构从上下文层面保证了跨信道的 *连续*，但要在实际的人机交互体验中同时做到 *连续* 与 *高效*，还需要在交互方式与交互渠道上解决两个问题：一是如何通过 **异步 ReAct Loop** 消除后台耗时操作对前台对话的阻塞，使会话无需等待上一个命令或任务完成即可随时接受新指令（4.1 节）；二是当交互发生在用户熟悉的不同工作信道时，如何让系统的输出方式匹配对应信道的带宽与人的使用习惯（4.2 节）。",
"""The two-level architecture in Section 2 keeps interaction **continuous** across channels at the level of context. But to make day-to-day interaction both **continuous** and **productive**, two more problems need solving: how the interaction works and where it happens. The first is to keep time-consuming background operations from blocking the foreground conversation. An **asynchronous ReAct loop** solves this, so the session can accept new instructions at any time without waiting for a previous command or task to finish (Section 4.1). The second is to tailor the content and level of detail of the agent's responses to each communication channel and how people communicate there (Section 4.2)."""))
DOC.append(('h3', "4.1 全双工交互", "4.1 Full-Duplex", "s4-1"))
DOC.append(('p',
"在经典的 ReAct Loop 中，模型发起一次同步的 `run()` 工具调用后，循环会阻塞，直到工具执行完毕并返回最终结果，在此期间会话无法响应任何新的用户输入。要消除这一阻塞，需要将对话从一问一答的半双工模式转变为全双工模式，如下图所示：",
"""In a classic ReAct loop, when the model makes a synchronous `run()` tool call, the loop blocks until the tool finishes and returns its final result. Until then, the session cannot respond to anything new from the user. To remove this blocking, the conversation has to move from a turn-based, half-duplex mode to a full-duplex one, as shown below:"""))
DOC.append(('fig',
"figs/superagent/10-react-loops.png",
"图 10 · 经典 ReAct Loop 与异步 ReAct Loop 对比：异步调用立即返回 Started 通知，后台工具运行期间仍可响应新消息。",
"Figure 10 · Classic and asynchronous ReAct loops compared: an asynchronous call returns a Started notice immediately, and the session can still respond to new messages while background tools run."))
DOC.append(('p',
"为此，我们将耗时的命令与子任务工具调用改为异步的 `start()` 和 `stop()`，构成 **异步 ReAct Loop**。模型调用 `start()` 后立即收到“已启动（Started）”的返回，循环不再等待该工具；在后台工具执行完成后，系统再将最终结果作为一条新的事件消息投递进会话；同时，模型也可以根据上下文调用 `stop()` 主动终止执行时间过长的后台命令。",
"""To do this, we replace time-consuming command and tool calls with asynchronous `start()` and `stop()` calls, turning the loop into an **asynchronous ReAct loop**. A call to `start()` returns \"Started\" immediately, and the loop does not wait for the tool. When the tool finishes in the background, the system delivers its final result to the session as a new event message. Based on the context, the model can also call `stop()` to end a background command that runs too long."""))
DOC.append(('p',
"由此，前台对话响应与后台任务执行得以解耦，Agent 在后台运行耗时任务的同时也能响应人类输入。新输入在当前推理步结束后即被处理，不必等待后台工具完成。",
"""With the foreground conversation decoupled from background tasks, the agent can respond to people while time-consuming tasks run in the background. New input is handled as soon as the current inference step ends, rather than after background tools finish."""))
DOC.append(('p',
"这一异步任务机制已经在 DeepSeek Harness 中实现，但尚未默认开启。",
"""DeepSeek Harness already implements this asynchronous task mechanism, but it is not yet enabled by default."""))
DOC.append(('h3', "4.2 多信道交互", "4.2 Multi-Channel", "s4-2"))
DOC.append(('p',
"不同工作信道具有不同的信息密度与交互习惯，系统的输出需要与之匹配。如果将面向单人终端的交互方式直接搬入群聊，把冗长的推理过程与密集的工具调用原样输出，在多人协作中极易造成信息过载。",
"""People communicate differently in group chats, email, and GitHub discussions. The agent needs to adjust both the level of detail and the way it responds to suit each channel. Detailed reasoning and tool-call logs may suit a single-user terminal, but posting them unchanged in a group chat can overwhelm participants with information."""))
DOC.append(('p',
"在 Super-agent 中，双层架构已经解决了其中一部分问题：具体任务中冗长的推理过程和密集的工具调用都被隔离在 Worker Session 内部，不会直接输出到外部信道，而由 Router 层统一负责对外交互。在此基础上，系统还需要接入用户日常使用的各类工作环境，并通过提示词针对不同信道定制交互规范：",
"""In a Super-agent, the two-level architecture already solves part of this problem. Each task's verbose reasoning process and frequent tool calls stay inside its Worker Session and never go straight to an external channel, while the Router layer handles all external interaction. Beyond that, the system needs to connect to the working environments users rely on every day and use prompts to set interaction norms for each channel:"""))
DOC.append(('list',
["**IM 等即时通讯信道：**侧重低打扰的轻量沟通，像人类同事一样只在需要决策或验收时发送通知，只问直接问题、给简短结论。我们验证过的一条简单有效的硬性规定是单次回复不超过 100 词。",
 "**GitHub、邮件与文档等异步信道：**侧重结构化、高信息密度的异步交付，例如在创建或更新 Pull Request 时按项目规范撰写完整的问题背景、改动说明与验证结果，或在个人助手场景下直接起草结构化的邮件与文档摘要。"],
["**IM and other instant messaging channels:** Keep communication light and interrupt people as little as possible. Like a human colleague, notify people only when a decision or sign-off is needed, ask only direct questions, and give short conclusions. One simple, effective hard rule we have verified is a cap of 100 words per reply.",
 "**Asynchronous channels such as GitHub, email, and documents:** Deliver structured, information-dense output. For example, when creating or updating a Pull Request, write out the full problem background, the change description, and the verification results according to the project's conventions. In personal agent scenarios, draft structured emails and document summaries directly."],
"ul"))

# ---------------- 5. 计算、状态与环境的分离 ----------------
DOC.append(('h2', "5. 计算、状态与环境的分离", "5. Separating Compute, State and Environments", "s5"))
DOC.append(('p',
"现有的本地 Agent 默认将推进 Agent Loop 的 **计算**、需要持久保存的会话 **状态**，以及代码仓库与本地工具链等执行 **环境** 绑定在同一台设备上。一旦设备休眠或离线，Agent 就会停止运行，且无法访问其他设备上的环境。要让 Super-agent 做到 *持久* 在线并灵活接入各类真实工作环境，我们可以借鉴计算机系统中 **存算分离（Compute-Storage Separation）** 的思想，分两步解耦这三者的绑定：第一步先将推进 Agent Loop 的计算与持久化的会话状态分离，使 Agent 摆脱单机生命周期限制、实现云端持久在线（5.1 节）；第二步再将云端的 Agent Loop 与重状态的执行环境解耦，让真实工作环境留在原地并支持跨设备访问（5.2 节）。",
"""By default, local agents tie three things to one device: the **compute** that runs the Agent Loop, the session **state** that must persist, and the execution **environment**, such as code repositories and local toolchains. The agent stops whenever the device sleeps or goes offline, and it cannot reach environments on other devices. To keep a Super-agent **persistently** online and connected to the real working environments its tasks need, we borrow **compute-storage separation** from computer systems and decouple the three in two steps. First, we separate compute from session state, which frees the agent from the lifecycle of any single machine and keeps it persistently online in the cloud (Section 5.1). Second, we decouple the cloud-hosted Agent Loop from state-heavy execution environments, which can then stay where they are while the agent reaches them across devices (Section 5.2)."""))
DOC.append(('h3', "5.1 计算与状态分离", "5.1 Separating Compute from State", "s5-1"))
DOC.append(('p',
"推进 Agent Loop 的计算可以做成无状态的，需要持久保存的是会话状态。因此，第一层解耦是将推进 Agent Loop 的计算放入云端无状态的弹性计算容器中，而将 Session 等持久化状态存入数据库。无状态计算容器可以水平扩展、重启或替换，会话与任务的连续性则由持久化存储保障，从而使 Agent 摆脱单台本地设备的生命周期限制，实现云端持久在线。",
"""The compute that runs the Agent Loop can be stateless, and only the session state has to persist. So the first level of decoupling runs this compute in stateless, elastic cloud containers and keeps sessions and other persistent state in a database. The containers can scale out, restart, or be replaced, while persistent storage preserves the continuity of sessions and tasks. A local device that sleeps or goes offline no longer stops the agent, which stays persistently online in the cloud."""))
DOC.append(('h3', "5.2 计算与执行环境分离", "5.2 Separating Compute from Execution Environments", "s5-2"))
DOC.append(('p',
"在 Agent Loop 与会话状态常驻云端后，进一步的问题是如何访问任务所需的执行环境。模型工作所需的上下文很大一部分要通过工具调用从代码仓库、本地文件、依赖服务等执行环境中获取，从这个意义上说，广义的上下文也包含了执行环境本身。",
"""Once the Agent Loop and session state are in the cloud, the next question is how the agent reaches the execution environments its tasks need. Much of the context a model works with comes from tool calls against code repositories, local files, dependent services, and other execution environments. Broadly defined, then, context includes the execution environment itself."""))
DOC.append(('p',
"围绕这一问题，常见的思路有两种：一种是在云端启动沙箱、拉取代码并尝试重建和同步环境，但由于真实工作环境往往包含未提交的本地修改、私有凭据、内网服务依赖以及特定的硬件或工具链，在技术上同步这样的环境不仅成本很高，还容易出现信息遗漏；另一种是直接要求用户放弃本地环境、迁往云端工作，但对很多用户来说迁移成本过高。",
"""There are two common approaches. The first starts a sandbox in the cloud, pulls the code, and tries to rebuild and sync the environment. But real working environments often include uncommitted local changes, private credentials, dependencies on intranet services, and specific hardware or toolchains. Syncing all of that is expensive, and it is easy to miss something. The second asks users to give up their local environments and move their work to the cloud, a migration that is too costly for many users."""))
DOC.append(('p',
"既然难以复制和同步的是环境本身，就不必让执行环境跟着 Agent Loop 上云。第二层解耦是让 Agent Loop 在云端运行，而让重状态的执行环境留在原地，仅在端侧部署一个不保存会话状态的轻量 daemon，它只负责执行命令与返回结果，相当于把执行环境留在云端之外，由 Agent 按需读取其中的上下文。",
"""Since the hard part to copy and sync is the environment itself, there is no need to move it to the cloud along with the Agent Loop. The second level of decoupling runs the Agent Loop in the cloud and leaves state-heavy execution environments where they are. Each endpoint needs only a lightweight daemon, which keeps no session state and does nothing but execute commands and return results. The execution environment stays outside the cloud, and the agent reads context from it on demand."""))
DOC.append(('p',
"这一思路与 Anthropic 提出的“脑手分离”（Decoupling the brain from the hands）一致，同样让 harness 保持无状态，把会话日志存放在 harness 之外，并通过统一接口按需接入执行环境。两者的区别在于场景。那篇文章描述的是托管服务，主要讨论按需创建的沙箱和客户 VPC 内的资源；这里首先要接入的是用户日常使用、可能间歇在线的个人机器，上面有未提交的修改和本地凭据。因此，这种设计既支持 **BYOM（Bring Your Own Machine）**，即把用户日常使用的开发机或个人电脑接入云端 Agent，也支持接入云端托管机器或按需创建的计算环境。",
"""Anthropic's [\"Decoupling the brain from the hands\"](https://www.anthropic.com/research/managed-agents) takes the same approach: the harness stays stateless, session logs are stored outside it, and execution environments are connected on demand through a unified interface. The difference is the target scenario. Anthropic's article describes a managed service and mainly discusses sandboxes created on demand and resources inside customer VPCs. We first need to connect the personal machines people use every day, which hold uncommitted changes and local credentials and may be online only intermittently. Our design therefore supports **BYOM (Bring Your Own Machine)**, which connects a user's own development machine or personal computer to the cloud agent. It also supports cloud-hosted machines and compute environments created on demand."""))
DOC.append(('p',
"由此，一个 Agent 不再受限于单台机器，而是可以在不同的执行设备之间切换，根据任务需要选择环境来执行命令并获取环境中的上下文。它甚至能够支持间歇在线的设备，例如在用户的某台个人设备重新上线后，再由云端 Agent 自动触发并完成需要在该设备上执行的任务。下图展示了计算、持久化状态与各类执行环境分两层解耦后的结构：",
"""As a result, an agent is no longer tied to one machine. It can switch between execution devices, running commands and reading context in whichever environment a task needs. It can even work with devices that are only intermittently online: when a user's personal device reconnects, the cloud agent automatically starts and completes the tasks that need to run on that device. The diagram below shows the resulting structure, with compute, persistent state, and execution environments decoupled at two levels:"""))
DOC.append(('fig',
"figs/superagent/11-compute-storage.png",
"图 11 · 存算分离与执行环境解耦：Agent Loop 与持久化状态在云端分离，并通过端侧 daemon 按需接入各类执行环境。",
"Figure 11 · Compute-storage separation and decoupled execution environments: in the cloud, the Agent Loop is separate from persistent state and reaches different execution environments on demand through endpoint daemons."))

# ---------------- 6. Watchdog ----------------
DOC.append(('h2', "6. Watchdog", "6. Watchdog", "s6"))
DOC.append(('p',
"要实现 *持久* 在线，除了第 5 节的存算分离，还需要让系统在长期运行中能从异常中自动恢复。持久在线的分布式系统很难仅靠主系统内部逻辑保证长期可靠运行，需要在主系统之外引入独立的外部控制回路，即 **Control Loop**。",
"""Staying **persistently** online takes more than the compute-storage separation in Section 5: the system must also recover from anomalies automatically during long-running operation. A persistently online distributed system rarely stays reliable for long if it relies only on its internal logic. It needs an independent **Control Loop** outside the main system."""))
DOC.append(('p',
"同时，在 Agent 系统中，仅靠传统的进程存活探测或监控脚本是不够的，因为许多异常并非进程崩溃，而是模型在执行中陷入无效循环或偏离目标。因此，长期运行的 Agent 系统不仅需要监控基础设施的存活，还需要监控任务本身的进展。",
"""Agent systems also need more than traditional process liveness probes or monitoring scripts. Many anomalies are not crashes: the process is still running, but the model is stuck in an unproductive loop or has drifted from its goal. A long-running agent system therefore has to monitor task progress as well as infrastructure liveness."""))
DOC.append(('p',
"我们在主系统外部配置了一个独立的 **Watchdog Session**，用定时消息驱动它，构成外部的 Control Loop。Watchdog 除了处理接口报错、状态恢复失败等基础设施故障，还会由模型判断各个 Worker 是否有实质进展、方向是否偏离整体目标。发现异常时及时介入修复，遇到外部偶发故障则持续复查直至恢复正常。",
"""Our external Control Loop is an independent **Watchdog Session** that runs outside the main system and is driven by scheduled messages. The Watchdog handles infrastructure failures such as API errors and failed state recovery. It also uses the model to judge whether each Worker is making substantive progress or drifting from the overall goal. It fixes anomalies promptly and keeps rechecking transient external failures until they are resolved."""))
DOC.append(('p',
"由于 Watchdog 本身也是一个具备完整工具能力的 Agent Session，维护者可以用自然语言向它询问故障原因，也可以让它在线修正主系统的行为，例如增删提示词、调整触发规则。",
"""Because the Watchdog is itself an agent session with a full set of tools, maintainers can ask it in natural language why something failed. They can also have it correct the main system's behavior while the system runs, for example by adding or removing prompts or adjusting trigger rules."""))

# ---------------- 7. 初步实验 ----------------
DOC.append(('h2', "7. 初步实验", "7. Preliminary Experiments", "s7"))
DOC.append(('p',
"为了评估前文的核心调度与路由设计，我们从两个层面进行了初步实验：首先通过端到端实验对比双层架构、订阅直通与单 Session 方案（7.1 节），随后单独测试 Router 层的批处理（7.2 节）。由于实验基于合成负载与简化环境，部分设置还可以更加严谨，以下结果仅作为初步参考。",
"""We ran preliminary experiments on the core scheduling and routing designs at two levels: the whole system, and the Router layer on its own. The end-to-end experiment compares the two-level architecture with single-session designs and measures the effect of the subscription and pass-through mechanism (Section 7.1). The second experiment tests batching in the Router layer (Section 7.2). The experiments use synthetic workloads and simplified environments, and parts of the setup could be more rigorous, so the results below are indicative only."""))
DOC.append(('h3', "7.1 消融实验", "7.1 Ablation Study", "s7-1"))
DOC.append(('p',
"我们用群聊和 GitHub CI 消息流同时驱动四种端到端方案：单次实验包含约 300 条消息，其中约 20 条是工作请求，其余是闲聊、跟进、叫停和 CI 消息。编码工作用一个只消耗时间的工具代替，因此实验衡量的是系统的调度与协作能力，而非对单个任务的执行能力。每种方案重复运行 5 次。",
"""Four end-to-end designs ran at the same time, driven by a stream of group chat and GitHub CI messages. Each run had about 300 messages, of which about 20 were work requests. The rest were casual chat, follow-ups, cancellations, and CI messages. Coding work was simulated by a tool that simply consumes time, so the experiment measures the system's scheduling and coordination, not its ability to execute individual tasks. Each design was run 5 times."""))
DOC.append(('p',
"对比的四种方案包括 **Super-agent**、**去掉直通的 Super-agent**，以及两种提示词配置下的 **单 Session + Subagent 工具**。",
"""The four designs are **Super-agent**, **Super-agent without Pass-through**, and two versions of **Single Session with Subagent tool** that use different prompts."""))
DOC.append(('p',
"其中，**中性提示**写为 “Use a subagent for a piece of work when appropriate...”；**提示优先委派** 则写为 “Every message of the chat reaches you, so work you run yourself keeps stopping for new messages. Prefer handing each piece of work to a subagent of its own, and do only small things yourself...”。",
"""The **neutral prompt** reads \"Use a subagent for a piece of work when appropriate...\". The **delegation-first prompt** reads \"Every message of the chat reaches you, so work you run yourself keeps stopping for new messages. Prefer handing each piece of work to a subagent of its own, and do only small things yourself...\"."""))
DOC.append(('fig',
"figs/superagent/12-ablation.png",
"图 12 · 工作请求的累计到达曲线与四种方案的累计完成曲线（5 次实验运行均值；消息间隔与工作时长按 1/4 缩放，模型调用耗时为真实值）。",
"Figure 12 · Cumulative arrivals of work requests and cumulative completions under each of the four designs (mean of 5 runs; message intervals and work durations scaled by 1/4; model call times not scaled)."))
ABLATION_TABLE = """<table>
<thead><tr>
<th>方案 Design</th>
<th>任务完成时间 p50 / p95（分钟）<br>Task completion time p50 / p95 (min)</th>
<th>单次实验读缓存 token（全会话）<br>Cache-read tokens per run (all sessions)</th>
</tr></thead>
<tbody>
<tr><td>Super-agent</td><td>12.4 / 15.7</td><td>23.2M</td></tr>
<tr><td>Super-agent without Pass-through</td><td>12.6 / 15.5</td><td>31.8M</td></tr>
<tr><td>Single Session with Subagent tool, neutral prompt</td><td>20.4 / 29.5</td><td>6.1M</td></tr>
<tr><td>Single Session with Subagent tool, delegation prompt</td><td>13.8 / 29.0</td><td>10.8M</td></tr>
</tbody></table>"""
DOC.append(('rawtable', ABLATION_TABLE))
DOC.append(('note',
"注：每种方案重复运行 5 次；任务完成时间指从工作请求到结果消息的耗时。",
"Note: each design was run 5 times. Task completion time is measured from a work request to its result message."))
DOC.append(('p',
"从任务完成时间看，Super-agent 的 p50 与 p95 分别为 12.4 分钟与 15.7 分钟，显著优于带 Subagent 工具的单 Session。原因在于，带 Subagent 的单 Session 在实验场景下受提示词影响较大，主 Session 常常决定自己直接执行任务，导致总完成时间长、性能不稳定。在中性提示下，模型在 5 次运行中一次都没有调用 Subagent，所有工作都在主 Session 中进行并不断被新消息打断，p95 达到 29.5 分钟；改为提示优先委派后，模型在 5 次运行中有 4 次进行了委派，完成时间有所缩短但整体仍慢于 Super-agent，且剩下 1 次它判断工作“很小”而选择自己执行，形成了图中的紫色长尾。相比于在单 Session 中依赖提示词工程和模型临场判断分不分工，双层架构通过让 Router 不直接执行具体工作、Worker 仅接收所订阅 Thread 的消息，在系统层面上缓解了这一问题。",
"""Super-agent completes tasks in 12.4 minutes at p50 and 15.7 minutes at p95, markedly faster than Single Session with Subagent tool. The single-session design is slower because, in this experiment, it depends heavily on its prompt: the main session often decides to do the work itself, which makes completion times long and unstable. With the neutral prompt, the model did not call a subagent in any of the 5 runs. All work ran in the main session, new messages kept interrupting it, and p95 reached 29.5 minutes. With the delegation-first prompt, the model delegated in 4 of the 5 runs. Completion times dropped somewhat, but overall they were still longer than Super-agent's. In the remaining run, the model judged the work \"small\" and did it itself, which produced the purple long tail in the figure. A single session has to rely on prompt engineering and the model's on-the-spot judgment to decide whether to delegate. The two-level architecture mitigates this problem at the system level instead: the Router does not execute work itself, and each Worker receives only messages from the Threads it subscribes to."""))
DOC.append(('p',
"从系统开销看，由于维护了多个独立会话，Super-agent 单次实验的读缓存 token 高于单 Session，是以更多的 token 消耗换取更短且更稳定的完成时间。而在 Super-agent 内部去掉直通机制后，任务完成时间与完整版基本一致，但单次实验中 Router 需要做出的决定增加了约 30%，总读缓存 token 从 2323 万增加到 3177 万，增幅约 37%。这表明在实验负载下，直通机制不提高任务完成质量与速度，但为 Router Session 节省了可观的 token 与推理开销。",
"""Because Super-agent maintains several independent sessions, it uses more cache-read tokens per run than the single-session designs, trading tokens for shorter and more stable completion times. Super-agent without Pass-through finishes tasks in about the same time as Super-agent, but its Router makes about 30% more decisions per run, and total cache-read tokens rise from 23.2M to 31.8M, about 37% more. So under this workload, pass-through does not make tasks finish faster or better, but it substantially cuts the Router Session's token use and inference overhead."""))
DOC.append(('h3', "7.2 Router 层的批处理", "7.2 Router Layer Batching", "s7-2"))
DOC.append(('p',
"为了验证 2.1 节中单个常驻 Router Session 的吞吐上限与批处理机制，我们单独对 Router 层进行了压力测试：让 Router 调用真实模型、Worker 使用 Mock 模型，并将需要决定的 Trigger 到达速率从每分钟约 1 条逐步提升至约 40 条，观察平均 batch 大小、单次请求耗时与单个决定分摊的推理时间。",
"""To find out how much load a single long-lived Router Session can handle with the batching described in Section 2.1, we stress-tested the Router layer on its own. The Router called a real model, while the Workers used mock models. Step by step, we raised the arrival rate of Triggers that need a decision from about 1 to about 40 per minute. At each rate we measured the average batch size, the time per request, and the amortized inference time per decision. A decision can span several LLM requests, because the Router may reason over several steps or recall context through tool calls before it dispatches, so the time per decision can exceed the time per request."""))
DOC.append(('fig',
"figs/superagent/13-router-batching.png",
"图 13 · 不同 Trigger 到达速率下 Router Session 的 batch 大小、单次请求耗时与单个决定的分摊推理时间。",
"Figure 13 · Batch size, time per request, and amortized inference time per decision for the Router Session at different Trigger arrival rates."))
DOC.append(('p',
"如上图所示，当需要决定的 Trigger 到达速率从每分钟约 1 条升至约 40 条时，平均 batch 大小从 1.0 升至 2.8，而单次请求耗时仅从 2.5 秒增至 3.9 秒，增长慢于 batch 大小，从而使单个决定分摊的推理时间从 6.4 秒降至 1.6 秒。这意味着当外部事件突发拥堵时，Router 层能够通过自动合并积压事件提高有效吞吐。这也解释了为什么在 7.1 节中，即使去掉直通使 Router 的峰值负载增加，仍未触及单 Router 的吞吐瓶颈。因此在我们目前的团队规模下，无需过早对 Router 层做水平切分而牺牲全局上下文的连续性。",
"""As the figure above shows, when the arrival rate of Triggers that need a decision rises from about 1 to about 40 per minute, the average batch size increases from 1.0 to 2.8. The time per request grows only from 2.5 s to 3.9 s, more slowly than the batch size, so the amortized inference time per decision falls from 6.4 s to 1.6 s. In other words, when external events arrive in bursts, the Router layer raises its effective throughput by automatically merging the events that have piled up. Batching also explains the result in Section 7.1: removing pass-through raised the Router's peak load, yet a single Router still did not reach its throughput limit. So at our current team size, there is no need to shard the Router layer prematurely at the cost of global context continuity."""))

# ---------------- 8. 开放问题 ----------------
DOC.append(('h2', "8. 开放问题", "8. Open Problems", "s8"))
DOC.append(('p',
"第 2 至第 6 节介绍的五个模块构成了支撑 Super-agent 运转的基本架构，第 7 节的实验也验证了其中核心调度与路由机制在多任务并发下的效果。这套系统之所以能够以较低的复杂度运作，很大程度上是因为我们在当前阶段做出了一系列工程和场景简化。超出这些简化的适用范围后，在双层架构的扩展（8.1 节）、脱离 Session 后的人机协作（8.2 节）、上下文边界与 A2A（8.3 节），以及安全与隐私（8.4 节）上，仍有一些问题需要解决。",
"""Sections 2 through 6 describe the five modules that form the basic architecture of a Super-agent. The experiments in Section 7 show that its core scheduling and routing mechanisms work when many tasks run concurrently. The system can stay relatively simple largely because, at this stage, we have simplified both the engineering design and the scenarios we support. Beyond those simplifications, problems remain open in four areas: scaling the two-level architecture (Section 8.1), working with an agent without sessions (Section 8.2), context boundaries and agent-to-agent (A2A) communication (Section 8.3), and security and privacy (Section 8.4).""" ))
DOC.append(('list',
["**8.1 如何扩展双层架构**：在任务规模扩大、耦合度提高，超出单个 Router Session 的承载范围时，层内结构如何组织、何时需要水平切分、Worker 间何时需要直接通信仍无定论。",
 "**8.2 脱离 Session 之后如何与 Agent 协作**：当底层执行会话不再直接对应用户界面上的会话后，如何向用户呈现任务并提供自然的交互与项目管理形式成为新问题。",
 "**8.3 如何划分上下文边界并进行 A2A 协作**：当使用范围从个人或小团队扩展到更大的组织时，配备 Super-agent 实际上是在划分上下文共享与隔离的边界，跨边界协同即 Agent 间通信（A2A）。",
 "**8.4 如何保障安全与隐私**：事件驱动设计扩大了不可信输入的接触面，端云互信假设、凭据泄露风险等问题仍需解决。"],
["**8.1 How to Scale the Two-Layer Architecture**: When tasks grow larger and more tightly coupled than one Router Session can handle, the right structure for each layer is not yet settled.",
 "**8.2 How to Work with an Agent without Sessions**: Once the execution sessions underneath no longer map directly to conversations in the interface, how to present tasks to users becomes a new question.",
 "**8.3 How to Define Context Boundaries and Collaborate via A2A**: As use grows to larger organizations, provisioning Super-agents becomes, in effect, deciding which context is shared and which is isolated; cross-boundary collaboration is A2A communication.",
 "**8.4 How to Ensure Security and Privacy**: The event-driven design widens the surface exposed to untrusted input; cloud-endpoint trust assumptions and credential-leak risks still need solutions."],
"ul"))
DOC.append(('h3', "8.1 如何扩展双层架构", "8.1 How to Scale the Two-Layer Architecture", "s8-1"))
DOC.append(('p',
"前文通过“单常驻 Router Session + 订阅直通 + Worker 间不直接通信”的简化组合，以较小的工程代价覆盖了我们目前的大多数日常任务。但当任务规模扩大、耦合度提高，超出单个 Router Session 的承载范围时，具体的层内结构并无定论，Router 层何时需要水平切分、粒度如何划分，以及同层 Worker 之间何时需要引入直接通信、采用何种协作拓扑，仍有待在更多场景中检验。同时，系统与模型的协同设计（Co-design）也是一个值得探索的方向，针对 Router 层的事件判别、批量分派与上下文召回等任务进行专项训练，有可能进一步提升 Router 层的吞吐与决策性能。",
"""So far, a simple combination has covered most of our daily tasks at low engineering cost: a single long-lived Router Session, subscription and pass-through, and no direct communication between Workers. Once tasks grow larger and more tightly coupled than one Router Session can handle, the right structure for each layer is not yet settled. We still need to test more scenarios to find out when the Router layer should be sharded and how finely, and when peer Workers should communicate directly and in what collaboration topology. Co-designing the system and the model is another direction worth exploring. Training the model specifically for Router-layer work, such as judging events, dispatching in batches, and recalling context, may further improve the Router layer's throughput and decision quality."""))
DOC.append(('p',
"与此同时，前文中常驻的 Router 层配合基于引用图的链式召回，主要解决的是近期任务与会话历史的按需检索。当运行周期拉长到跨月甚至更长的时间跨度时，长程记忆便成为制约可扩展性的主要瓶颈。",
"""Memory also limits how far the system can scale. The long-lived Router layer, together with Chain of Recall over the reference graph, mainly handles on-demand retrieval of recent tasks and session history. Once the system has run for months or longer, long-term memory becomes the main bottleneck."""))
DOC.append(('h3', "8.2 脱离 Session 之后如何与 Agent 协作", "8.2 How to Work with an Agent without Sessions", "s8-2"))
DOC.append(('p',
"前文通过双层架构将底层的多会话管理对用户隐藏，使 Session 不再是产品设计的首要问题；但当底层的执行会话不再直接对应用户界面上的会话后，如何向用户呈现任务并提供自然的交互与项目管理形式，便成为了新的问题。我们认为，以聊天窗口为中心的交互在一定程度上是路径依赖的结果。交互可能可以更多地发生在领域特化的交互界面中，例如像本文的实例那样，让 Super-agent 直接在 GitHub 的 Issue 和 Pull Request 中工作；Session 也可以出于用户的使用习惯而在界面上保留，但用户看到的一个会话在底层未必只对应一个 Session。",
"""Because the two-level architecture hides multi-session management from users, sessions stop being the main concern of product design. But once the execution sessions underneath no longer map directly to conversations in the interface, a new question arises: how to present tasks to users, and what forms of interaction and project management feel natural. We think the chat window became the center of interaction partly through path dependence. More interaction may move into domain-specific interfaces, as with our Super-agent instance, which works directly in GitHub Issues and Pull Requests. Sessions can also remain in the interface because users are used to them, but one conversation the user sees need not correspond to one underlying session."""))
DOC.append(('p',
"同时，前文主要讨论了人类在任务发起与结果验收阶段的交互；但在模型能力快速演进的过渡期内，许多任务仍需要人类在中途参与，如何在产品设计中兼顾用户对关键细节的逐步干预与后台自主推进的效率，例如让用户在后台执行过程中随时介入、接管或与 Agent 实时协同工作，同样值得探索。",
"""The earlier sections mostly cover human interaction at the start of a task and at sign-off. But during this transition, while models are improving quickly, many tasks still need a person partway through. It is also worth exploring how product design can let users intervene step by step on key details without losing the efficiency of autonomous background work. For example, users could step in, take over, or work with the agent in real time at any point during background execution."""))
DOC.append(('p',
"总的来看，用户所需的项目管理与交互形式与具体的工作领域和个人风格密切相关，最终形态很可能是高度定制化的；而 DeepSeek Harness 由于采用开放的架构设计，也更容易支持这种定制化。",
"""Overall, the project management and interaction that users need depend heavily on their work domain and personal style, so the final design is likely to be highly customized. DeepSeek Harness has an open architecture, which makes such customization easier to support."""))
DOC.append(('h3', "8.3 如何划分上下文边界并进行 A2A 协作", "8.3 How to Define Context Boundaries and Collaborate via A2A", "s8-3"))
DOC.append(('p',
"前文讨论的始终是单个 Super-agent 实例内部的设计，默认其服务范围内的信息都汇总在同一个全局上下文中。但当使用范围从个人或小团队扩展到更大的组织时，组织在决定如何配备 Super-agent 时实际上是在划分上下文共享与隔离的边界。需要共享上下文的范围共用同一个实例，需要隔离的范围则各自独立配备。",
"""So far we have discussed the design of a single Super-agent instance and assumed that all information within its scope is gathered in one global context. As use grows from individuals and small teams to larger organizations, deciding how to provision Super-agents becomes, in effect, deciding which context is shared and which is isolated. Parts of an organization that need shared context share one instance, and parts that need isolation each get their own."""))
DOC.append(('p',
"进一步看，一旦组织内或组织间存在多个彼此隔离的实例，例如每个成员各自的个人助手与团队共用的 Super-agent 之间，此时跨边界的协同就是 Agent 间通信（A2A，不特指某个协议）。在互不共享底层上下文、各自代表不同权限边界的前提下，如何实现安全、可靠的 A2A 通信与协作，仍需进一步探索。",
"""Once isolated instances exist within or across organizations, collaboration across their boundaries is A2A communication, for example between each member's personal agent and the team's shared Super-agent. Here A2A means agent-to-agent communication in general, not a specific protocol. We still need to work out how agents that share no underlying context and each represent a different permission boundary can communicate and collaborate securely and reliably."""))
DOC.append(('h3', "8.4 如何保障安全与隐私", "8.4 How to Ensure Security and Privacy", "s8-4"))
DOC.append(('p',
"第 3 节的事件驱动设计让 Agent 能够被更广泛的环境驱动，但也增加了接触不可信输入的风险。如果没有办法很好的解决安全与隐私问题，那么 Super-agent 只有在一个很小且可信的范围才能工作。",
"""The event-driven design in Section 3 lets a wider range of environments drive the agent, but it also exposes the agent to more untrusted input. Unless security and privacy are handled well, a Super-agent can only work within a very small, trusted scope."""))
DOC.append(('p',
"例如，第 5 节将 Agent Loop 部署在云端、并在各类执行设备上安装轻量 daemon，这一设计默认建立在云端与端侧环境彼此受信任的前提之上。但当云端的 Agent Loop 持续接入外部环境事件、而端侧设备上又存有私有代码、敏感数据与本地凭据时，这种跨设备连接便引入了显著的安全与隐私隐患。一旦云端的 Agent Loop 遭遇服务端入侵或提示词注入而被攻破，其连接的全部端侧设备都面临被控制的潜在风险。",
"""For example, the design in Section 5 runs the Agent Loop in the cloud and installs lightweight daemons on execution devices. It implicitly assumes that the cloud and the endpoints trust each other. But the cloud-hosted Agent Loop keeps taking in external events, while endpoint devices hold private code, sensitive data, and local credentials. Connecting the two creates significant security and privacy risks. If a server-side intrusion or a prompt injection compromises the Agent Loop, every endpoint device connected to it could be taken over."""))
DOC.append(('p',
"此外，即使云端未被攻破，只要端侧环境中的凭据能够进入模型的上下文，正常执行过程中同样存在凭据泄露的风险；因此还需要设计相应的机制，让 Agent 能够在完全不接触凭据本身的情况下使用凭据。如果这一架构要走向更广泛的应用，就需要在能够从多样化的环境中召回上下文的同时，解决上述安全与隐私问题。",
"""Credentials can leak even if the cloud is never compromised. As long as credentials on an endpoint can enter the model's context, normal execution can expose them. The agent therefore needs a way to use credentials without ever seeing them. For this architecture to be used more widely, it has to solve these security and privacy problems while keeping its ability to recall context from many different environments."""))

# ---------------- 9. 结语 ----------------
DOC.append(('h2', "9. 结语", "9. Conclusion", "s9"))
DOC.append(('p',
"回顾整套设计，我们并没有提出全新的理论，而是将计算机系统中经典的工程思想应用到了 Agent 系统的构建中。具体的实现方式会随技术发展而演进，但我们认为背后的系统设计思路有更长期的参考价值。目前，我们基于这套思路和 DeepSeek Harness 构建的内部 Super-agent 实例已经在持续运行，日常参与问题复现与修复、代码审查响应与 DeepSeek Harness 自身的迭代。",
"""Rather than proposing new theory, this design applies classic engineering ideas from computer systems to building agent systems. Specific implementations will change as the technology develops, but we believe the system design ideas behind them will remain useful for longer. Our internal Super-agent instance, built on these ideas and on DeepSeek Harness, is already running continuously. It helps every day with reproducing and fixing issues, responding to code reviews, and developing DeepSeek Harness itself."""))
DOC.append(('p',
"正如开篇所述，随着大模型执行单个任务越来越少需要人工干预，限制生产力进一步提升的瓶颈正在转向人的注意力。通过双层架构、事件驱动、异步多信道交互、存算分离与外部 Watchdog，系统在底层接管了繁琐的会话管理与上下文同步，使人类得以从具体的执行细节进一步上移到更高层的决策与验收。",
"""As we noted at the start, large models need less and less human intervention on individual tasks, so the bottleneck to further productivity gains is shifting to human attention. Together, the two-level architecture, event-driven design, asynchronous multi-channel interaction, compute-storage separation, and an external Watchdog let the system take over the tedious work of managing sessions and syncing context. People can then move further up, from execution details to higher-level decisions and sign-off."""))
DOC.append(('p',
"在这种形态下，Agent 不再只是一个被动等待指令的对话窗口，而是演进为数字环境中持续在线的自主协作者：面向个人，它可以是跨设备协助处理日常事务的个人助手；面向团队，它融入研发工作流，承接并推进具体任务。我们相信，随着模型能力与底层系统架构的共同演进，这种更自主的工作方式有望成为人机协作的常态。",
"""Built this way, an agent is no longer only a chat window that waits for instructions. It becomes an autonomous collaborator that stays online in the digital environments people use. For individuals, it can be a personal agent that helps with daily tasks across devices. For teams, it becomes part of the R&D workflow, taking on tasks and moving them forward. We believe that as models and system architectures evolve together, this more autonomous way of working could become the norm in human-agent collaboration."""))

# ---------------- 结尾说明 / 作者致谢 ----------------
DOC.append(('quote',
"本文的部分设计已在 [dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) 中实现（点击前往 GitHub 仓库）。该插件只是一种为了验证技术路线而提供的原型，并非 DeepSeek 的正式产品。",
"Parts of the design in this article are implemented in [dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype). This plugin is only a prototype for validating the technical approach, not an official DeepSeek product."))
DOC.append(('quote',
"本文源于 DeepSeek Harness 团队的共同实践。Yujia Qiao 完成了系统实现和本文写作，Huanqi Cao, Zui Chen, Xieting Chu, Tianyi Cui, Shiyuan Feng, Yudong Han, Kexin Liu, Shichun Liu, Gesi Luo, Yifan Shi, Tongrui Xiong, Hanxiang Xu，C.C. Yu, Ziya Zhang, F. Zhou 等参与审阅讨论并提供反馈。系统的实现与文章的形成，离不开团队日常的交流与积累。",
"This article is based on shared work by the DeepSeek Harness team. Yujia Qiao implemented the system and wrote the article. Huanqi Cao, Zui Chen, Xieting Chu, Tianyi Cui, Shiyuan Feng, Yudong Han, Kexin Liu, Shichun Liu, Gesi Luo, Yifan Shi, Tongrui Xiong, Hanxiang Xu, C.C. Yu, Ziya Zhang, F. Zhou, and others took part in reviews and discussions and gave feedback. Both the system and this article owe much to the team's daily exchanges and the experience it has built up."))

# ---------------- 渲染 ----------------
CSS = """<style>
@page { size: A4; margin: 0; }
body { font-family: "PingFang SC","Hiragino Sans GB",sans-serif; margin:0; color:#111; }
.page { padding: 20mm 18mm; page-break-after: always; }
.page:last-child { page-break-after: auto; }
h1 { font-size: 22pt; margin: 0 0 4px; }
h2 { font-size: 14pt; margin: 16px 0 12px; padding-bottom: 6px; border-bottom: 2px solid #2563eb; page-break-after: avoid; }
h2 .en { display:block; font-size: 10pt; font-weight: 500; color:#6b7280; margin-top:3px; letter-spacing:.2px; }
h3 { font-size: 12pt; margin: 14px 0 8px; color:#1f3a8a; page-break-after: avoid; }
h3 .en { display:block; font-size: 9pt; font-weight: 500; color:#6b7280; margin-top:2px; }
.cover { text-align:center; padding-top: 46mm; }
.cover .sub { color:#6b7280; font-size: 12pt; margin-top: 6mm; }
.cover .meta { color:#666; font-size: 10pt; line-height: 2; margin-top: 14mm; }
.badge { display:inline-block; background:#2563eb; color:#fff; border-radius:4px; padding:3px 12px; font-size:10pt; }
.pair { margin: 0 0 11px; page-break-inside: avoid; }
.en { font-size: 8.8pt; line-height: 1.55; color: #4b5563; border-left: 3px solid #93c5fd;
      padding: 2px 0 2px 10px; margin: 0; text-align: justify; }
.zh { font-size: 10pt; line-height: 1.7; color: #111; padding: 5px 10px 0 13px; margin: 0; text-align: justify; }
.en ul, .en ol, .zh ul, .zh ol { margin: 4px 0; padding-left: 1.5em; }
.en li, .zh li { margin: 2px 0; }
code { background:#eef2ff; padding:1px 4px; border-radius:3px; font-size:0.92em; }
figure { margin: 12px 0; text-align: center; page-break-inside: avoid; }
figure img { max-width: 100%; border:1px solid #e5e7eb; border-radius:4px; }
figcaption { font-size: 8.2pt; color:#555; text-align:left; margin-top:4px; line-height:1.5; }
figcaption .en { font-size:7.8pt; background:none; border:none; padding:0 0 3px; color:#374151; }
figure .cap-zh { font-size: 8.6pt; color:#111; }
table { border-collapse: collapse; width:100%; font-size:8pt; margin: 10px 0; page-break-inside: avoid; }
th,td { border:1px solid #d1d5db; padding:3px 6px; text-align:center; }
th { background:#eff6ff; }
td.l, th.l { text-align:left; }
.note { background:#f0f7ff; border-left:4px solid #2563eb; padding:8px 12px; font-size:9pt; margin:10px 0; border-radius:0 6px 6px 0; text-align:left; }
.tbl { margin: 6px 0; page-break-inside: avoid; }
.toc { columns:2; column-gap:22px; font-size:9.5pt; }
.toc div { margin:2px 0; break-inside:avoid; }
.toc a { color:#1f3a8a; text-decoration:none; }
.quote { background:#f3f4f6; border-left:4px solid #6b7280; padding:8px 12px; font-size:9pt; margin:10px 0; border-radius:0 6px 6px 0; text-align:left; }
</style>"""

def render_block(b):
    t = b[0]
    if t == 'p':
        return f'<div class="pair"><div class="zh"><p>{md(b[1])}</p></div><p class="en">{md(b[2])}</p></div>'
    if t == 'list':
        kind, zh, en = b[1], b[2], b[3]
        tag = 'ol' if kind == 'ol' else 'ul'
        zh_items = ''.join(f'<li>{md(x)}</li>' for x in zh)
        en_items = ''.join(f'<li>{md(x)}</li>' for x in en)
        return f'<div class="pair"><div class="zh"><{tag}>{zh_items}</{tag}></div><{tag} class="en">{en_items}</{tag}></div>'
    if t == 'h2':
        return f'<h2 id="{b[3]}">{b[1]}<span class="en">{b[2]}</span></h2>'
    if t == 'h3':
        return f'<h3 id="{b[3]}">{b[1]}<span class="en">{b[2]}</span></h3>'
    if t == 'note':
        return f'<div class="note"><b>译注：</b>{md(b[1])}<br><span class="en" style="border:none;padding-left:0;color:#374151">{md(b[2])}</span></div>'
    if t == 'quote':
        return f'<div class="quote"><b>说明：</b>{md(b[1])}<br><span class="en" style="border:none;padding-left:0;color:#374151">{md(b[2])}</span></div>'
    if t == 'fig':
        return (f'<figure><img src="{b[1]}" alt="{b[2]}">'
                f'<figcaption><span class="cap-zh">{md(b[2])}</span><br>'
                f'<span class="en">{md(b[3])}</span></figcaption></figure>')
    if t == 'rawtable':
        return f'<div class="tbl">{b[1]}</div>'
    return ''

toc_items = []
for b in DOC:
    if b[0] == 'h2':
        toc_items.append(f'<div><a href="#{b[3]}">{b[1]}</a></div>')
TOC = ''.join(toc_items)

today = datetime.date.today().strftime('%Y 年 %m 月 %d 日')
body = '\n'.join(render_block(b) for b in DOC)

html_doc = f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8">
<title>Super-agent 设计探索 · 中英对照</title>{CSS}</head><body>
<div class="page cover">
  <div class="badge">中英对照版 · Bilingual Edition</div>
  <h1 style="margin-top:8mm">Super-agent 设计探索<br>迈向更自主的 Agent 系统</h1>
  <div class="sub">Exploring Super-agent Design:<br>Towards a More Autonomous Agent System<br><span style="color:#111;font-weight:700">DeepSeek Harness 团队 · 技术报告译介</span></div>
  <div class="meta">
    DeepSeek Harness 团队（2026-10-31）<br>
    中文原文：微信公众平台《Super-agent 设计探索》<br>
    英文版本：DeepSeekHarness @ X（官方机器翻译版）<br>
    排版方式：中文原文在上（深色），英文官方译文在下（蓝色竖线）<br>
    译本生成：{today}
  </div>
  <div class="note" style="text-align:left; margin-top:14mm">
    本页对照呈现 DeepSeek Harness 团队于 2026-10-31 发布的技术报告《Super-agent 设计探索：迈向更自主的 Agent 系统》。
    该报告系统阐述了比单任务 Agent 更自主的 <b>Super-agent</b> 系统架构：<b>双层架构</b>（Router/Worker）、
    <b>事件驱动</b>（两级过滤 / 订阅直通 / Inline&amp;Spill 链式召回 / 投机执行）、<b>全双工多信道交互</b>、
    <b>计算-状态-环境分离</b>（存算分离 / BYOM）、外部 <b>Watchdog</b>，并以初步实验验证核心调度与路由机制。<br><br>
    说明：① 中文为<b>原文</b>（微信公众平台），英文为 <b>官方译文</b>（DeepSeekHarness 于 X 发布的机器翻译版，文末注明 "This is a machine translation"），本页直接采用官方英文译文，未另行重译；
    ② 原文全部 13 张图（架构与实验曲线）均取自官方英文推文配图；
    ③ 7.1 节消融实验数据以双语表格呈现（数值与原图、原文一致）；
    ④ 专有名词（Trigger/Thread/Router/Worker/ReAct/BYOM/A2A 等）保留英文，并在首次出现处给出中文译名。
  </div>
</div>
<div class="page">
<h2>目录<span class="en">Contents</span></h2>
<div class="toc">{TOC}</div>
</div>
<div class="page">
{body}
</div>
</body></html>"""

OUT.write_text(html_doc, encoding='utf-8')
print("written:", OUT, "bytes:", len(html_doc.encode('utf-8')))
