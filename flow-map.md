# Flow map — from a finished work item to its report

The path through the `item-report` skill, from A (work item finished) to B (operator reads the report). Sources: [skills/item-report/SKILL.md](skills/item-report/SKILL.md) and the [README](README.md). The skill orders the eight questions; the agent answers them in that order.

Renders on GitHub and claude.ai; VS Code needs a Mermaid extension.

> **Status:** reviewed by a fresh agent; not rendered. Every stage below exists in `skills/item-report/SKILL.md`. First release: v0.1.0. `mao-setup` offers it as an optional skill once that change lands in MAO; until then, installing it is a manual copy.
> Lines: solid = exists · red dashed or red band = missing · dotted = optional or read-only · "no code yet" (or "not described") box = missing stage · grey = outside the target · light grey dashed box = side path

## 1. What happens

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"system-ui, -apple-system, Segoe UI, sans-serif","fontSize":"15px","primaryTextColor":"#1b221e","lineColor":"#8a968f","clusterBkg":"transparent","clusterBorder":"#b7c0ba","titleColor":"#5d6962","edgeLabelBackground":"#ffffff"},"flowchart":{"curve":"basis","nodeSpacing":22,"rankSpacing":30,"padding":14,"htmlLabels":true,"subGraphTitleMargin":{"top":6,"bottom":14}}}}%%
flowchart TD
    A["<b>Work item finished</b><br/>feature, fix or milestone step"]
    B["<b>Operator</b><br/>reads the report"]

    subgraph F1["Phase 1 · What it is"]
        S1["<b>1 Which step</b><br/>place in the product"]
        S2["<b>2 What it does</b><br/>in plain words"]
        S3["<b>3 What was done</b><br/>the change itself"]
    end

    subgraph F2["Phase 2 · Did it work"]
        S4["<b>4 Expected behavior</b><br/>what should happen"]
        S5["<b>5 Accomplished?</b><br/>yes, no or partly"]
        S6["<b>6 How tested</b><br/>what tests prove"]
    end

    subgraph F3["Phase 3 · What went wrong"]
        S7["<b>7 What broke</b><br/>including review findings"]
        S8["<b>8 Regression test</b><br/>automated, or none yet"]
    end

    A -->|"in"| S1
    S1 -->|"next"| S2
    S2 -->|"next"| S3
    S3 -->|"next"| S4
    S4 -->|"next"| S5
    S5 -->|"next"| S6
    S6 -->|"next"| S7
    S7 -->|"next"| S8
    S8 -->|"out"| B

    classDef ext fill:#e7eae8,stroke:#8a968f,color:#1b221e
    classDef p1 fill:#dbe8f6,stroke:#4a7fb5,color:#1b221e
    classDef p2 fill:#fbefd2,stroke:#c3962c,color:#1b221e
    classDef p3 fill:#d8eee2,stroke:#3f8f68,color:#1b221e
    class A,B ext
    class S1,S2,S3 p1
    class S4,S5,S6 p2
    class S7,S8 p3
```

| Phase | In one line |
|---|---|
| What it is | Questions 1 to 3: the step, what it does, what was done. |
| Did it work | Questions 4 to 6: expected behavior, whether it was met, and what the tests prove (mutation checks named, or said not done). |
| What went wrong | Questions 7 and 8: what broke, including review findings, and the automated test that stops a repeat. |

Rules that apply to every answer: bottom line first, separate confirmed results from assumptions, "not tested" and "unknown" are valid, no analogies.

## 2. Who talks to whom

The skill instructs the agent; the agent, not the skill, collects the evidence and sends the report. Colors here only tell who is who.

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"system-ui, -apple-system, Segoe UI, sans-serif","fontSize":"15px","primaryTextColor":"#1b221e","lineColor":"#8a968f","edgeLabelBackground":"#ffffff"},"flowchart":{"curve":"basis","nodeSpacing":36,"rankSpacing":44,"padding":14,"htmlLabels":true}}}%%
flowchart TD
    SK["<b>item-report</b><br/>the skill"]
    AG["<b>Agent</b><br/>any host that loads skills"]
    RD["<b>Operator</b><br/>the user"]
    EV["<b>Tests and reviews</b><br/>the project's evidence"]
    PD["<b>Session conventions</b><br/>progress block or collection point, if used"]

    SK -->|"rules"| AG
    EV -->|"evidence"| AG
    AG -->|"report"| RD
    PD -.->|"follow if present"| AG

    classDef ext fill:#e7eae8,stroke:#8a968f,color:#1b221e
    classDef front fill:#ffffff,stroke:#3d4a43,color:#1b221e,stroke-width:1.5px
    classDef ours fill:#ffffff,stroke:#1b221e,color:#1b221e,stroke-width:2px
    class AG,EV,PD ext
    class RD front
    class SK ours
```

## 3. The life of one report

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"system-ui, -apple-system, Segoe UI, sans-serif","fontSize":"15px","actorBkg":"#e7eae8","actorBorder":"#8a968f","actorTextColor":"#1b221e","actorLineColor":"#c3cbc6","signalColor":"#5d6962","signalTextColor":"#1b221e","sequenceNumberColor":"#ffffff","noteBkgColor":"#f1f3f1","noteBorderColor":"#b7c0ba","noteTextColor":"#1b221e"},"sequence":{"mirrorActors":false,"messageMargin":24,"boxMargin":8,"actorMargin":40,"messageFontSize":15,"actorFontSize":15,"noteFontSize":14}}}%%
sequenceDiagram
    autonumber
    participant SK as item-report
    participant AG as Agent
    participant EV as Tests and reviews
    participant RD as Operator
    SK-)AG: rules, loaded when an item is finished
    AG->>EV: collects the test, mutation and review evidence
    EV->>AG: results
    AG->>AG: answers the eight questions in plain words
    AG->>RD: sends the numbered report, bottom line first
```

## Where it lives

| Stage | Path |
|---|---|
| All stages (questions 1 to 8, honesty rules, style, example) | `skills/item-report/SKILL.md` |
| Checks | `scripts/validate.py`, `tests/` |

When the flow changes, the map changes in the same PR.

Updated 2026-11-29 · Herald main 052caac
