<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" alt="Terminal boot sequence: Yusef Mohamadi, Staff Software Engineer and Solution Architect. Languages loaded: Pascal, C/C++, PHP, Java, Python, Go (primary). B.Sc. in Software Engineering 2007. M.Sc. in Artificial Intelligence 2014. LLM tooling online. AgenticOps: AI agent orchestrator." width="100%">
</picture>

</div>

I'm a Staff Software Engineer and Solution Architect. I've been coding since 2002 and working in software engineering since 2008. I hold a B.Sc. in Software Engineering (2007) and an M.Sc. in Artificial Intelligence (2014). That second degree predates the current LLM era: think search trees, planning, knowledge representation and probabilistic reasoning.

These days I work at the intersection of **engineering AI systems** and **using AI to make engineers more effective**. Go is my main language; the debugger, profiler and a well-placed `grep` are still part of the stack.

At Delivery Hero I designed the architecture of **AgenticOps**, an AI agent orchestrator that teams can plug their own agent flows into. I lead its engineering, maintain it across teams, and am extending it to more teams and use cases. Teams use it for incident investigation, operations support across services, PR review with context, a feature flag catalogue, and a knowledge base covering their services. The team won first place at the company's Vendor AI Hackathon, out of 40 proposals, with a project that accelerates incident resolution.

```prolog
% about.pl
engineer(yusef).
since(yusef, 2002).
degree(yusef, bsc, software_engineering, 2007).
degree(yusef, msc, artificial_intelligence, 2014).

speaks(yusef, [pascal, c, cpp, php, java, python, go]).
primary(yusef, go).
designed(yusef, agentic_ops).   % an AI agent orchestrator
leads_engineering(yusef, agentic_ops).

polyglot(X)       :- speaks(X, Ls), length(Ls, N), N >= 6.
cares_about(yusef, Y) :- member(Y, [distributed_systems, observability, llm_tooling, agentic_ops, search, planning]).

% Not every problem needs a neural network.
right_tool(Problem, Tool) :-
    member(Problem-Tool, [ routing-a_star, scheduling-constraints,
                           uncertainty-bayes, language-llm, logs-grep ]).

?- polyglot(yusef), primary(yusef, L).
%  L = go.
?- right_tool(logs, Tool).
%  Tool = grep.
```

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/astar-dark.svg">
  <img src="assets/astar-light.svg" alt="Animated A* search finding the shortest path across a grid of obstacles" width="100%">
</picture>

### AgenticOps, writing & talks

`$ cat ~/notes/highlights.md`

- [**Agentic Operations: Driving Speed and Efficiency with AI Orchestration**](https://www.linkedin.com/pulse/agentic-operations-driving-speed-efficiency-ai-yusef-mohamadi-x6muf): architecture, guardrails, evaluation, and production results
- [**Speaker, HeyAI 2026**](https://www.youtube.com/watch?v=JRM2s3LbCCE): AI orchestration and agentic workflows for operations at scale
- [**Agentic Ops wins 1st place at Delivery Hero's Vendor AI Hackathon**](https://www.linkedin.com/posts/delivery-hero-se_big-shout-out-to-the-incredible-crowd-attending-activity-7469757050370228224-vQXr): 40 proposals, one team built to accelerate incident resolution
- [**From a small productivity friction to a weekend open-source project: opencode-litellm**](https://www.linkedin.com/posts/yuseferi_github-yuseferiopencode-litellm-opencode-activity-7454487965944225793-La_J)

### Medium

- [**Engineering the Context Window: Lessons from Building TokenDefrag**](https://medium.com/@yuseferi/engineering-the-context-window-lessons-from-building-tokendefrag-456e9a6e11aa)
- [**How much does Claude Code spend rereading its own context?**](https://medium.com/@yuseferi/how-much-does-claude-code-spend-rereading-its-own-context-0ea2a52e07b6)

### Selected work

`$ ls ~/projects --human-readable`

<!-- PROJECTS:START -->
<a href="https://github.com/yuseferi/opencode-litellm"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/opencode-litellm-dark.svg"><img src="assets/cards/opencode-litellm-light.svg" alt="opencode-litellm: OpenCode CLI ( v1 and v2) and Desktop plugin for LiteLLM proxy support with auto-detection and dynamic model discovery" width="49%"></picture></a>
<a href="https://github.com/yuseferi/opencode-model-orchestrator"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/opencode-model-orchestrator-dark.svg"><img src="assets/cards/opencode-model-orchestrator-light.svg" alt="opencode-model-orchestrator: Choose which model each OpenCode subagent runs on. Keep your main model, send searches and routine work to cheaper ones, block wasteful tool calls, and see the estimated savings. For OpenCode V2." width="49%"></picture></a>
<a href="https://github.com/yuseferi/token-defrag"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/token-defrag-dark.svg"><img src="assets/cards/token-defrag-light.svg" alt="token-defrag: Send less repeated context from Claude Code and OpenCode. Live rewriting is opt-in. No telemetry." width="49%"></picture></a>
<a href="https://github.com/yuseferi/drawchi"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/drawchi-dark.svg"><img src="assets/cards/drawchi-light.svg" alt="drawchi: Every diagram, versioned. A free, local-first Excalidraw workspace that saves each drawing to your browser, GitHub repo, or Google Drive, with version history, conflict-safe sync and offline mode. No account, no server." width="49%"></picture></a>
<a href="https://github.com/yuseferi/ruhzeit"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/ruhzeit-dark.svg"><img src="assets/cards/ruhzeit-light.svg" alt="ruhzeit: Ruhzeit — native macOS break reminder that pauses during meetings and media" width="49%"></picture></a>
<a href="https://github.com/yuseferi/zax"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/zax-dark.svg"><img src="assets/cards/zax-light.svg" alt="zax: Golang Zap logger with context" width="49%"></picture></a>
<a href="https://github.com/yuseferi/envyaml"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/envyaml-dark.svg"><img src="assets/cards/envyaml-light.svg" alt="envyaml: env Yaml is a configuration loader from Yaml file with enviromental variable that helps to have secret placeholders in yaml file." width="49%"></picture></a>
<a href="https://github.com/yuseferi/scheduler"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/scheduler-dark.svg"><img src="assets/cards/scheduler-light.svg" alt="scheduler: Go-native distributed job scheduler with delayed tasks, batched Redis coordination, retries, lease-based recovery, and versioned queue partitioning." width="49%"></picture></a>
<!-- PROJECTS:END -->

<details>
<summary><code>(describe 'yusef)</code></summary>

```lisp
;; profile.lisp
(defparameter *yusef*
  '(:name    "Yusef Mohamadi"
    :role    (staff-software-engineer solution-architect)
    :scope   staff
    :since   2002
    :degrees ((:bsc "Software Engineering"     :year 2007)
              (:msc "Artificial Intelligence"  :year 2014))
    :languages (:active  (go)
                :fluent  (python java php c c++ pascal))
    :focus   (distributed-systems
              llm-tooling
              ai-agent-orchestration
              developer-experience
              classic-ai)
    :belief  "As soon as it works, no one calls it AI anymore."))  ; J. McCarthy

(defun right-tool (problem)
  (case problem
    (routing     'a-star)
    (scheduling  'constraint-solver)
    (uncertainty 'bayes-net)
    (language    'llm)
    (otherwise   'a-well-placed-grep)))
```

</details>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/astar-dark.svg">
  <img src="assets/astar-light.svg" alt="" width="100%">
</picture>

```text
$ finger yusef
Login: yuseferi                   Name: Yusef Mohamadi
Plan:  Staff Software Engineer and Solution Architect. Coding since 2002. B.Sc. SE 2007, M.Sc. AI 2014.
Link:  https://www.linkedin.com/in/yuseferi/
Blog:  https://medium.com/@yuseferi
Code:  https://github.com/yuseferi
$ exit
```

