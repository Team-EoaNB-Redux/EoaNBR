# World systems design

How the world of EoaNBR runs on causes instead of dates: Great Powers, treaties, crises, limited wars, World Tension, the Great War, economic crises, politics and military research.

- **Read first:** `vision_and_ground_rules.html` in this folder. It holds the vision and the ground rules this design serves.
- **Status:** design, 2026-12-29, revised the same day after Strat's first review. Nothing here is built yet unless it says so.
- **What is decided:** the rules marked **[Strat]**. Everything else is a proposal, and every number is a default for Strat to change.
- **What is known about the engine:** checked against HOI4 1.19's own documentation and vanilla script. Anything only a test can settle is in section 15, with a fallback for each.

Contents: [1 Principles](#1-principles) · [2 How the systems fit](#2-how-the-systems-fit-together) · [3 What happens to HOI4's systems](#3-what-happens-to-hoi4s-own-systems) · [4 Great Powers](#4-great-powers-and-the-balance-of-power) · [5 Treaties](#5-treaties) · [6 Crises](#6-crises) · [7 Limited wars and peace](#7-limited-wars-and-peace) · [8 World Tension and the Great War](#8-world-tension-and-the-great-war) · [9 Colonial competition](#9-colonial-competition) · [10 Economic crises](#10-economic-crises) · [11 Politics](#11-politics) · [12 Military research](#12-military-research) · [13 AI](#13-ai-and-history) · [14 Performance and safety](#14-performance-and-safety) · [15 Engine tests](#15-engine-tests-to-run-first) · [16 Build order](#16-build-order) · [17 Open decisions](#17-open-decisions) · [18 National unification](#18-national-unification)

---

## 1. Principles

1. **Causes, not dates.** A system starts things when the conditions for them exist. A date may say when something becomes *likely*, never when it *happens*.
2. **Strong tilt, no force. [Strat]** With the AI in charge, the historical result is the most likely one while its causes hold. If a player removes the cause, the result goes away with it. The Historical AI rule strengthens the tilt. It never overrides a condition.
3. **Every start has an end.** Every war, crisis, occupation, boom and emergency has at least one ending that needs no player and no particular country to exist.
4. **Ask about roles, not names.** Content asks "who rules Germany?" or "who is the strongest rival?", not "is this PRS?" or "is Bismarck alive?".
5. **One place for each fact.** Where HOI4 already knows it (who is at war with whom), HOI4 is the truth and we keep no second list. Treaties and crises, which HOI4 doesn't have, get one list each. Content uses wrappers, never the lists directly.
6. **Show the reasons.** Every score on screen has a tooltip that lists what makes it up.
7. **Two results are certain. [Strat]** Germany and Italy unite in every game. Who does it, when, how and at what price is open. Section 18.

---

## 2. How the systems fit together

```
        Economy (built)                     Politics (being built)
   GDP, factories, debt, crises       government, legitimacy, war support
              |                                   |
              v                                   v
   +----------------------------------------------------------+
   |  GREAT POWERS: power score, threat, compensation         |
   +----------------------------------------------------------+
        |                  |                      |
        v                  v                      v
    TREATIES  <------>  CRISES  <---------- causes: uprisings, claims,
        |                |    \              successions, colonies, debt,
        |                |     \             unification
        |                v      v
        +-------> LIMITED WARS   PEACEFUL SETTLEMENT
                         |        |
                         v        v
              settlement: terms, indemnities, grievances
                              |
                              v          (up or down)
                        WORLD TENSION <-------> MILITARY PROJECTS
                              |            tension creates demand,
                              v            breakthroughs raise tension
                         GREAT WAR
                  (needs four conditions)
```

Read it as a loop. Gains upset the balance, the losers look for allies or compensation, disputes become crises, crises are settled in peace or fought over, and each settlement leaves someone satisfied and someone bitter. A fair one calms the world for a while. The Great War is what happens when that loop runs with two hard blocs and mass armies in place. It is not a separate event chain.

### The monthly order

These run from the existing monthly pulse (`on_monthly_UCT`), after the economy's `world_update`, because they read this month's economic figures:

1. `powers_monthly`: power score, ranks, threat, compensation.
2. `treaties_monthly`: expiry, renewals, cohesion.
3. `wars_monthly`: war scores, exhaustion, settlements.
4. `crises_monthly`: unification movements, new crises, temperature, outcomes.
5. `tension_monthly`: World Tension and the Great War conditions.
6. `projects_monthly`: demand for military projects.

As in the economy, `*_monthly` moves a system forward one step, and `*_update` only recalculates and can be called at any time.

---

## 3. What happens to HOI4's own systems

| HOI4 system | What we do | Why |
|---|---|---|
| World tension (`threat`) | **Feed it** from ours. Script can't set it, only add named amounts (`add_named_threat`), so our own figure is a global variable that is copied into it. | Laws, war goals and AI behavior read `threat` and should keep working. |
| Balance of power (`common/bop`) | **Don't use it** for the Great Powers. Keep it for internal struggles (CSA, Italy). | It is one bar with two sides, per country. It can't hold a shared balance between eight powers. |
| Great Power rank | **Keep the mod's power score** (`overall_score`) and tune it. **[Strat]** | It exists, it's on screen, and 85 checks in content use the rank. Section 4.2. |
| Lists of wars | **HOI4's own is the truth. [Strat]** Every country has an `enemies` array, and script can ask who attacked, for how long, and with what losses. | A second list would drift from the real one. We only store what HOI4 can't: aims and exhaustion. Section 7.2. |
| HOI4's major countries | **Leave alone, never use in content.** The mod sets the factory requirement to 100,000, so HOI4 only counts its seven biggest factory countries. | `is_major` doesn't mean Great Power here. |
| Factions | **Keep for wars, not for treaties. [Strat]** Factions form when a Great War's blocs harden, or for real unions (German Confederation, a united revolt). | A country can only be in one faction, so Triple Alliance plus Reinsurance can't be factions. |
| Guarantees | **Keep** for protecting minors. | They work, the AI understands them, and they map onto "Britain guarantees Belgium". |
| Non-aggression pacts and access | **Keep**, set through `diplomatic_relation` by the treaty that includes them. | |
| War goals | **Keep the types**, issued by crises and limited wars. The default game rule already stops players from justifying freely. | |
| White peace | **Use it as the engine's end of every negotiated war**, for each pair of enemies, and apply the terms by script. | Occupied land goes back by itself, so the terms are the only thing that changes hands. |
| Full peace conference | **Only for the complete destruction of an enemy. [Strat]** Negotiated peace is the norm, the Great War included. | It was built for the end of the Second World War: the winners divide a country that no longer has a say. |
| War score, truces | **Leave as they are.** The 30-day truce is intended **[Strat]**. Land war score per province is 0.3 (vanilla 4.0), the score for each sunk convoy is 10 (vanilla 0.05), and truces last 30 days (vanilla 180). | Negotiated settlements set their own, longer truce (section 7.6), so the default only matters for other peaces. |
| Border wars | **Keep** for incidents. | They have built-in win, lose and cancel results. |
| Special Projects | **Use them for military breakthroughs.** The system is in the base game **[Strat]**. Only vanilla's own projects check DLC. In the mod all six project files are commented out. | Section 12. |
| Military Industrial Organizations | **Use as a bonus** on top, never as a requirement. | They need the Arms Against Tyranny DLC **[Strat]**. |
| Conditional surrender | **Leave on** for wars of destruction. In all others our settlement comes first. | |

---

## 4. Great Powers and the Balance of Power

### 4.1 Purpose

The strongest countries watch each other, try to outdo each other and stop anyone from becoming too strong. That is what should make Britain back the Ottomans, France look for an ally after losing to Germany, and everyone rush for Africa once one power starts.

### 4.2 Power score: who is a Great Power

**The mod's existing score stays, and stays the basis for the rank. [Strat]** It decides who is a Great Power and nothing else. It isn't used for threat: a rich country with no army isn't dangerous, and a navy that alarms Britain means little to Austria, so no single number can do that job.

`eoanb_score_system_calc` adds half of `industrial_score`, half of `military_score`, `prestige_score` and `tech_score`. It needs tuning. Read in the code on 2026-12-29:

| Today | Problem | Proposed |
|---|---|---|
| 2 points per division, whatever its size | Splitting an army in two doubles its score | Soldiers in the field (`deployed_army_manpower_k`), times the army law's quality factor, which exists already |
| 2 points per ship, whatever its type | A gunboat counts like a dreadnought | By type (`num_ships_with_type@`), with outdated types worth less (section 12.9) |
| HOI4 resource production, 19 goods | Close to nothing on the stripped map, and counts industry twice | Drop it. Factories from the Manufacturing Base already count (T12) |
| No part for the economy | A large economy with few factories is invisible | A modest part from the share of world GDP. It supports the score, it doesn't lead it |
| A few points for free from five production modifiers | They swamp small countries | Drop them |
| `prestige_score` and `tech_score` added as they are | They grow without limit while the other parts are halved | Scale both to a fixed share |
| Debt multiplies industry by 1 - `debt_level` / 150 | Goes negative above 150 | Never below 0.25 |

- `military_score` is split into **`army_score`** and **`navy_score`**. Threat and the Balance read those two.
- **Inertia.** A country becomes a Great Power after 12 months in the top eight and stops being one after 24 months outside it. Losing a Great War or going bankrupt ends it at once. Without this the title flickers, and content that checks it breaks mid-way.
- `is_great_power`, `is_secondary_power` and `is_minor_power` keep their names and meaning, so existing content doesn't change.

### 4.3 Threat

Each Great Power has a **Threat** from 0 to 100 from every other Great and secondary power, worked out monthly. It answers one question: **how badly could they hurt me, and do they look like they will?**

> Threat from A to B = the worst Route + Conduct + Interests, from 0 to 100

**Routes.** A country can be hurt at home, overseas or at sea. Each route is worked out, and only the worst one counts:

| Route | How open it is (0 to 1) | What counts there |
|---|---|---|
| **Home** | By distance between capitals: 1 up to 1,000 km, falling to 0.3 at about 5,000 km. If A can't march there, also times A's navy against B's (at most 1) | A's army |
| **Overseas** | How much B holds on a continent outside its own where A also has land, subjects or a sphere | A's army |
| **At sea** | How much B lives by the sea: trade by ship, colonies, an island home | A's navy |

This is what makes the same rival look different to different countries. Britain lives by the sea, so the fleet that worries it hardly matters to Russia. And Russia frightens Britain although London is far away, because both stand in Asia and Britain has India to lose. Nobody has to script that rivalry.

**On a route, two things count:**

| Part | Up to | From |
|---|---|---|
| Force | 30 | A's army or navy against B's: 15 when equal, 30 when A has nearly twice as much |
| **Build-up** | 30 | How much faster that force has grown than B's over five years, military spending as a share of GDP, and breakthrough weapons. × 1 to 1.25 by the size of A's economy |

**A country that arms is far more alarming than one that gets rich. [Strat]** Wealth alone adds nothing. It only makes a build-up worse, because a rich country can keep it going.

**Then, whatever the route:**

| Part | Value | Notes |
|---|---|---|
| Conduct | 0 to 25 | Recent conquests, offensive wars, broken treaties, humiliated rivals. Fades 10% a year |
| Interests | -40 to 40 | Claims on B's land +20, rivalry +15, a lost war not yet accepted +15, a treaty -20, a larger shared threat -20, reassurance -10 |

**Needs.** Each Great Power also has a force it feels safe with, on the route that matters most to it. A sea power wants a navy as strong as the next two together. A land power wants an army stronger than its strongest neighbor's, or than two of them if they are allied against it. The AI builds towards its need, and its neighbors see that as a build-up. That is how an arms race starts without an event.

**Tried on paper.** The formula with rough guesses as inputs, to test its shape and not its numbers:

| Who worries whom | Threat | Why |
|---|---|---|
| Russia to Britain, 1857 | 62 | Overseas: an army on the way to India, after a war |
| France to Britain, 1859 | 47 | Home: close, and building ironclads |
| United States to Britain, 1890 | 2 | Rich, few soldiers, far away |
| Germany to Britain, 1890 | 10 | Rich, hardly any fleet |
| Germany to Britain, 1910 | 60 | At sea: the same country, now with a fleet |
| Germany to France, 1875 | 74 | Home, plus Alsace-Lorraine and a lost war |
| Germany to Russia, 1880 and 1912 | 1 and 50 | A treaty, then no treaty and a build-up |

**Why this gives history without scripting it.** France after losing Alsace-Lorraine has a claim, a lost war and a stronger neighbor, so Germany becomes its top threat and Russia is worth an ally. If France *won* that war, Germany looks for the ally instead.

### 4.4 The Balance

The screen's main bars show army and navy by bloc (`army_score` and `navy_score`). When one power or bloc holds too much, the others react:

| Strongest power or bloc has | State | Effect |
|---|---|---|
| Under 30% | Balanced | None |
| 30% to 40% | Uneasy | Others gain +10 Threat towards it, and treaties against it are easier |
| Over 40% | Threat to the Balance | Others gain +25 Threat towards it, may join its opponents in a crisis for free, and old enemies can make peace |

These are shares of the Great Powers' combined military strength. Economies don't count here.

### 4.5 Compensation

This is the engine of the Scramble for Africa and of most 19th century deals. When a Great Power gains land, a subject or a crisis win, the gain gets a **value** (population, economy, strategic position). Every other Great Power with an interest nearby gets a **Compensation Due** of up to half that value.

- It fades over about ten years.
- It can be spent on: support in a crisis, an easier claim on a contested region, or a treaty.
- While it is unpaid, it adds to Threat. A gain that everyone was compensated for upsets nobody, and a grab upsets everyone.

### 4.6 What a player can do

The **Great Powers screen** lists the powers with their power score, army, navy, blocs, treaties, rivalries and Threat (with reasons). Actions:

| Action | What it does | Limits |
|---|---|---|
| Contain | Lowers a chosen power's room to act: its crises heat up faster, others need less persuading against it | One target, costs political power monthly |
| Reassure | Lowers your Threat to one power | Broken by any gain at its expense |
| Demand Compensation | Turns Compensation Due into a request. Refusal adds a grievance | Once a year per target |
| Offer Treaty | See section 5 | |
| Settle Differences | Both give up claims and rivalry towards each other (the 1904 Entente) | Both must agree, Threat under 40 |
| Name a Rival | Exists today. Bonuses against it, and prestige for beating it | One rival |
| Protect a Country | Guarantee, or backing for a buffer state such as Belgium | Costs grow with each |
| Mediate | Offer to settle someone else's crisis or war | Needs no stake in it |

**Smaller countries** get their own version: *Seek a Patron* (protection for influence), *Declare Neutrality*, and *Play Both Sides* (each patron offers more while the other still might win). Being fought over should be useful, not only dangerous.

### 4.7 Existing pieces to reuse

- The monthly rank calculation (`eoanb_score_system_calc`, called from `create_econ_order_array`), prestige, and the rival action.
- The switched-off foreign influence decisions (`common/decisions/_foreign_influence.txt`) already have a two-patrons-per-country idea and a cost by distance. They are the natural start for patrons.

---

## 5. Treaties

**[Strat]** Treaties are the mod's own. A country can hold several, and factions only appear in a Great War.

### 5.1 Types

| Treaty | Promise | Historical model |
|---|---|---|
| Defensive Pact | Join if the partner is attacked, by anyone or by a named country | Dual Alliance 1879, Franco-Russian 1894 |
| Neutrality Pact | Stay out if the partner is at war with a third country | Reinsurance Treaty 1887 |
| Entente | Rivalry and claims set aside. No duty to fight, but both lean towards each other in crises | 1904, 1907 |
| Offensive Pact | Join one named war for a named reward. Ends with it or after 12 months | Plombières 1858, Prussia and Italy 1866 |
| Joint Guarantee | Several powers protect a country's neutrality together | Belgium 1839, Luxembourg 1867 |

- Any treaty can be **secret**. The partners see it. Others only learn of it when it is used, or by chance (an incident that can start a crisis).
- Treaties last five years, then are renewed or lapse. A treaty whose reason is gone (the shared threat fell below 25) is hard to renew.
- At most three treaties with Great Powers each, so nobody allies with everyone.

### 5.2 When a treaty is called

On a declaration of war, the script looks up every treaty the two sides have and asks each partner **once**, with a few days to answer:

- **Honor it**: joins with `add_to_war`.
- **Refuse**: loses prestige and **Credibility**. Credibility makes all its treaties worth less for ten years.
- A Defensive Pact doesn't cover a partner that attacked first. HOI4 knows who attacked (`has_offensive_war_with`).
- A partner may restrain an ally in a crisis: "we won't support you over this". It keeps its credibility and the ally may back down.

An AI weighs its Threat from the enemy, its credibility, the war's stakes, its own exhaustion and its war support. The chance is high for a real threat and low for a far-off quarrel, so chains can happen and can also break.

### 5.3 Blocs

A **bloc** is worked out, not declared: Great Powers linked by Defensive Pacts. Each bloc has a **Cohesion** from 0 to 100, from shared threats, honored calls, age and trade. Two blocs with high Cohesion are one of the Great War's conditions.

When a Great War starts, each side becomes a HOI4 faction so that fronts and supply work.

---

## 6. Crises

Closest model: Victoria II's crises, where a local dispute draws in the powers and gets settled or fought over. Here every crisis comes from something real on the map.

### 6.1 Causes

A crisis needs a **cause**, a **claimant** (who wants change), a **holder** (who would lose) and a **stake** (what is argued over). Every month, each possible cause adds to a hidden pressure. At 100 it becomes a crisis if at least one Great Power has an interest.

| Cause | Builds from | Historical examples it can produce |
|---|---|---|
| National uprising | Unhappy people of another nation, a weak state, famine, a nation-state next door | Herzegovina 1875, Bulgaria 1876, Crete, Poland 1863 |
| Disputed land | A claim and a border, or a lost war | Schleswig, Alsace-Lorraine, Venetia |
| Succession | A throne with no accepted heir | Spain 1868 to 1870, Schleswig 1863 |
| Sphere or colony | Two powers with claims on one region | Fashoda, Morocco, the Congo |
| Falling empire | A weak state whose neighbors expect it to collapse | The Eastern Question, China 1895 to 1900 |
| Default | A country that can't pay foreign creditors | Mexico 1861, Egypt 1876 to 1882 |
| Broken settlement | A term of an earlier peace that is ignored | Black Sea 1870, Bosnia 1908 |
| Incident | A killing, a seized ship, an insulted envoy. Rare, and only between countries with Threat above 40 | Sarajevo, the Trent Affair |
| Unification | A national movement its opponents can't hold back any longer. Section 18 | Italy, Germany |

An incident is a spark, never a cause. Between friendly countries it fizzles. This is why Sarajevo mattered in 1914, and why the same shot fired in 1880 might not have.

### 6.2 Temperature

A crisis has a **Temperature** from 0 to 100.

| Raises it | Lowers it |
|---|---|
| A Great Power backs a side (+10, +15 if the other side already has one) | A mediator is accepted (-15) |
| Mobilizing (+15) | Standing down (-15) |
| World Tension (up to +5 a month) | A concession (-10 to -30) |
| The stake is home land or national honor (+5 a month) | Nobody mobilized this month (-5) |
| An incident (+5 to +20) | A backer restrains its side (-10) |

| Temperature | Stage | Open to players |
|---|---|---|
| 0 to 49 | **Dispute** | Back a side, stay out, mediate, offer terms |
| 50 to 79 | **Standoff** | Also mobilize, send an ultimatum, call a conference |
| 80 to 99 | **Brink** | Last chance to back down (costs prestige, less if a conference is called) |
| 100 | **War** | Limited, or a Great War if its conditions hold (section 8) |

### 6.3 Every crisis ends

A crisis lasts at most 12 months. One of these always applies, and each names what happens next:

1. **Backs down:** one side gives way. The other gets the stake.
2. **Compromise:** autonomy, partition, a plebiscite or an indemnity.
3. **Conference:** the powers decide. See below.
4. **Limited war** over the stake only.
5. **Great War.**
6. **Lapses** at 12 months: nothing changes, and the claimant keeps a grievance that makes the next one likelier.

**What a settlement does to World Tension. [Strat]** Most crises should end in peace, and how they end matters as much as that they end:

| End | World Tension | Leaves behind |
|---|---|---|
| Fair: both sides keep something, or the loser is compensated | **-5**, wearing off over two years. -8 from a conference that every side signed | Little. The two sides trust each other more (Threat -5) |
| One side backs down with its pride intact | 0 | A small grievance |
| One side is humiliated | **+5** | A scar for about eight years. The loser arms, and backing down is harder next time |
| It lapses | +2 | The cause is still there |
| A settlement is broken later | +10 | A new crisis |

So the same crisis can calm the world or bring war closer. A run of fair settlements is a détente. A run of humiliations for the same bloc is how the crises of 1905, 1908 and 1911 led to 1914.

At most two crises run at once, and one per region. Others wait, and their pressure keeps building.

### 6.4 Conferences

A conference is a result of a crisis or of a war that upset the balance, never a dated event. The Berlin Congress of 1878 is the test case: it happens when any country has won big enough against the Ottomans to alarm two or more Great Powers. It doesn't need Russia to be the winner or Germany to be the host.

- **Host:** the Great Power with the least at stake and enough prestige. In 1878 that is Germany. In another game it might be France.
- **Delegates:** Great Powers with an interest, plus the two sides.
- **Agenda:** a list of terms taken from the crisis or the peace. Each delegate votes on each by interest, weighted by its power score, and can trade votes using Compensation Due.
- **Refusing the result** is possible. It means facing everyone who voted for it, and Temperature goes to 80.

### 6.5 Interface

A crisis banner opens a screen with the stake, both sides and their backers, the Temperature with its reasons, and your options with what each will probably lead to. A smaller country in its own crisis can always make its own peace. A great power can't drag it on.

---

## 7. Limited wars and peace

This is the first system to build. It ends forever wars, and it works before anything else here exists.

### 7.1 Three kinds of war

| Kind | What's at stake | Ends by |
|---|---|---|
| **Limited** (the default) | Up to three declared aims | Settlement |
| **Great** | Each side's aims, plus promises to allies | Armistice and a peace congress (section 8.4) |
| **Destruction** | The enemy's existence | HOI4's peace conference |

**Negotiated surrender is the normal end of a war, the Great War included. [Strat]** Destruction has to be chosen: a side demands unconditional surrender. That takes high war support and the agreement of its Great Power allies. It also makes the enemy fight harder (its exhaustion grows at half the speed), since it has nothing left to negotiate for. The AI only does it to an enemy it fears more than anyone else, or one that did the same first.

Civil wars have their own endings (7.9).

### 7.2 Which wars there are

**HOI4 is the only list of wars. [Strat]** Each month the script goes through every country with `has_war` and its `enemies` array. So a war is found however it started: by a player, an old event, a decision or an ally joining. The 500 or so wars that scripts start get an ending on the day this ships, before anyone rewrites them.

| Fact | From HOI4 |
|---|---|
| Who fights whom | `enemies`, `has_war_with` |
| Who attacked | `has_offensive_war_with`, `has_defensive_war_with` |
| How long | `war_length_with` |
| How close to defeat | `surrender_progress` |
| Losses to that enemy | `casualties_inflicted_by` |
| What it was declared for | `has_war_with_wargoal_against` |
| Who fights on the same side | Everyone else with the same enemy who isn't at war with us |

**What HOI4 can't store is kept as notes on the country itself:** its aims against each enemy, how long it has held them, its exhaustion, and which crisis the war came from. `war_start_limited` declares a war and writes its aims. For a war without notes, the aims are guessed from its war goal, or from its claims. When `has_war_with` is no longer true, the notes are deleted, so they can't outlive the war or disagree with it.

Content that has its own complete ending can opt out with a flag, and the review guide says when that's allowed.

### 7.3 War score

From -100 to 100, recalculated monthly:

| Part | Range | From |
|---|---|---|
| Holding the aims | ±50 | Each month a side controls the land in dispute, up to the cap |
| Surrender progress | ±30 | HOI4's figure for both sides |
| Losses | ±15 | Each side's losses against its manpower |
| Blockade and trade | ±10 | Convoys sunk, trade lost |

Holding the aims counts most, so a war over one province is won by taking it and keeping it, not by marching on the capital.

### 7.4 Exhaustion

From 0 to 100 for each country. It rises each month from losses, land occupied, treasury and debt, and time.

**Distance and stakes decide the speed.**

| War | Rate |
|---|---|
| Defending your home | × 0.5 |
| Fighting next door for land you claim | × 1 |
| Fighting next door for something else | × 1.25 |
| An expedition overseas | × 1.5 in the first year, + 0.5 each year after |

This is the answer to France in Mexico or Vietnam. The expedition is cheap at first and ruinous by the fourth year.

**War support changes the speed. [Strat]** The rate is multiplied by 1.5 minus war support: × 0.6 at 90%, × 1 at 50%, × 1.4 at 10%. A country that believes in its war can carry it more than twice as long as one that doesn't.

*Watch the loop:* exhaustion above 50 lowers war support, which speeds up exhaustion. That loss is capped at 2% a month, so a collapse takes most of a year and can still be turned around.

| Exhaustion | Effect |
|---|---|
| 25 | Peace offers appear on both sides |
| 50 | Stability and war support start to fall. The opposition gains support |
| 75 | Units recover slower, taxes bring in less, Great Powers may mediate |
| 100 | Keeps getting worse each month: unrest, and in the end a political crisis that can bring down the government |

### 7.5 Making peace

**Terms** come from a fixed list: the aims, land, independence or autonomy for a region, an indemnity, a demilitarized zone, a trade or debt agreement, recognition, a change of government, or nothing (white peace). Each has a cost, and a side can demand terms up to its score.

**The AI settles on its own.** It accepts when the terms cost less than its position: the enemy's score + its own exhaustion / 2. It offers at 50 exhaustion, or when it has held its aims for six months.

**Players. [Strat]** A game rule, **Long Wars**:

| Setting | What it does |
|---|---|
| **Pressure** (default) | Costs grow until continuing is a bad idea. The player always decides |
| **Settled at the limit** | At 100 exhaustion the war settles on terms that match the score |

Two rules hold under both settings:
- **A side that is winning is never given a white peace.** At worst it gets what its score is worth.
- **Two AI countries never fight past 100 exhaustion.** They settle on the score. Only a war of destruction is exempt.

**A stalemate** (neither side has moved for 12 months, and the score is between -15 and 15) offers both sides a white peace with a two-year truce.

### 7.6 Carrying it out in HOI4

1. Record the terms and check that every state and country in them still exists.
2. End the war **for every pair** across the two sides with `white_peace`. A peace between the two leaders doesn't free their allies (T1), so the script goes through `enemies` on both sides.
3. Apply the terms directly: `transfer_state`, `set_autonomy`, `release`, demilitarized zones. Occupied land goes back to its owner by itself (T2), so only land that changes hands needs moving.
4. Set a real truce with `set_truce`: 5 years, or 2 after a stalemate.
5. Run **one shared cleanup** (`war_end_cleanup`): flags, ideas, missions, temporary factions, volunteers, and the list of allies.
6. Record grievances and Compensation Due.

**Keeping HOI4's conference away.** If a country capitulates, HOI4 opens its own conference, where the winner could take everything. Three guards, for every war that isn't one of destruction:

1. A settlement is offered once surrender progress passes 80% of the limit.
2. `surrender_limit` is raised while a settlement is still possible, so a country asks for terms before it collapses. The mod already uses this modifier for Switzerland.
3. If it capitulates anyway, `on_capitulation_immediate` settles on the score at once (T13).

As a last net, anything outside the declared aims costs ten times as much in the conference (`common/peace_conference/cost_modifiers`).

**Allies.** A settlement covers everyone who joined that war on either side. An ally with aims of its own against the same enemy is asked: accept, or fight on alone. This is the fault in the Paraguayan War today: its timeout makes peace between Brazil and Paraguay and leaves the allies fighting.

### 7.7 Indemnities

An indemnity is a debt from one country to another, not a timed bonus: a total, a monthly payment from one treasury and the same amount into the other. If it isn't paid, that is a cause for a crisis. Any government of the losing country owes it, and it passes to a successor state.

### 7.8 Occupations and expeditions

A country that props up a government abroad (France in Mexico, Britain in Egypt) has a **commitment** with its own exhaustion and three exits that always exist: leave, hand over to a local government, or make it a colony or protectorate if the local side is beaten. A change of government at home allows leaving at half the cost.

### 7.9 Civil wars

- They run through the same system with their own exits: victory, settlement (the rebels' demands become law), or partition after three years of stalemate.
- Great Powers can recognize a side. That is a crisis cause.
- A rebel country keeps a note of the country it came from, so if it wins, it takes over that country's treaties, debts, claims and roles.

---

## 8. World Tension and the Great War

### 8.1 World Tension

One figure from 0 to 100, separate from HOI4's. It measures how close the Great Powers are to a general war, so small wars in far places barely move it.

| Part | Up to | From |
|---|---|---|
| Hard blocs | 25 | Cohesion of the two strongest blocs, and how evenly matched their armies and navies are |
| Rivalries | 25 | Average Threat between Great Powers, the top pairs counted most |
| Arms race | 20 | Military spending as a share of GDP, compared with ten years ago, naval building most of all. Up to 10 of the 20 can come from **breakthrough weapons** (section 12.9) |
| Recent crises | 20 | Humiliations leave a scar that fades over about eight years. A fair settlement takes some off (section 6.3) |
| No room left | 10 | How little of the world is still open to expansion |

- The parts give a target, and Tension moves towards it by at most 2 a month. Shocks (a Great Power war, a broken treaty) add to it at once.
- It falls through détente: fair settlements, settled differences, shared conferences, arms limits, a beaten bloc.
- It is copied into HOI4's `threat` (60 here is 60% there), and HOI4's own sources are scaled to almost nothing (test T5), so one figure drives both.

### 8.2 What Tension does

- Speeds up crises, and makes backing down more expensive.
- Opens higher conscription and mobilization laws in peacetime.
- Creates demand for military projects (section 12).
- Raises military spending in AI budgets.

### 8.3 The Great War: conditions and a soft floor [Strat]

A crisis that reaches 100 becomes a Great War only when **all four** hold:

1. **Two blocs**, each with two or more Great Powers, and neither more than 1.6 times as strong in arms as the other.
2. **World Tension of 70 or more.**
3. **Commitment:** Great Powers on both sides backed the crisis and mobilized.
4. **Mass armies:** at least three of them have mass conscription, railways and the industry to supply millions.

If any fails, the crisis war stays limited. Outside powers can send aid and mediate, but can't turn it into a general war.

**The soft floor.** Before about 1890 the fourth condition is hard to meet by nature: no country has the industry and railways yet. On top of that, a multiplier on AI willingness to commit runs from 0.2 in 1870 to 1.0 in 1900. There is no upper date. After 1914 nothing is forced, but arms races and closed frontiers keep Tension up, so peace takes work. **No date forbids or forces it.**

A player can force the pace: build a bloc, start an arms race, refuse every conference. A Great War in 1885 should be possible for someone who works towards it, and it will look like 1870 with more countries, not like 1916. A player can also prevent it, by breaking the blocs or settling the crises.

### 8.4 During and after

- Both blocs become factions. Existing treaties are called. Neutral powers can be won over with promises (Italy 1915), which are recorded and must be honored at the peace.
- Exhaustion still runs, at the home-defense rate. At 100 a country can face mutiny, revolution or a separate peace, so the war ends even if the front doesn't move.
- **It ends in a negotiated peace too. [Strat]** A country at its limit asks for an **armistice**. It can do so alone, and its allies fight on without it. When the last Great Power of one side has asked, or both sides are at their limit, the fighting stops and a **peace congress** opens.
- **The peace congress** is the conference from section 6.4 with a longer agenda: borders, new states, colonies, indemnities, arms limits, and the promises made during the war. Winners vote by what they contributed and by their Threat from each other, so an ally that would gain too much gets stopped. A loser that still has an army in the field gets a vote on its own terms. One that has none doesn't.
- **How harsh it is depends on the score.** 1814, 1871 and 1918 are all possible, and so is a peace of exhaustion that gives nobody much.
- **HOI4's conference only opens in a war of destruction** (7.1), when a side has demanded unconditional surrender and got it.
- Afterwards ranks are redone at once, Tension falls to about 20, and grievances from the peace are the seeds of the next round.

---

## 9. Colonial competition

**The cause of the scramble is the balance, not a date.** Each region open to colonization has a **Contest** with a score for each interested power:

| Part | From |
|---|---|
| Presence | States held, treaties with local rulers, explorers, railways, trading posts |
| Closeness | Coast access, navy, neighboring land |
| Investment | Money spent there (a colonial budget) |
| Compensation Due | Section 4.5 |
| History | A small bonus for the historical owner. Bigger with Historical AI |

- **A chain reaction.** One power's gain gives the others Compensation Due, which starts their own claims. But wanting land isn't enough. Taking it has to be possible: see below.
- **Two powers with scores close to each other** raise a "Sphere or colony" crisis. Several at once lead to a conference, which is what Berlin 1884 becomes. It needs no particular country to host.
- **The neutral result.** If no power can take a region without alarming the others, the conference may give it to the weakest acceptable claimant or keep it open to all. That is how Leopold got the Congo. Here it can be any small country or ruler that asks and has little Threat, and staying acceptable (free trade, no scandal) is a condition for keeping it.
- **Local states are players.** An African state can get weapons, treaties and recognition, play the powers off, and stay independent (as Ethiopia did).

**Why it waited until the 1880s. [Strat]** For centuries Europeans held the coasts and died inland. Each region has an **Access** for each power, and a claim inland can't be larger than its Access:

| Lock | What it stops | What opens it |
|---|---|---|
| **Disease** | Garrisons and settlers die faster than they arrive | Quinine in quantity (`tech_infantry_quinine`, 1876), then tropical medicine (`tech_tropical_medicine`, 1895). The idea `afr_colonial_malaria_scourge` already stands for this on some colonies |
| **Distance** | Nothing can be supplied away from a port | Shallow river steamers, then railways |
| **Resistance** | A small column loses to a large kingdom | Breech-loading rifles, then machine guns (`tech_improved_battery_machine_guns`, 1870, and after). Local states that buy weapons close this lock again |

- Regions differ. The Congo has all three locks. The Cape has almost none, and was settled long before.
- **Coasts are open from the start**, as they were in 1857.
- The locks open one by one through the 1870s and 1880s, and Compensation Due does the rest. That is why it looked sudden.
- **It can come early**, if a power develops these for its own reasons: long colonial wars create the demand for quinine and gunboats (section 12.3). It can't come before all three.

What exists: the Berlin Conference events, claims, colonial power points and access rules. The audit lists what breaks in them. The region loop and access table are worth keeping. The hard-coded hosts, fixed invitation list and missing cores are what this replaces.

---

## 10. Economic crises

**Built on 2026-12-31 with the Panic of 1857** (ECONOMIC CRISES at the end of `_economy_banking.txt`; how it works is in `economy_overview.md`, section 5). The economy produces crises from causes, and content can shake it. **The rule is still to feed the economy's own figures, not to add events or ideas beside them.**

### 10.1 One panic, many ways in

A country's weaknesses (`crisis_stress`, 0 to 100) have four parts. The biggest counts in full and the others for about a third, so any one can be enough and none is required:

| Part | Measured by |
|---|---|
| Share prices | The market's `stock_bubble`, by how big the exchange is for its economy, and a mania |
| Banks | How much of what they can lend is lent. 100 once they've failed |
| Bad debts | What banks lost over the year, against their capital |
| Gold and government debt | Reserves below what the currency needs, suspended gold, `debt_level` near bankruptcy |

A **shock** starts a crisis: a stock market crash, failed banks, weaknesses above 60 (a small chance each month), another country's crisis, or content. **How bad it gets is the shock times the weaknesses.** A sound economy feels about a third of a shock, and under 15 of 100 nothing starts. It goes through panic, depression and recovery, and ends when it has healed, which takes longer while the weaknesses last.

### 10.2 Content: causing one

1. **Build it up.** `economy_mania_start` (railways, land, shares) makes investors borrow and shares rise for some months. Laws, debts, gold and grants to companies do the rest. A strong mania often ends in a crash without any help.
2. **Shake it.** `economic_crisis_shock` with `shock_temp`: about 30 for a failed harvest or one big bankruptcy, 50 for a lost war or a closed sea, 70 for the Panic of 1857, 100 for 1929. Call it when the cause happens.
3. **Let the player answer.** The Finance tab and the decisions work in every crisis. Focuses and events help with `economic_crisis_ease`, and laws and ideas with the modifiers `crisis_severity_factor` and `crisis_recovery_modifier`.
4. **Ask about it** with `has_economic_crisis` and `has_severe_economic_crisis`, never with a date or a flag.

A later start date can begin close to a crisis: see `crises_startup` for what a history can set. `crisis_expected` = 1 on a country keeps it from having a crisis of its own until content's shock sets it back to 0. Use it only near a start date, and make sure the shock always comes.

### 10.3 1873 as the test case

Not built. The old chain is still switched off.

| Historical cause | What content does | If it doesn't happen |
|---|---|---|
| French indemnity to Germany | A peace term pays it (section 7.7). Germany's treasury swells, and a mania starts there and in Austria | A Germany that unites later or without beating France gets no boom. Other causes remain |
| Easy money, then the gold standard | The focus changes the actual monetary law. Today it only changes factory modifiers | Money stays loose, the bubble lasts longer |
| Railway mania in the US and Austria | Focuses and land grants start a mania and give railways capital and debt | Less leverage, smaller crash |
| Suez opens | Lowers shipping costs on the route. Today it changes no trade figure | Older trade patterns last longer |
| The Vienna exchange, then Jay Cooke's bank | The bubble bursts by itself, or a shock of about 60 when a big railway company fails | The mania fades |

With all of them, a panic in the early 1870s is very likely. With two, it's likely sometime that decade. With none, no panic, and nothing breaks.

**The Great Depression** is the same recipe on a larger scale: a long mania in the biggest economy, thin banks, war debts between governments (which carry a crisis to the lender), and gold laws that keep countries from letting their money go. A severe crisis after 1913 is called the Great Depression, wherever it starts.

### 10.4 Contagion

A month after it begins, a crisis reaches other countries, once: at once in the same market, and a month later elsewhere. The share that arrives depends on what their banks lent there, their companies' branches there, trade, and the shared market. Countries that mostly live off their own land hardly notice.

### 10.5 Rules for content

- **May:** start a mania, shake the economy when a cause happens, change investor confidence, sector capital, monetary and trade laws, treasury and debt, shipping costs.
- **May not:** set a bubble, a bank's status or `crisis_severity` directly, or add a "Panic of 18xx" idea that stands in for the economy.
- **A shock needs a cause.** The Panic of 1857 has a fixed day because it's months after the start date. Later ones don't.
- **Major economic events must be able to be missed.** Gold rushes, Suez, railway booms and debt crises need a cause and a location, not a day.

---

## 11. Politics

The new politics system decides *what a country is*. This design only needs content to ask it in one agreed way, so that content written now still works when the system changes underneath.

Today content does `has_government = X` about 2,000 times and `set_politics` about 1,200 times. Both name an ideology group, and nothing reads the new system's parties.

### 11.1 The questions content may ask

One file of triggers. They can read today's flags and ideas at first and move to the new system later without content noticing.

| Question | Proposed trigger |
|---|---|
| Is it a monarchy, a republic, a dictatorship? | `gov_is_monarchy`, `gov_is_republic`, `gov_is_dictatorship` |
| Does the ruler or an elected body decide? | `gov_is_parliamentary` |
| Are elections held? | `gov_has_elections` |
| Who holds power: conservatives, liberals, socialists, the army? | `gov_led_by_conservatives` and so on |
| Is a reform done? | The law itself |
| How shaky is it? | `gov_is_stable`, `gov_is_shaky`, `gov_near_collapse` (from `political_legitimacy`) |
| Is it in a revolution? | `has_revolution` (exists, nothing sets it yet) |

And the changes: `gov_change_form`, `gov_change_leadership`, `gov_start_revolution`, `gov_ruler_dies`. Each does the cleanup that every such change needs.

### 11.2 Roles instead of tags

| Role | Trigger or variable | Instead of |
|---|---|---|
| Leader of a nation | `leads_nation_german`, `leads_nation_italian` and so on | `tag = PRS`, `country_exists = GER` |
| Government of a country in civil war | `is_legitimate_government_of` | `tag = USA` |
| Holder of a place | `controller` or `owner` of the state | A country's name |
| The other side | HOI4's `enemies`, the crisis, `rival_country` | A fixed enemy |

### 11.3 People

A historical person is a bonus, never a requirement. If content needs a "strong chancellor", it asks whether there is a capable leader in that seat. Bismarck gives a better version. If he is dead or fired, someone else can do it, at worse odds or a higher price.

### 11.4 How reform and revolution should feel

The historical road is usually the smooth one: Russia frees the serfs in 1861, legitimacy holds, and the economy gains workers. Not doing it is allowed, and it costs: unrest builds, industry lacks workers, and a revolution grows likelier each year. That is a strong tilt. A focus that is hidden unless the government is historical isn't.

---

## 12. Military research

### 12.1 The problem

Technologies have a year. Researching one early gets a penalty (a soft one, not a wall), so an army in an 1895 Great War can't get trench weapons at a sensible price, and an army in a peaceful 1935 has them anyway without ever needing them. In reality, gas, tanks and stormtroopers came one to two years after a stalemate made them necessary, and only because the chemical works, tractors and engines were already there.

So: **civilian technology says what is possible, demand says what is developed.**

### 12.2 The tools

| Tool | For | Notes |
|---|---|---|
| Technologies | Steady improvement: rifles, guns, hulls, engines | Keep the soft year penalty |
| **Special Projects** | Breakthroughs that change how wars are fought | HOI4's system, in the base game |
| Doctrines | How armies fight. Bought with experience | Already free of dates. Keep |
| MIOs | A maker's specialty (Krupp, Vickers, Schneider) | Bonus only: they need the Arms Against Tyranny DLC, so nothing may depend on one |

*Special Projects replace an earlier idea to script our own, which rested on the mistaken belief that the system needed a DLC.*

### 12.3 Demand

Each country has a **Demand** from 0 to 100 for six military needs, moved monthly:

| Need | Rises with | Projects it drives |
|---|---|---|
| Break the Line | Months at war with no real movement on a front, losses in attacks | Tanks, poison gas, creeping barrage, stormtroopers, flamethrowers |
| Hold the Line | Being attacked, being outnumbered | Machine guns, barbed wire and trench systems, concrete forts |
| Rule the Sea | A naval rival, blockade, colonies | Ironclads, torpedoes, submarines, dreadnoughts, sonar |
| See and Strike from Above | A front to watch, enemy aircraft | Observation balloons, combat aircraft, bombers, anti-aircraft guns |
| Command and Supply | Large armies, long supply lines | Field telephones, radio, motor transport, military railways |
| Colonial Warfare | Wars overseas, disease, resistance | Quinine and tropical medicine, river gunboats, light guns. These open Africa (section 9) |

- **World Tension** raises all six slowly for the Great Powers. An arms race works without a war.
- **Other people's wars count for a third**, or two thirds with observers there. That is how Europe should learn from the American Civil War and the Russo-Japanese War, and often didn't.
- **In peace it fades.** So does the wish to pay for it.

### 12.4 How demand reaches the engine

| Step | HOI4's part | Ours |
|---|---|---|
| Place | A facility building in a state, with a scientist | Turn on the four facilities (`is_buildable = no` today) and let governments order them the way they already order air bases and radar, so the budget pays |
| Points | Breakthrough points per specialization | `add_breakthrough_progress` monthly from Demand. High demand gives points in months instead of years |
| Speed | `special_project_speed_factor` | A dynamic modifier from military research spending and Demand |
| Gate | A project's `available` | **Civilian technologies and industry only. Never a date** |
| Result | `project_output` | Gives the technology and opens the ordinary ones that improve on it |

The four specializations (land, naval, air, nuclear) can be kept, and more can be defined. **Chemistry** and **Signals** are worth adding.

**Watch the follow-up technologies.** A project finished in 1895 opens technologies dated 1917, whose early-research penalty would still make them unaffordable. When a line moves to a project, its follow-ups move to the earliest year the civilian base allows, and rely on their prerequisites.

### 12.5 First projects

| Project | Civilian base it needs | Main need | Early version | After it |
|---|---|---|---|---|
| Machine Gun | Precision machining, metal cartridges | Hold | Gatling-type batteries | Lighter guns |
| Barbed Wire and Trench Systems | Steel wire | Hold | Fieldworks | Deep defense |
| Armored Vehicle | Combustion engine, tracked tractors, steel plate | Break | Steam or rail-bound versions, poor | Tank technologies |
| Poison Gas | Industrial chlorine and dyes | Break | Smoke | Masks, new agents |
| Assault Tactics | Grenades, light machine guns, trained officers | Break | Cheap: training, not industry | Doctrine branch |
| Fire Control and Barrage | Telephones, surveying, quick-firing guns | Break | Timed barrage | Counter-battery fire |
| Ironclad and Dreadnought | Steel, turbines, heavy guns | Sea | | Hull technologies |
| Submarine | Batteries, combustion engine, torpedoes | Sea | Hand or steam powered | Longer range |
| Combat Aircraft | Light engines | Above | Balloons, airships | Aircraft technologies |
| Radio | Electronics | Command | Telegraph units | Sets in vehicles |
| Railway Gun | Heavy guns, railways | Break | | |
| Jet Engine, Radar, Nuclear, Rockets | Their electronics and physics technologies | Several | | Vanilla's projects, reworked |

### 12.6 Early and late Great Wars

- **1885:** few machine guns, no engines. Fronts move, and the war is decided like 1870. If it drags on, demand gives machine guns and trenches first, because their base exists. Tanks can't come, because their base doesn't.
- **1905 to 1915:** the base for defense is ahead of the base for attack. The historical stalemate appears by itself, and the answer to it takes 12 to 30 months.
- **1930:** engines, radio and aircraft exist for civilians. Nobody built tank armies because nobody had to. The war opens like 1914 and becomes like 1940 within a year or two, because every base is ready.

### 12.7 Catching up

- A project that two or more other countries have finished costs half. An ally or patron can license one.
- A country that fought against a weapon gets a third of its progress at once.
- Small countries without a facility buy the result, not the project.

### 12.8 To fix first

Independent of everything above: ten technologies in `bad_dependency.txt` can never be researched, and others depend on them. Combat experience is worth a fifth of vanilla's, which slows doctrine in the wars that should drive it. The audit has the list.

### 12.9 Breakthroughs raise World Tension [Strat]

The first country to finish certain projects changes what everyone else's forces are worth. That does two things.

**A shock to World Tension**, inside its arms race part and never more than 10 in total:

| Project | Shock | Who feels it |
|---|---|---|
| Dreadnought | 6 | Every naval power: its battleships are outdated overnight |
| Armored Vehicle | 4 | Land powers |
| Combat Aircraft, Submarine, Poison Gas | 3 each | Everyone near, or everyone who trades by sea |
| Machine Gun, Ironclad | 2 each | Land powers, naval powers |
| Nuclear weapon, Rockets | 10 | Everyone |

- The second country to finish it gives half, the third a quarter, later ones nothing. It wears off over three years.
- It only counts once others **know**: when the weapon is shown, used in a war, or found out by spies. A country can keep it secret for surprise, or show it off to frighten a rival.

**A change in the balance.** A dreadnought cuts the worth of older battleships in `navy_score` to a third. A lead in old ships disappears, everyone starts again from almost nothing, and second-rank navies see their chance. So the naval race after 1906 comes out of the rule: Britain's safe lead is gone, and Germany's new ships are a Build-up on the route Britain cares about most.

**The loop has an end.** Tension raises demand, demand gives projects, and projects raise tension. But each project shocks only three times in a game, and the total is capped. This speeds up a race that is already on. It can't start a war by itself.

---

## 13. AI and history

How "strong tilt, no force" is written:

| Layer | What it does | Example |
|---|---|---|
| **Conditions** | Must be true. The same for everyone | Prussia needs popular support and enough strength to lead Germany |
| **Interests** | What a sensible country would want. Always counted | Threat, compensation, exhaustion |
| **Historical lean** | A multiplier of 2 to 4 on the historical choice, while its conditions hold | Bismarck avoids a two-front war |
| **Historical AI rule** | Raises the lean to about 10. Still can't choose what isn't available | |

- **Never** `factor = 0` on every other choice because history is on. If the historical choice is then unavailable, the AI has nothing. The script scan found about 285 weights that history can set to zero.
- The lean belongs to a situation, not a year. "Within ten years of losing a war" keeps working. "Between 1871 and 1875" doesn't.
- HOI4's `ai_strategy` entries (`antagonize`, `conquer`, `alliance`, `protect`) should be driven by Threat and treaties instead of fixed tags with a weight of 6,000.

---

## 14. Performance and safety

- **Pairs are the danger.** Threat is only kept between the 16 Great and secondary powers (240 pairs, monthly). Everyone else has a Threat only in a crisis or a war.
- Limits: 40 wars worked out per month (the rest take turns), 2 crises, 60 treaties. Limits are on what is calculated, never on what is listed on screen.
- **Lists are cleaned monthly.** A country that is gone is replaced by its successor or removed, and whatever depended on it ends.
- **No war effects inside war hooks** without a guard flag. A peace that fires `on_peace` that starts a war that fires `on_war` is how mods crash.
- State transfers check that the state's owner is who we think it is.
- Run math in effects, not triggers. Follow the economy's rules in `AGENTS.md`: guard divisions, `clamp` with `min` first, no math expressions in trigger blocks.
- A console test for each system, like `finance_tests`: a Great War in 1880, no Germany, no Ottoman Empire, a communist Britain, forty wars at once.

---

## 15. Engine tests to run first

Each takes minutes in-game with the console and decides how something is built. The simulator can't answer these.

**Answered by Strat, 2026-12-29:**

| # | Question | Answer | So |
|---|---|---|---|
| T1 | Does `white_peace` between two leaders also free their allies? | **No** | Peace is made for every pair, from the `enemies` arrays |
| T2 | Do occupied states go back to their owner after `white_peace`? | **Yes** | Only land that changes hands is moved |
| T8 | Can a state-built facility run a project with factories off the map? | **Yes** | Governments order facilities like air bases and radar |
| T9 | Does the AI pick scientists and projects with our facilities? | **Probably**, as long as it has the factories | Build it that way and watch the AI in the first test. If it doesn't, assign them by script |
| T12 | Do factories from the Manufacturing Base count in `num_of_military_factories`? | **Yes** | The power score sees industry already |

**Still open:**

| # | Question | If the answer is no |
|---|---|---|
| T5 | Does `TENSION_SIZE_FACTOR = 0` silence HOI4's own tension but keep `add_named_threat`? | Correct the difference monthly |
| T6 | Does `add_to_war` work whatever the faction rules say, with `single_target_only`? | Temporary factions |
| T10 | Do cost modifiers in the peace conference see our variables? | Use country flags |
| T11 | What decides surrender for a faction when no country meets the factory requirement for a major? | Lower the requirement |
| T13 | Can a peace made in `on_capitulation_immediate` stop HOI4's conference from opening? | Rely on the raised `surrender_limit` and earlier offers |

T3 and T4 asked about `start_peace_conference` for limited wars, and T7 about catching every declaration of war. Neither is needed anymore: settlements use `white_peace` and terms, and wars are read from HOI4.

---

## 16. Build order

Each step works without the later ones.

| Step | What | Why here |
|---|---|---|
| 0 | Engine tests. Fix the confirmed bugs of high severity | Everything depends on the answers |
| 1 | **War aims, exhaustion, settlements** (section 7) | Ends forever wars in existing content at once |
| 2 | **Role and government triggers** (11.1, 11.2) | Small. New content can use them right away |
| 3 | **Power score tuning, Threat, Compensation**, Great Powers screen (4) | Base for the rest |
| 4 | **Treaties** (5) | |
| 5 | **Crises and conferences** (6), then **unification** (18). First cases: the Eastern Question, Schleswig | Replaces the Berlin Congress chain, and makes sure Germany and Italy unite |
| 6 | **World Tension and the Great War** (8) | Needs 3 to 5 |
| 7 | **Colonial competition** (9) | Needs 3 and 5 |
| M | **Military projects** (12) | Can start after step 1, alongside the rest |
| E | **Economic crises** (10) | Built with M14. 1873 and the Great Depression still need content |

The mockup rule applies: screens for the Great Powers, crises, peace terms and projects need Strat's approval first.

---

## 17. Open decisions

Each has a default, so work can start.

| # | Question | Default |
|---|---|---|
| 1 | *Answered:* the 30-day truce stays. The war score (0.3 per province, 10 per convoy) stays too, since it matters little once wars end by settlement | Section 3 |
| 2 | *Answered:* the power score stays for the rank, and Threat comes from armies, navies and build-ups instead | Section 4 |
| 3 | Crises with a Temperature (Victoria II) or a play with timed phases (Victoria III)? | Temperature |
| 4 | Revive the foreign influence decisions as patrons, or delete them? | Revive inside step 3 |
| 5 | Delete the commented-out peace deal code when settlements are in? | Yes. Its cost by state value is worth keeping |
| 6 | Combat experience at 0.05 (vanilla 0.25) and engagement width at 5 (vanilla 2): intended? | Keep until projects are tested together with them |
| 7 | Special Projects as the base for military research (12.2)? | Yes. The answer given on 2026-12-29 (script our own programs) rested on a question that wrongly said they needed a DLC |
| 8 | Which politics system is the source of truth, the old parliament or the new parties? | The new one. Old content reads it through the triggers in 11.1 |
| 9 | Should there be a First Sino-Japanese War? The mod has none | Yes, as a crisis over Korea |
| 10 | *Answered:* Austria can't unite Germany itself. A road through letting go of Hungary is up to Austria's developer | Section 18.3 |
| 11 | *Answered:* an all-out Austria holds unification back until about 1890, and gets a weakened Germany | Sections 18.2 and 18.6 |

---

## 18. National unification

**[Strat]** Germany and Italy have to unite. This is the one place where the mod decides the *result*. It doesn't decide who leads, when, how, or what the losers keep.

It isn't done with a date. The people want it, the wish keeps growing, and holding it back costs more each year than the last.

### 18.1 The movement

Each of the two nations has a **Movement** with **Popular Support** from 0 to 100, about 35 in 1857.

| Pushes it up | Slows it down |
|---|---|
| Railways and trade across the borders, a customs union | Censorship, banned societies, garrisons |
| Schools and literacy | A government that gives its own people what they want |
| Cities, a growing middle class | Small states that prosper alone |
| **Supernationalists**, by their strength in each state of the nation (the interest group exists: `ig_supernationalists`) | Supernationalists suppressed or bought off |
| A foreign threat, or a neighbor that has just united | |
| A lost war or a debt crisis of the power that holds it back (+20 at once) | |

- **It counts people, not countries.** Support is measured across the nation's homelands (`homelands_1857.csv`, which migration will use too), so annexing a small state doesn't make its people stop wanting it.
- **It can slow to a crawl. It never falls for long, and it never stops.** That is the whole guarantee.

### 18.2 Containment

Austria, or whoever else stands in the way, can **Contain** the Movement. This works, and it wears out:

- At first it slows support by about half.
- Every month adds **Strain**, faster the higher the support. Strain makes containment work less, and costs money, garrisons and stability at home. It spreads to the container's other peoples: a Vienna that shoots in Milan is heard in Budapest.
- A lost war adds 30 Strain at once.

How long that lasts, from a small model of these rules with first-guess numbers:

| Game | A state can claim the lead (60) | Can't be contained (100) |
|---|---|---|
| Usual containment, a strong push, Austria loses a war in 1866 | 1866 | 1873 |
| Usual containment, no war | 1869 | 1883 |
| Hard containment, no war | 1874 | 1886 |
| Austria does everything it can, and Germany stays backward | 1875 | 1890 |

**About 1890 is the limit, for a very dedicated Austria. [Strat]** That is about twenty years more than in history. It is a real success, because the Germany that comes out of it is a weak one (18.6).

### 18.3 Who leads

**From 60 support** any state of the nation may claim the lead and unite it, by war, deal, plebiscite or a shared crown. Most games end here, and this is where the existing Prussian and Piedmontese content belongs.

A claim's **Lead** is worked out from army, economy, prestige, how much of the nation it already holds, whether the people support it, and which Great Power backs it.

| Germany | Italy |
|---|---|
| **Prussia:** the best odds. Army, industry, customs union | **Piedmont:** the best odds. A constitution, an army, a French patron |
| **Bavaria:** southern, Catholic, acceptable to Vienna. Needs Austria's backing or Prussia's defeat | **Tuscany or the Two Sicilies:** if Piedmont fails or they reform first |
| **Saxony, Hanover and others:** as a compromise nobody fears | **The Pope:** as head of a federation |
| **A national assembly:** a revolution unites it from below, as tried in 1848 | **A republic:** Mazzini's or Garibaldi's |

**Austria itself doesn't unite Germany. [Strat]** It would throw the whole balance off. It can pick who does. Whoever develops Austria's content may add a road that starts with letting go of Hungary, but it's off by default and the AI never takes it.

### 18.4 The breaking point

**At 100, containing is no longer an option.** The container gets a crisis (section 6) with three ways out, and all three lead to a united country:

| Choice | What happens |
|---|---|
| **Bend: back a leader of its own** | Austria picks Bavaria, or an Italian state, and lets it unite the nation as its ally. It keeps its standing, some influence and most of its land. Prussia may refuse, which is a limited war |
| **Bend: make terms with the strongest** | It gives up its claim for something: a treaty, compensation elsewhere, its own German lands left alone |
| **Break: refuse** | A general rising in the nation's homelands with the strongest claimant at its head, and trouble among the container's own peoples. It loses more than it would have given |

Bending earlier is cheaper. An Austria that sponsors Bavaria at 70 support gets far better terms than one that is forced to at 100.

### 18.5 Always a way

- **No candidate left?** If the strong states are gone, or a player's Prussia isn't interested, the largest state left leads. If there is none, a revolution creates one.
- **A foreign power holds the land?** Then it is the container. If France holds the Rhineland, the rising is against France.
- **United means enough, not all:** at least 60% of the nation's people outside the container's own land. Germany without Austria counts. So does Italy without Rome or Trieste. What's missing stays as a claim, and as a cause for later crises.
- **One formation effect** for every route and every leader. It sets the same role (`leads_nation_german`, `leads_nation_italian`), so everything after it works whoever won. Today those things are tied to Prussia and Piedmont, and the audit lists where.
- **The Historical AI rule** makes Prussia and Piedmont likelier. It doesn't switch off the rest.

### 18.6 What the new country is like

It keeps what its road made it: government, capital, allies, enemies, and the debts of the states that joined. A Bavarian Germany starts as Austria's friend and without Prussia's army. A Germany born in revolution frightens every throne.

**The later, the weaker. [Strat]** A Germany held back until 1890 has missed twenty years of one market, one army and one treasury. It starts with states that never merged their laws, debts and armies, fewer railways across its borders, scars from the unrest, and rivals who have already divided the colonies and made their alliances. It catches up over time, since its people and its coal are still there.

The other powers react to every version, because a united Germany changes the balance whoever wears the crown.
