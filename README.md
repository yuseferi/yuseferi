<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" alt="Terminal boot sequence: Yusef Mohamadi, Staff Software Engineer. Languages loaded: Pascal/Delphi, C/C++, PHP, Java, Python, Go (primary). M.Sc. in Software Engineering 2007. M.Sc. in Artificial Intelligence 2014. LLM tooling online." width="100%">
</picture>

</div>

I'm a Staff Software Engineer and have been writing production software since 2002. I hold an M.Sc. in Software Engineering (2007) and an M.Sc. in Artificial Intelligence (2014). The second one dates from before deep learning took over, when AI meant search, planning, knowledge representation and probabilistic reasoning.

These days I work where the two meet: **solid engineering applied to AI systems**, and **AI used to make engineers more effective**. Go is my main language.

```prolog
% about.pl
engineer(yusef).
since(yusef, 2002).
degree(yusef, msc, software_engineering, 2007).
degree(yusef, msc, artificial_intelligence, 2014).

speaks(yusef, [pascal, delphi, c, cpp, php, java, python, go]).
primary(yusef, go).

polyglot(X)       :- speaks(X, Ls), length(Ls, N), N >= 6.
cares_about(yusef, Y) :- member(Y, [distributed_systems, observability, llm_tooling, search, planning]).

right_tool(Problem, Tool) :-
    member(Problem-Tool, [ routing-a_star, scheduling-constraints,
                           uncertainty-bayes, language-llm, logs-grep ]).

?- polyglot(yusef), primary(yusef, L).
%  L = go.
```

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/astar-dark.svg">
  <img src="assets/astar-light.svg" alt="Animated A* search finding the shortest path across a grid of obstacles" width="100%">
</picture>

### Selected work

<a href="https://github.com/yuseferi/opencode-litellm"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/opencode-litellm-dark.svg"><img src="assets/cards/opencode-litellm-light.svg" alt="opencode-litellm: OpenCode plugin for LiteLLM proxy with auto-detection and dynamic model discovery" width="49%"></picture></a>
<a href="https://github.com/yuseferi/token-defrag"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/token-defrag-dark.svg"><img src="assets/cards/token-defrag-light.svg" alt="token-defrag: send less repeated context from Claude Code and OpenCode" width="49%"></picture></a>
<a href="https://github.com/yuseferi/drawchi"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/drawchi-dark.svg"><img src="assets/cards/drawchi-light.svg" alt="drawchi: local-first, versioned Excalidraw workspace" width="49%"></picture></a>
<a href="https://github.com/yuseferi/zax"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/zax-dark.svg"><img src="assets/cards/zax-light.svg" alt="zax: context-aware logging for Go with Uber Zap" width="49%"></picture></a>
<a href="https://github.com/yuseferi/envyaml"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/envyaml-dark.svg"><img src="assets/cards/envyaml-light.svg" alt="envyaml: YAML config loader with environment-variable placeholders" width="49%"></picture></a>
<a href="https://github.com/yuseferi/pausa"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/pausa-dark.svg"><img src="assets/cards/pausa-light.svg" alt="pausa: break reminder app for macOS built with Go and Wails" width="49%"></picture></a>

<details>
<summary><code>(describe 'yusef)</code></summary>

```lisp
;; profile.lisp
(defparameter *yusef*
  '(:name    "Yusef Mohamadi"
    :role    staff-software-engineer
    :since   2002
    :degrees ((:msc "Software Engineering"     :year 2007)
              (:msc "Artificial Intelligence"  :year 2014))
    :languages (:active  (go)
                :fluent  (python java php c c++ pascal delphi))
    :focus   (distributed-systems
              llm-tooling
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
Plan:  Staff Software Engineer. Building since 2002. M.Sc. SE 2007, M.Sc. AI 2014.
Link:  https://www.linkedin.com/in/yuseferi/
Code:  https://github.com/yuseferi
```

