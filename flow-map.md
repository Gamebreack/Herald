# Flow map — from a finished work item to its report

The path through the `item-report` skill as its [README](README.md) describes it, from A (work item finished) to B (operator). The README is the only source, and it lists the parts without an order. The order is not defined until the skill is written, so each part below is joined only to A and B and no stages are chained.

Renders on GitHub and claude.ai; VS Code needs a Mermaid extension.

> **Status:** draft — not reviewed (no fresh reviewer available when written; not rendered). Only the skill stub exists (`skills/item-report/SKILL.md`: frontmatter and a placeholder body), so every stage is missing. Nothing else is committed yet.
> Lines: solid = exists · red dashed or red band = missing · dotted = optional or read-only · "no code yet" (or "not described") box = missing stage · grey = outside the target · light grey dashed box = side path

## 1. What happens

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"system-ui, -apple-system, Segoe UI, sans-serif","fontSize":"15px","primaryTextColor":"#1b221e","lineColor":"#8a968f","clusterBkg":"transparent","clusterBorder":"#b7c0ba","titleColor":"#5d6962","edgeLabelBackground":"#ffffff"},"flowchart":{"curve":"basis","nodeSpacing":22,"rankSpacing":30,"padding":14,"htmlLabels":true,"subGraphTitleMargin":{"top":6,"bottom":14}}}}%%
flowchart TD
    A["<b>Work item finished</b><br/>feature, fix or milestone step"]
    B["<b>Operator</b><br/>reads the report"]

    subgraph F1["Named in the README · order not defined yet"]
        S1["<b>1 Which step</b><br/>no code yet"]
        S2["<b>2 What it does</b><br/>no code yet"]
        S3["<b>3 What was done</b><br/>no code yet"]
        S4["<b>4 Expected behavior</b><br/>no code yet"]
        S5["<b>5 Accomplished?</b><br/>no code yet"]
        S6["<b>6 How tested</b><br/>no code yet"]
        S7["<b>7 What broke</b><br/>no code yet"]
        S8["<b>8 Regression test</b><br/>no code yet"]
    end

    %% 0: missing
    A -->|"in"| S1
    %% 1: missing
    A -->|"in"| S2
    %% 2: missing
    A -->|"in"| S3
    %% 3: missing
    A -->|"in"| S4
    %% 4: missing
    A -->|"in"| S5
    %% 5: missing
    A -->|"in"| S6
    %% 6: missing
    A -->|"in"| S7
    %% 7: missing
    A -->|"in"| S8
    %% 8: missing
    S1 -->|"out"| B
    %% 9: missing
    S2 -->|"out"| B
    %% 10: missing
    S3 -->|"out"| B
    %% 11: missing
    S4 -->|"out"| B
    %% 12: missing
    S5 -->|"out"| B
    %% 13: missing
    S6 -->|"out"| B
    %% 14: missing
    S7 -->|"out"| B
    %% 15: missing
    S8 -->|"out"| B

    classDef ext fill:#e7eae8,stroke:#8a968f,color:#1b221e
    classDef p1 fill:#dbe8f6,stroke:#4a7fb5,color:#1b221e
    class A,B ext
    class S1,S2,S3,S4,S5,S6,S7,S8 p1
    linkStyle 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15 stroke:#c0392b,stroke-width:2.5px,stroke-dasharray:6 4
```

| Stage | In one line |
|---|---|
| 1 Which step | step of the product. **No code yet.** |
| 2 What it does | in plain words. **No code yet.** |
| 3 What was done | in plain words. **No code yet.** |
| 4 Expected behavior | what should happen. **No code yet.** |
| 5 Accomplished? | yes or no, in plain words. **No code yet.** |
| 6 How tested | what the tests prove, mutation checks. **No code yet.** |
| 7 What broke | including what reviews found. **No code yet.** |
| 8 Regression test | automated, if something broke. **No code yet.** |

## 2. Who talks to whom

The skill is meant to instruct the agent; the agent, not the skill, collects the evidence and sends the output. Colors here only tell who is who.

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"system-ui, -apple-system, Segoe UI, sans-serif","fontSize":"15px","primaryTextColor":"#1b221e","lineColor":"#8a968f","edgeLabelBackground":"#ffffff"},"flowchart":{"curve":"basis","nodeSpacing":36,"rankSpacing":44,"padding":14,"htmlLabels":true}}}%%
flowchart TD
    SK["<b>item-report</b><br/>stub skill"]
    AG["<b>Agent</b><br/>any host that loads skills"]
    RD["<b>Operator</b><br/>the user"]
    EV["<b>Tests and reviews</b><br/>the project's evidence"]

    %% 0: missing
    SK -->|"rules"| AG
    %% 1: missing
    AG -->|"report"| RD
    EV -->|"evidence"| AG

    classDef ext fill:#e7eae8,stroke:#8a968f,color:#1b221e
    classDef front fill:#ffffff,stroke:#3d4a43,color:#1b221e,stroke-width:1.5px
    classDef ours fill:#ffffff,stroke:#1b221e,color:#1b221e,stroke-width:2px
    class AG,EV ext
    class RD front
    class SK ours
    linkStyle 0,1 stroke:#c0392b,stroke-width:2.5px,stroke-dasharray:6 4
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
    rect rgba(192, 57, 43, 0.10)
        SK-)AG: rules (missing · stub only)
        AG->>EV: collects the test, mutation and review evidence
        EV->>AG: results
        AG->>AG: answers the eight questions in plain words
        AG->>RD: sends the numbered report
    end
```

All steps are missing: only the stub exists.

## Where it lives

| Stage | Path |
|---|---|
| All stages | `skills/item-report/SKILL.md` (stub) |
| Checks | `scripts/validate.py`, `tests/` |

When the flow changes, the map changes in the same PR.

Updated 2026-11-29 · Herald main (no commits yet)
