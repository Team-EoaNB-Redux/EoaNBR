# Reviewing content

How agents (and people) check existing or new content against the ground rules. The goal is content that **survives** when a game leaves history. It isn't to make everything open-ended.

- **Rules:** `vision_and_ground_rules.html` and `content_creation_guide.md`
- **What has already been found:** `content_audit_2026-12.md`. Search it for your country, file or flag before you start.

## What counts

| Class | The question to ask |
|---|---|
| `forever-war` | Can this war go on with no ending? What if neither side can win, a third country joined, or the ending waits for something that may never come? |
| `dead-trigger` | Does the chain stop because it needs a certain country, person, result or flag? |
| `date-window` | Is a date the only reason, or is there a last day after which it never happens? |
| `unguarded-assumption` | Does it act on a country without checking that it exists, owns the land, is independent, or isn't already at war? |
| `tag-dependency` | Would it break if a successor, rebel or rival held this role? |
| `soft-lock` | Can a focus, decision or whole tree become impossible with no way around? |
| `cleanup` | What stays behind afterwards: flags, ideas, guarantees, factions, AI strategies, missions? |
| `ai-rail` | Does the AI have a choice when the historical one is gone? |
| `balance-break` | Is something large free or instant? |
| `crash-risk` | Could it loop, annex itself, or act on a country that's gone? |
| `politics-assumption` | Does it need a certain party, leader or ideology? |
| `economy-rail` | Does it fake an economic result instead of changing a cause? |
| `date-gated-tech` | Does it hand out or block weapons by year? |
| `good-pattern` | Does it do one of these well enough to copy? |

## What isn't a finding

- **Railroading near a bookmark's start** (1857 to about 1870), if it can't get stuck and leaves nothing broken. Report the way it gets stuck, not the rail.
- **A bad result for a country that did badly.** Losing is allowed.
- **Something switched off on purpose**: debt and the economic cycle until M14, trade until its rework, the stripped map. `AGENTS.md` lists them.
- **Style, balance taste, missing content**, unless the review asked for it.

## How to review

1. **Draw the chain.** Start, every branch, every ending. Note what sets and clears each flag.
2. **Take each step and break it.** Work through this list:

   | Change | Typical break |
   |---|---|
   | The main country is gone, a subject, or in a civil war | Chain stops, effects hit nobody |
   | Another country holds the role (a formed Germany, a republic, rebels) | Tag checks fail |
   | The leader is dead or another party rules | Name and ideology checks fail |
   | The war is lost, won early, or nobody moves | No ending |
   | An ally joined | Peace leaves it fighting |
   | It happens 15 years early or late | Windows close, technology is missing |
   | A human refuses the historical choice | The other side waits forever |
   | It happens twice | Old flags block or repeat it |

3. **Follow it in the code to the end.** Write down the lines.
4. **Try to prove yourself wrong.** This step decides whether the review is worth reading. See below.
5. **Report.**

## Prove yourself wrong first

In the December 2026 audit many first-draft claims were wrong, and mostly in the same ways. Check every one of these before you write "never", "dead" or "forever":

| Claim | Check |
|---|---|
| "This event is never fired" | Search the **whole mod**: `events/`, `common/` (on_actions, decisions, focuses, scripted effects), `history/`. An event without `is_triggered_only` fires by itself. `random_events` lists write it as `100 = id` |
| "This flag is never set" | Search the exact name everywhere, on every kind of scope (country, global, state). Then look for similar spellings, since a near match is often the real bug |
| "It's fired in history, so it happens in every game" | Dated blocks in `history/` run only when a game **starts** on or after that date. A game from 1857 never runs the 1870 block |
| "This war never ends" | HOI4 can still end it by capitulation. Say "no scripted ending if neither side capitulates". Look for missions with a timeout, including ones started from another file |
| "The mission is never started" | Search for `activate_mission`, and for decisions and events in other countries' files that call it |
| "`NOT = { a b }` is only false when both hold" | No. In HOI4 it's true only when **none** of them hold |
| "This tag doesn't exist" | It may be an alias (`tag_aliases.txt`). A cosmetic tag needs no definition |
| "This country is never removed, so the focus can't open" | Search the whole mod for `target = TAG`. The annexation may sit in a decision's timeout, an on_action or a shared effect. In the audit this one got past two reviewers |
| "It only runs at startup" | Look for monthly callers, also inside other effects |
| "It always/never works in the engine" | Read `documentation/*.md` in the HOI4 folder and how vanilla uses it. If that doesn't settle it, say **needs a test** and describe the test |
| Anything in a commented line | It isn't live. Strip comments before counting |

If you found it by a name search, also open the file. If you didn't open the file, it isn't confirmed.

## How bad is it

| Severity | Meaning |
|---|---|
| **Critical** | The whole game, a crash, or a Great Power stuck |
| **High** | A main chain or an important country breaks in a game that could plausibly happen |
| **Medium** | One country's content gets worse |
| **Low** | Small or cosmetic |

A break that needs a very unlikely world is medium at most.

## How to report

One entry per root cause:

```
Title:     plain English, names the country and the content
Class:     from the table above
Severity:  critical / high / medium / low
Where:     toi/path/file.txt:line, for each line it depends on
Scenario:  what the world looks like, then what goes wrong
Why:       what the code does
Fix:       the smallest change that makes it survive
Status:    confirmed (you followed the code) or needs a test (and which)
```

- **Fix the ending before the beginning.** A timeout and a cleanup are small and safe. Turning a railroad into a system is a bigger job, and belongs to the system it will use.
- **Point at the shared system.** If `world_systems_design.md` will cover it (war endings, conferences, roles, unification), say so, and suggest only a stopgap.
- **Don't fix while reviewing** unless asked. Never tidy files you didn't have to touch.
- **List what you didn't check.** A short honest report is worth more than a long sure one.
- **Note what works**, so others can copy it.

## Several agents at once

Give each a region or system, the same class list, and a second round where a different agent tries to disprove every finding. Only what survives goes to the developers. Add it to the audit register with its status.
