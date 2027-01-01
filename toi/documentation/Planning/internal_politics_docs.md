<style>
	/* Table colors: light mode */
	body {
		--table-border: black;
		--row-text: black;
		--example-header: #f6e985;
		--example-header-text: black;
		--example-row-even: #fffff1;
		--example-row-odd: #e5e8e8;
		--example-row-hover: #eeee30dd;
		--define-header: #85dff6;
		--define-header-text: black;
		--define-row-even: #f1ffff;
		--define-row-odd: #e5e8e8;
		--define-row-hover: #30eededd;
		--fit-a3: #1b64be;
		--fit-a3-text: #ffffff;
		--fit-a2: #6aabf1;
		--fit-a2-text: #10233b;
		--fit-a1: #c3dcf9;
		--fit-a1-text: #10233b;
		--fit-0: #ebebeb;
		--fit-0-text: #333333;
		--fit-d1: #f8d0cd;
		--fit-d1-text: #4a1414;
		--fit-d2: #ee8f8b;
		--fit-d2-text: #2c0909;
		--fit-d3: #c23636;
		--fit-d3-text: #ffffff;
	}
	/* Table colors: dark mode, from the system setting. Keep both dark lists the same */
	@media (prefers-color-scheme: dark) {
		body:not(.vscode-light):not(.vscode-high-contrast-light) {
			--table-border: #5f6368;
			--row-text: #e4e4e4;
			--example-header: #5e4f12;
			--example-header-text: #fff0b3;
			--example-row-even: #26251d;
			--example-row-odd: #313437;
			--example-row-hover: #665810dd;
			--define-header: #17495c;
			--define-header-text: #c8f0ff;
			--define-row-even: #1c282c;
			--define-row-odd: #313437;
			--define-row-hover: #14646edd;
			--fit-a3: #8cc0f7;
			--fit-a3-text: #10233b;
			--fit-a2: #2a6fc4;
			--fit-a2-text: #ffffff;
			--fit-a1: #1d4070;
			--fit-a1-text: #ffffff;
			--fit-0: #363636;
			--fit-0-text: #dddddd;
			--fit-d1: #5b2b2c;
			--fit-d1-text: #ffffff;
			--fit-d2: #a63d3e;
			--fit-d2-text: #ffffff;
			--fit-d3: #f3a19f;
			--fit-d3-text: #3b0d0d;
		}
	}
	/* Table colors: dark mode, from the VS Code theme */
	body.vscode-dark, body.vscode-high-contrast:not(.vscode-high-contrast-light) {
		--table-border: #5f6368;
		--row-text: #e4e4e4;
		--example-header: #5e4f12;
		--example-header-text: #fff0b3;
		--example-row-even: #26251d;
		--example-row-odd: #313437;
		--example-row-hover: #665810dd;
		--define-header: #17495c;
		--define-header-text: #c8f0ff;
		--define-row-even: #1c282c;
		--define-row-odd: #313437;
		--define-row-hover: #14646edd;
		--fit-a3: #8cc0f7;
		--fit-a3-text: #10233b;
		--fit-a2: #2a6fc4;
		--fit-a2-text: #ffffff;
		--fit-a1: #1d4070;
		--fit-a1-text: #ffffff;
		--fit-0: #363636;
		--fit-0-text: #dddddd;
		--fit-d1: #5b2b2c;
		--fit-d1-text: #ffffff;
		--fit-d2: #a63d3e;
		--fit-d2-text: #ffffff;
		--fit-d3: #f3a19f;
		--fit-d3-text: #3b0d0d;
	}

	p {
		line-height: 1.4;
	}
	table, th, td {
		border: 1px solid var(--table-border);
		text-align: center;
		padding: 8px;
		
		line-height: 1;
	}
	.example-header {
		background-color: var(--example-header);
		color: var(--example-header-text);
	}
	.example-row:nth-child(even) {
		background-color: var(--example-row-even);
		color: var(--row-text);
	}
	.example-row:nth-child(odd) {
		background-color: var(--example-row-odd);
		color: var(--row-text);
	}
	.example-row:hover {
		font-weight: bold;
		background-color: var(--example-row-hover);
		color: var(--row-text);
	}
	.define-header {
		background-color: var(--define-header);
		color: var(--define-header-text);
	}
	.define-row:nth-child(even) {
		background-color: var(--define-row-even);
		color: var(--row-text);
	}
	.define-row:nth-child(odd) {
		background-color: var(--define-row-odd);
		color: var(--row-text);
	}
	.define-row:hover {
		font-weight: bold;
		background-color: var(--define-row-hover);
		color: var(--row-text);
	}


	/* Fit of every pair */
	table.fit-chart {
		border-collapse: collapse;
		width: auto;
	}
	.fit-chart th, .fit-chart td {
		padding: 4px 3px;
		min-width: 17px;
		font-size: 11px;
	}
	.fit-chart tr > th:first-child {
		text-align: right;
		white-space: nowrap;
	}
	.fit-chart .example-header th {
		vertical-align: bottom;
	}
	.fit-chart .example-header span {
		writing-mode: vertical-rl;
		transform: rotate(180deg);
		white-space: nowrap;
	}
	.fit-chart .fit-gap {
		border-left-width: 3px;
	}
	.fit-chart .fit-gap-row > * {
		border-top-width: 3px;
	}
	.fit-chart tr:hover > td {
		font-weight: bold;
	}
	.fit-a3 {
		background-color: var(--fit-a3);
		color: var(--fit-a3-text);
	}
	.fit-a2 {
		background-color: var(--fit-a2);
		color: var(--fit-a2-text);
	}
	.fit-a1 {
		background-color: var(--fit-a1);
		color: var(--fit-a1-text);
	}
	.fit-0 {
		background-color: var(--fit-0);
		color: var(--fit-0-text);
	}
	.fit-d1 {
		background-color: var(--fit-d1);
		color: var(--fit-d1-text);
	}
	.fit-d2 {
		background-color: var(--fit-d2);
		color: var(--fit-d2-text);
	}
	.fit-d3 {
		background-color: var(--fit-d3);
		color: var(--fit-d3-text);
	}

	div.tablecontainer {
		overflow-x: auto;
	}
</style>

# EoaNBR Internal Politics Documentation

*Written by Vanadium*

This page is the design of the internal politics system: how interest groups, parties, governments, laws and revolutions work together. The long tables are in the appendices.

## Contents

- [Status of this document](#status-of-this-document)
- [1. Overview](#1-overview)
	- [The loop](#the-loop)
	- [The player](#the-player)
	- [Government types](#government-types)
	- [National values](#national-values)
	- [Tribes and very small countries](#tribes-and-very-small-countries)
- [2. Interest groups](#2-interest-groups)
	- [The groups](#the-groups)
	- [Unlocking groups](#unlocking-groups)
	- [Values of a group](#values-of-a-group)
	- [How the values are calculated](#how-the-values-are-calculated)
	- [Numbers behind the formulas](#numbers-behind-the-formulas)
	- [Views on laws](#views-on-laws)
	- [Traits](#traits)
- [3. Parties](#3-parties)
	- [Values of a party](#values-of-a-party)
	- [Default parties](#default-parties)
	- [How groups choose a party](#how-groups-choose-a-party)
	- [Voting together](#voting-together)
	- [Party treasuries](#party-treasuries)
- [4. Elections and government](#4-elections-and-government)
	- [Elections](#elections)
	- [Heads of state](#heads-of-state)
	- [Coalitions](#coalitions)
	- [How a coalition forms](#how-a-coalition-forms)
	- [Coalition Cohesion](#coalition-cohesion)
- [5. Laws and policies](#5-laws-and-policies)
	- [What a group thinks of a law change](#what-a-group-thinks-of-a-law-change)
	- [Passing a law](#passing-a-law)
	- [Negotiation](#negotiation)
	- [Laws the government starts](#laws-the-government-starts)
	- [Executive orders](#executive-orders)
	- [Pace of reform](#pace-of-reform)
	- [How the AI picks laws](#how-the-ai-picks-laws)
	- [Policies](#policies)
- [6. Revolutions](#6-revolutions)
	- [How a movement forms](#how-a-movement-forms)
	- [Pressure](#pressure)
	- [What the player can do](#what-the-player-can-do)
	- [When pressure reaches 100](#when-pressure-reaches-100)
	- [Afterwards](#afterwards)
- [7. Build plan](#7-build-plan)
	- [Build order](#build-order)
	- [Plan for build step 1](#plan-for-build-step-1)
	- [Plan for build step 2](#plan-for-build-step-2)
	- [Open questions](#open-questions)
	- [Left for later](#left-for-later)
- [8. Script reference](#8-script-reference)
- [Appendix A: Views of each group](#appendix-a-views-of-each-group)
	- [Views: Institutional groups](#views-institutional-groups)
	- [Views: Ideological groups](#views-ideological-groups)
	- [Views: Contextual groups](#views-contextual-groups)
	- [How the views were tested](#how-the-views-were-tested)
- [Appendix B: Trait list](#appendix-b-trait-list)
	- [Traits: Every view](#traits-every-view)
	- [Traits: Society](#traits-society)
	- [Traits: Religion](#traits-religion)
	- [Traits: Government](#traits-government)
	- [Traits: Economy](#traits-economy)
	- [Traits: War and empire](#traits-war-and-empire)
	- [Traits: Industry lobbies](#traits-industry-lobbies)
	- [Notes on the list](#notes-on-the-list)
- [Appendix C: Decision log](#appendix-c-decision-log)

## Status of this document

This is the plan for the new internal politics system. The design is under final review, and most of it is not coded yet. The biggest recent change is that the political axes are gone: groups now have views on specific laws.

- Everything here is agreed, unless it is marked **[Proposed]** (nobody has signed it off) or **[Open]** (needs a decision).
- All numbers are starting values to tune in playtests.
- The [decision log](#appendix-c-decision-log) lists what was decided and what was replaced.

**Scope.** The new system stays separate from the old one until it can fully replace it.

- Country setup for the new system lives in `common/scripted_effects/_eoanbr_history_1857.txt`, not in the countries' own history files. Ignore the laws those history files add.
- Don't touch old laws, the HOI4 ideologies (centrism, traditional conservatism and so on), events, decisions or focuses yet. They get converted later.
- Design comes first. No new mechanics are coded until the plan is settled.

## 1. Overview

### The Loop

- The player leads the country through growth and strife, by organizing and leading political, economic and societal policy and action.
- Internal game mechanisms may assist, hold, and strive to block player progress, but the player is still meant to have a degree of agency as the soul of the country. This assistance, hold, blockage, may change over time at different points of gameplay, depending on both pre-scripted and randomized context.
- This document mainly focuses on the mechanisms of internal politics game loop, but it will interact with economic and societal mechanisms as they are interconnected in gameplay.
- Below is a short summary of the broad gameplay loop related to internal politics.

```mermaid
flowchart LR
	Pops[Pops] -->|popularity| IG[Interest groups]
	Pops[Pops] -->|consciousness| Rigidity[Political Rigidity]
	Economy[Economy and institutions] -->|strength| IG
	Economy[Economy and institutions] -->|wealth and security| Pops
	IG -->|join together| Parties
	Parties -->|elections or appointment| Gov[Government]
	Gov -->|proposes and votes| Laws
	Laws -->|change| Pops
	Laws -->|change| Economy
	Rigidity[Political Rigidity] -.->|institutions or ideologies| IG
	Player([Player]) -.->|amenability, negotiation, orders| Gov
	Player([Player]) -.->|builds, organizes| Economy[Economy and institutions]
```

### The Player

- The player is the soul of the state, and is not necessarily attached directly with the head of state or a party.
- The player still has agency to pursue laws and policies, but political groups, organized as interest groups, parties, coalitions, and characters have their own beliefs and agendas.
- Depending on context, the player may be working together with these various groups, or are being worked against.
- Players, for instance, can sponsor a law to be deliberated through the law passing process. Laws can only be selected to pursue if a group, party, or head character of the coalition, has interest in voting for it.
- The government can also [start a law itself](#laws-the-government-starts) when nearly everyone in power wants it, so the player can't ignore a very popular law.
- After losing an election, the player carries on with the new government. It may resist what the player wants, and it is open to things the last one wasn't.
- Staying with one party for too long should be a bad plan, above all in democracies, as it breeds both rigidity and consciousness that is a path to revolution. Instead, gradual reform via shifting across the political spectrum should be incentived, because it is a much long-term stable process.

### Government types

There is no single method to determine a government type. Instead, three law categories distinguish what type of government structure your country has, so that the game can represent a much greater array of historic governement systems:

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Law category</th>
			<th>What it decides</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>The Head of State and what Interest Groups can thrive</td>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>Whose Pops types can hold power and vote</td>
		</tr>
		<tr class="example-row">
			<td>Role of the Legislature</td>
			<td>The process to legislation and policy-making</td>
		</tr>
	</table>
</div>

### National values

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Value</th>
			<th>What it represents</th>
			<th>Its jobs</th>
		</tr>
		<tr class="example-row">
			<td>Political Legitimacy</td>
			<td><p>How legitimate the whole structure of government is</p></td>
			<td><p>Scales the head of state's strength, protects the form of government, slows revolutions and lowers militancy</p></td>
		</tr>
		<tr class="example-row">
			<td>Political Rigidity</td>
			<td><p>How firmly politics is held by its institutions. High: people and power gather in institutional groups. Low: they gather in ideological groups</p></td>
			<td><p>Raises the cost of negotiating, makes laws take up to 25% longer, and holds people and power in institutional groups</p></td>
		</tr>
		<tr class="example-row">
			<td>Coalition Cohesion</td>
			<td><p>How well the ruling coalition holds together</p></td>
			<td><p>Sets how fast Negotiation Power builds up, and ends the government below 20</p></td>
		</tr>
		<tr class="example-row">
			<td>Bureaucratic Capacity</td>
			<td><p>The economy's administrative capacity, reused and not built twice</p></td>
			<td><p>None in politics. It already limits taxes and spending</p></td>
		</tr>
	</table>
</div>

The effects of each level are listed in `internal_politics_redesign.txt`.

#### What moves Political Legitimacy

```
target = 10 + average approval of all groups, weighted by strength
```

It moves 0.5 a month toward the target, so a cost of 20 takes over 3 years to recover. Lost wars, defaults and scandals lower it directly. Each country's starting value is set in the 1857 setup.

#### What moves Political Rigidity

- **Up:** legitimacy, administrative capacity, laws such as Monarchy and Theocracy, and long quiet periods.
- **Down:** lost wars, economic crises, defaults, failed reforms, upheaval events at home, and upheaval abroad (a revolutionary year like 1848 lowers it everywhere, less so in distant countries).

High rigidity is not simply good. It also makes laws slower and harder to pass.

### Tribes and very small countries

They have two to four interest groups and no elections. Their laws go through the same three stages as everyone else's, with the head of state deciding each one, much as in an autocracy.

These are the countries with the Chiefdom law (81 at the start), without the Divine Right tech, or with fewer than 100,000 people. Their groups are the strongest of Tribalists or Monarchists, Clergy, Army and Ruralists.

## 2. Interest groups

Interest groups represent groups of the population in a country and what laws and policies they are willing to support. In general, there are two types of interest groups, Institutional and Ideological interest groups.

- **Institutional**: Pops in society with established or potential organizational power. The pops view their livelihoods and societal standing based on the power and security of their institution and are incentivized to vote/support laws and policies that protect their institution. 

- **Ideological**: Pops in society that are more opinionated on how the world and society should function based on philosophical or political belief. Not attached to a particular defense of established organizations, they are more likely to pursue changes that are untested, if it matches their beliefs.

Many institutional groups have an ideological counterpart and vice-versa. Socialists, for example, are Laborists who have turned against the establishment or want a revolution. Low Political Rigidity moves people from the first to the second, and high rigidity draws them back.

### The groups

#### Institutional groups

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Group</th>
			<th>Strength comes from</th>
		</tr>
		<tr class="example-row">
			<td>Landowners</td>
			<td>Land they own, and rent</td>
		</tr>
		<tr class="example-row">
			<td>Capitalists</td>
			<td>Profits and company lobbying</td>
		</tr>
		<tr class="example-row">
			<td>Laborists</td>
			<td>Employed workers, unions</td>
		</tr>
		<tr class="example-row">
			<td>Bureaucrats</td>
			<td>Filled government jobs</td>
		</tr>
		<tr class="example-row">
			<td>Army</td>
			<td>Manpower and military funding</td>
		</tr>
		<tr class="example-row">
			<td>Monarchists</td>
			<td>Governance Principles, legitimacy</td>
		</tr>
		<tr class="example-row">
			<td>Clergy</td>
			<td>Religious Acceptance, religious schools and courts</td>
		</tr>
		<tr class="example-row">
			<td>Intelligentsia</td>
			<td>Education, qualified pops</td>
		</tr>
		<tr class="example-row">
			<td>Navy</td>
			<td>Fleet size and funding</td>
		</tr>
		<tr class="example-row">
			<td>Securocrats</td>
			<td>Policing and Internal Security laws, intelligence funding</td>
		</tr>
		<tr class="example-row">
			<td>Entrepreneurs</td>
			<td>Small and new industries outside the big companies</td>
		</tr>
		<tr class="example-row">
			<td>Urbanists</td>
			<td>Urban population, services</td>
		</tr>
		<tr class="example-row">
			<td>Ruralists</td>
			<td>Peasants, village life</td>
		</tr>
		<tr class="example-row">
			<td>Tribalists</td>
			<td>Chiefdom law, tribal population</td>
		</tr>
	</table>
</div>

#### Ideological groups and their counterparts

<div>
	<table >
		<tr class="example-header">
			<th>Ideological group</th>
			<th>Draws mostly from</th>
		</tr>
		<tr class="example-row">
			<td>Collectivists, Vanguardists, Communists</td>
			<td>Laborists</td>
		</tr>
		<tr class="example-row">
			<td>Agrarians</td>
			<td>Ruralists</td>
		</tr>
		<tr class="example-row">
			<td>Liberals</td>
			<td>Entrepreneurs, Intelligentsia</td>
		</tr>
		<tr class="example-row">
			<td>Egalitarians</td>
			<td>Intelligentsia, Laborists</td>
		</tr>
		<tr class="example-row">
			<td>Solidarists</td>
			<td>Laborists, Clergy</td>
		</tr>
		<tr class="example-row">
			<td>Conservatives</td>
			<td>Capitalists, Bureaucrats</td>
		</tr>
		<tr class="example-row">
			<td>Reactionaries</td>
			<td>Landowners, Monarchists</td>
		</tr>
		<tr class="example-row">
			<td>Moralists</td>
			<td>Clergy</td>
		</tr>
		<tr class="example-row">
			<td>Patriots, Chauvinists</td>
			<td>Army</td>
		</tr>
		<tr class="example-row">
			<td>Fascists</td>
			<td>Securocrats, Army</td>
		</tr>
		<tr class="example-row">
			<td>Anarchists</td>
			<td>Laborists, Ruralists</td>
		</tr>
		<tr class="example-row">
			<td>Environmentalists</td>
			<td>Urbanists, Intelligentsia</td>
		</tr>
	</table>
</div>

#### Contextual groups

Most groups are generic and can appear in every country (some only once their tech is known). These six appear only in the right context. They were a third type, "particularist", in the code. They now belong to the two normal types:

- **Foreign Interests** is institutional. Its strength comes from foreign branches and their lobbying.
- **The other five** are ideological. Their attraction comes from the culture and religion of the population, not from class.

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Group</th>
			<th>Appears when</th>
		</tr>
		<tr class="example-row">
			<td>Independence Supporters</td>
			<td><p>The country is another country's subject</p></td>
		</tr>
		<tr class="example-row">
			<td>Cultural Minorities</td>
			<td><p>Marginalized cultures are at least 5% of the population</p></td>
		</tr>
		<tr class="example-row">
			<td>Religious Minorities</td>
			<td><p>Marginalized religions are at least 5% of the population</p></td>
		</tr>
		<tr class="example-row">
			<td>Separatists</td>
			<td><p>A marginalized culture is the majority in at least one state</p></td>
		</tr>
		<tr class="example-row">
			<td>Supernationalists</td>
			<td><p>An event, focus or decision adds it. At the start of 1857 every German and Italian country has it, Switzerland and Luxembourg included</p></td>
		</tr>
		<tr class="example-row">
			<td>Foreign Interests</td>
			<td><p>Foreign companies have a branch in the country, or the law grants foreign concessions</p></td>
		</tr>
	</table>
</div>

**Supernationalists are only added by hand,** with `ig_add_group`. Content that unites Germany or Italy should take them away again with `ig_remove_group` (see [Scripted Effects](#scripted-effects)), and a German or Italian country that is founded during the game needs them added.

A group that appears starts with no followers and grows at the normal monthly step. When its context ends, its people go back to the other groups.

### Unlocking groups

Every interest group is unlocked by a tech in the Socio-Economics or Humanities trees. Which tech unlocks which group:

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Group</th>
			<th width=140px>Tech</th>
			<th width=140px>Year</th>
			<th width=140px>Tree</th>
			<th>Why</th>
		</tr>
		<tr class="example-row">
			<td>Monarchists</td>
			<td>Divine Right</td>
			<td>1500</td>
			<td>Humanities</td>
			<td><p>God chose the king</p></td>
		</tr>
		<tr class="example-row">
			<td>Clergy</td>
			<td>Divine Right</td>
			<td>1500</td>
			<td>Humanities</td>
			<td><p>God chose his judges and schools too</p></td>
		</tr>
		<tr class="example-row">
			<td>Landowners</td>
			<td>Divine Right</td>
			<td>1500</td>
			<td>Humanities</td>
			<td><p>The same tech opens Estate Society</p></td>
		</tr>
		<tr class="example-row">
			<td>Moralists</td>
			<td>Printing Press</td>
			<td>1500</td>
			<td>Humanities</td>
			<td><p>Bibles and pamphlets reach ordinary homes</p></td>
		</tr>
		<tr class="example-row">
			<td>Ruralists</td>
			<td>Divine Right</td>
			<td>1500</td>
			<td>Socio-Economics</td>
			<td><p>As cities modernise, the countryside organises against them</p></td>
		</tr>
		<tr class="example-row">
			<td>Army</td>
			<td>Balance of Power</td>
			<td>1700</td>
			<td>Humanities</td>
			<td><p>Rival states keep standing armies</p></td>
		</tr>
		<tr class="example-row">
			<td>Conservatives</td>
			<td>Popular Sovereignty</td>
			<td>1700</td>
			<td>Humanities</td>
			<td><p>Rulers answer to those who own property</p></td>
		</tr>
		<tr class="example-row">
			<td>Patriots</td>
			<td>Popular Sovereignty</td>
			<td>1700</td>
			<td>Humanities</td>
			<td><p>Citizens bear arms for their country</p></td>
		</tr>
		<tr class="example-row">
			<td>Agrarians</td>
			<td>Romanticism</td>
			<td>1700</td>
			<td>Humanities</td>
			<td><p>Poets praise the village over the factory. It also opens Agrarian Economy</p></td>
		</tr>
		<tr class="example-row">
			<td>Bureaucrats</td>
			<td>Bureaucracy</td>
			<td>1700</td>
			<td>Socio-Economics</td>
			<td><p>Paid officials replace nobles and tax farmers</p></td>
		</tr>
		<tr class="example-row">
			<td>Capitalists</td>
			<td>Capitalism</td>
			<td>1700</td>
			<td>Socio-Economics</td>
			<td><p>Land, factories and ideas belong to their owners</p></td>
		</tr>
		<tr class="example-row">
			<td>Liberals</td>
			<td>Liberalism</td>
			<td>1750</td>
			<td>Humanities</td>
			<td><p>Rights come with being human</p></td>
		</tr>
		<tr class="example-row">
			<td>Reactionaries</td>
			<td>Separation of Powers</td>
			<td>1750</td>
			<td>Humanities</td>
			<td><p>The first attack on absolute rule creates its defenders</p></td>
		</tr>
		<tr class="example-row">
			<td>Intelligentsia</td>
			<td>State Universities</td>
			<td>1750</td>
			<td>Humanities</td>
			<td><p>Universities train engineers and officials</p></td>
		</tr>
		<tr class="example-row">
			<td>Entrepreneurs</td>
			<td>Classical Economics</td>
			<td>1750</td>
			<td>Socio-Economics</td>
			<td><p>Free trade, low taxes and a state that keeps out</p></td>
		</tr>
		<tr class="example-row">
			<td>Collectivists</td>
			<td>Socialism</td>
			<td>1800</td>
			<td>Socio-Economics</td>
			<td><p>Owen's mill and Fourier's communes</p></td>
		</tr>
		<tr class="example-row">
			<td>Anarchists</td>
			<td>Socialism</td>
			<td>1800</td>
			<td>Socio-Economics</td>
			<td><p>Proudhon wants no state at all</p></td>
		</tr>
		<tr class="example-row">
			<td>Laborists</td>
			<td>Trade Unions</td>
			<td>1820</td>
			<td>Socio-Economics</td>
			<td><p>Britain legalizes unions in 1824</p></td>
		</tr>
		<tr class="example-row">
			<td>Egalitarians</td>
			<td>Egalitarianism</td>
			<td>1820</td>
			<td>Humanities</td>
			<td><p>If all are equal, everyone can vote</p></td>
		</tr>
		<tr class="example-row">
			<td>Navy</td>
			<td>Gunboat Diplomacy</td>
			<td>1840</td>
			<td>Humanities</td>
			<td><p>A steamer offshore makes the argument</p></td>
		</tr>
		<tr class="example-row">
			<td>Urbanists</td>
			<td>Sewage System</td>
			<td>1860</td>
			<td>Socio-Economics</td>
			<td><p>Clean water ends cholera, and cities start to plan</p></td>
		</tr>
		<tr class="example-row">
			<td>Communists</td>
			<td>Communism</td>
			<td>1870</td>
			<td>Socio-Economics</td>
			<td><p>The Paris Commune gives Marx's followers a model</p></td>
		</tr>
		<tr class="example-row">
			<td>Chauvinists</td>
			<td>Imperialism</td>
			<td>1880</td>
			<td>Humanities</td>
			<td><p>Colonies become a matter of national pride</p></td>
		</tr>
		<tr class="example-row">
			<td>Solidarists</td>
			<td>Corporatism</td>
			<td>1890</td>
			<td>Humanities</td>
			<td><p>The Church's answer to socialism</p></td>
		</tr>
		<tr class="example-row">
			<td>Securocrats</td>
			<td>Intelligence Agencies</td>
			<td>1910</td>
			<td>Humanities</td>
			<td><p>Spies become civil servants, with an office, a budget and a file on everyone</p></td>
		</tr>
		<tr class="example-row">
			<td>Vanguardists</td>
			<td>Total War</td>
			<td>1915</td>
			<td>Humanities</td>
			<td><p>The war that brings the Bolsheviks to power</p></td>
		</tr>
		<tr class="example-row">
			<td>Fascists</td>
			<td>Fascism</td>
			<td>1925</td>
			<td>Humanities</td>
			<td><p>One leader, and someone to blame</p></td>
		</tr>
		<tr class="example-row">
			<td>Environmentalists</td>
			<td>Environmentalism</td>
			<td>1970</td>
			<td>Socio-Economics</td>
			<td><p>The first Earth Day</p></td>
		</tr>
	</table>
</div>

Contextual groups need their tech and their context. Supernationalists need neither, because they are [only added by hand](#contextual-groups):

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Group</th>
			<th width=140px>Tech</th>
			<th width=140px>Year</th>
			<th width=140px>Tree</th>
			<th>Why</th>
		</tr>
		<tr class="example-row">
			<td>Independence Supporters</td>
			<td>Popular Sovereignty</td>
			<td>1700</td>
			<td>Humanities</td>
			<td>Rulers answer to the ruled</td>
		</tr>
		<tr class="example-row">
			<td>Foreign Interests</td>
			<td>Chartered Companies</td>
			<td>1700</td>
			<td>Socio-Economics</td>
			<td>The East India companies</td>
		</tr>
		<tr class="example-row">
			<td>Cultural Minorities</td>
			<td>Liberalism</td>
			<td>1750</td>
			<td>Humanities</td>
			<td>Rights whatever your birth</td>
		</tr>
		<tr class="example-row">
			<td>Religious Minorities</td>
			<td>Liberalism</td>
			<td>1750</td>
			<td>Humanities</td>
			<td>Rights whatever your church</td>
		</tr>
		<tr class="example-row">
			<td>Separatists</td>
			<td>National Sovereignty</td>
			<td>1840</td>
			<td>Humanities</td>
			<td>The state belongs to a nation, not to a crown</td>
		</tr>
	</table>
</div>

**The one exception is Tribalists.** They are derived from your tribal pops. If your population is 20% tribal, 20% of your pops will remain as tribalists.

**Countries without Divine Right.** 63 of the 332 countries start without it, all of them Chiefdoms with tribal pops. They know no Socio-Economics or Humanities tech at all, so they would have no politics. Their Army Model is Tribal Levies. They use the short list for [tribes and very small countries](#tribes-and-very-small-countries) until they research it. Groups they already have from that list then stay, even if their own tech comes later.

<div>
	<table >
		<tr class="example-header">
			<th>1857 starting techs</th>
			<th width=140px>Countries</th>
			<th>Groups unlocked</th>
		</tr>
		<tr class="example-row">
			<td>None</td>
			<td>63</td>
			<td>The short list</td>
		</tr>
		<tr class="example-row">
			<td>Divine Right, some with Private Banks (1500)</td>
			<td>89</td>
			<td>4</td>
		</tr>
		<tr class="example-row">
			<td>Other techs of 1500, such as Ethiopia</td>
			<td>49</td>
			<td>5</td>
		</tr>
		<tr class="example-row">
			<td>Up to 1700</td>
			<td>28</td>
			<td>11</td>
		</tr>
		<tr class="example-row">
			<td>Up to 1750, such as Russia</td>
			<td>37</td>
			<td>15</td>
		</tr>
		<tr class="example-row">
			<td>Up to 1800, such as Brazil</td>
			<td>2</td>
			<td>17</td>
		</tr>
		<tr class="example-row">
			<td>Up to 1820, such as Austria</td>
			<td>43</td>
			<td>19</td>
		</tr>
		<tr class="example-row">
			<td>Up to 1850, such as Britain, France, Prussia and the United States</td>
			<td>21</td>
			<td>20</td>
		</tr>
	</table>
</div>

Counts leave out Tribalists and the contextual groups.

- **How it works in code:** the tech of each group is in `global.ig_tech_unlock@token:<group>`. The modifier `ig_<group>_unlocked` exists as a second way in, but nothing gives it yet. See the [plan for build step 1](#plan-for-build-step-1).
- **A group unlocked during the game** starts with no followers and grows at the normal monthly step. If a class has no unlocked group in one half of the pool, all its people follow the other half.
- **Hand-made parties:** a group that isn't unlocked is left out of its party until it is. Only Russia's parties are affected, and those are placeholders.

### Values of a group

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Value</th>
			<th>Question it answers</th>
			<th width=140px>Kept per</th>
			<th>Range</th>
		</tr>
		<tr class="example-row">
			<td>Popularity</td>
			<td>How many people follow it?</td>
			<td>Group</td>
			<td>% of people</td>
		</tr>
		<tr class="example-row">
			<td>Strength</td>
			<td>How much power does it have?</td>
			<td>Group</td>
			<td>% of power</td>
		</tr>
		<tr class="example-row">
			<td>Approval</td>
			<td>What does it think of <b>this government</b>?</td>
			<td>Group</td>
			<td>0–100, neutral 50</td>
		</tr>
		<tr class="example-row">
			<td>Amenability</td>
			<td>How willing is it to work with <b>the player</b>?</td>
			<td>Group</td>
			<td>0–100, neutral 50</td>
		</tr>
		<tr class="example-row">
			<td>Militancy</td>
			<td>Would it act outside the system?</td>
			<td>Group</td>
			<td>0–100</td>
		</tr>
		<tr class="example-row">
			<td>Consciousness</td>
			<td>How many people hold political views of their own?</td>
			<td><b>Pop class</b>, not group</td>
			<td>0–100</td>
		</tr>
		<tr class="example-row">
			<td>Attraction</td>
			<td>How appealing is it to a class right now?</td>
			<td>Worked out monthly, not saved</td>
			<td>A weight</td>
		</tr>
		<tr class="example-row">
			<td>Treasury</td>
			<td>How much money can it spend?</td>
			<td><b>Party</b> only, not group</td>
			<td>Money</td>
		</tr>
	</table>
</div>

**Why approval and amenability are separate.** Approval belongs to the government in power, so an election resets much of it. Amenability belongs to the player, so it survives elections. A group can hate the government and still work with the player.

### How the values are calculated

Percentages are written as 0–1 inside the formulas.

#### Consciousness

Kept for each pop class. It moves slowly toward a target set by literacy, schooling, speech and press laws, philosophy techs and work in towns. Peasants are lowest, and the middle and upper classes are highest. For example, lower class Consciousness can be affected by high GINI if rigidity isn't high.

#### The split of the pool

For each class:

```
ideological share   = consciousness × (1 − 0.75 × rigidity)
institutional share = 1 − ideological share
```

Consciousness is how many people *could* leave the institutions. Rigidity is how firmly the institutions hold them.

<div>
	<table >
		<tr class="example-header">
			<th width=140px></th>
			<th width=140px>Rigidity 80</th>
			<th width=140px>Rigidity 50</th>
			<th>Rigidity 15</th>
		</tr>
		<tr class="example-row">
			<td>Consciousness 10</td>
			<td>4%</td>
			<td>6%</td>
			<td>9%</td>
		</tr>
		<tr class="example-row">
			<td>Consciousness 40</td>
			<td>16%</td>
			<td>25%</td>
			<td>36%</td>
		</tr>
		<tr class="example-row">
			<td>Consciousness 70</td>
			<td>28%</td>
			<td>44%</td>
			<td>62%</td>
		</tr>
	</table>
</div>

#### Attraction

Attraction decides which group people follow within each half:

```
attraction = class appeal × (1 + modifiers) × situation × global climate      (0 until its tech is known)
group's share of a class's half = its attraction ÷ all attraction in that half
```

- *Class appeal* is a fixed table, such as Socialists appealing to the working class.
- *Situation* covers unemployment, falling wealth, war and similar pressures.
- *Global climate* is one worldwide value per ideology that events raise and lower.

#### Popularity

Popularity adds up a group's people in every class. Actual popularity closes part of the gap to that target each month:

```
monthly step = 2% + 6% × (1 − rigidity)
```

[Modifiers of popularity](#modifiers) change the target, so their effect also builds up over time.

At rigidity 80, half the gap takes about 21 months. At rigidity 10, about 9 months. Slaves are not counted until they are freed.

#### Strength

Strength is part position and part people:

```
institutional weight = Distribution of Power's weight × (0.4 + 0.8 × rigidity)      (at most 95%)
strength = institutional weight × share of institutional position
         + (1 − institutional weight) × share of voice
```

Afterwards the [modifiers](#modifiers) from laws and spirits are applied, such as those of [two laws](#strength-modifiers-from-laws), and strength is scaled back to 100% in total.

- *Institutional position* comes from the table of [institutional groups](#institutional-groups), plus Foreign Interests. Ideological groups have none.
- *Voice* is popularity weighted by who can vote. People with the vote count in full, and people without it count a quarter (the street).
- Distribution of Power sets the weight, and who has the right to vote:

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Law</th>
			<th width=140px>Weight</th>
			<th width=140px>Upper class</th>
			<th width=140px>Middle class</th>
			<th width=140px>Working class</th>
			<th>Peasants</th>
		</tr>
		<tr class="example-row">
			<td>Autocracy</td>
			<td>90%</td>
			<td>0</td>
			<td>0</td>
			<td>0</td>
			<td>0</td>
		</tr>
		<tr class="example-row">
			<td>Single-Party State</td>
			<td>80%</td>
			<td>0</td>
			<td>0</td>
			<td>0</td>
			<td>0</td>
		</tr>
		<tr class="example-row">
			<td>Oligarchy</td>
			<td>80%</td>
			<td>1</td>
			<td>0</td>
			<td>0</td>
			<td>0</td>
		</tr>
		<tr class="example-row">
			<td>Technocracy</td>
			<td>75%</td>
			<td>0.5</td>
			<td>0.5</td>
			<td>0</td>
			<td>0</td>
		</tr>
		<tr class="example-row">
			<td>Landed Voting</td>
			<td>65%</td>
			<td>1</td>
			<td>0.3</td>
			<td>0</td>
			<td>0</td>
		</tr>
		<tr class="example-row">
			<td>Wealth Voting</td>
			<td>55%</td>
			<td>1</td>
			<td>0.7</td>
			<td>0.05</td>
			<td>0</td>
		</tr>
		<tr class="example-row">
			<td>Census Voting</td>
			<td>45%</td>
			<td>1</td>
			<td>1</td>
			<td>0.4</td>
			<td>0.2</td>
		</tr>
		<tr class="example-row">
			<td>Universal Suffrage</td>
			<td>30%</td>
			<td>1</td>
			<td>1</td>
			<td>1</td>
			<td>1</td>
		</tr>
		<tr class="example-row">
			<td>Direct Democracy</td>
			<td>20%</td>
			<td>1</td>
			<td>1</td>
			<td>1</td>
			<td>1</td>
		</tr>
		<tr class="example-row">
			<td>Anarchy</td>
			<td>10%</td>
			<td>1</td>
			<td>1</td>
			<td>1</td>
			<td>1</td>
		</tr>
	</table>
</div>

Strength adds up to 100% over all groups. In the example country behind these formulas, before the law modifiers:

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Situation</th>
			<th width=140px>Rigidity</th>
			<th width=140px>Consciousness</th>
			<th width=140px>People in ideological groups</th>
			<th>Power of ideological groups</th>
		</tr>
		<tr class="example-row">
			<td>Stable autocracy</td>
			<td>75</td>
			<td>20</td>
			<td>6%</td>
			<td>1%</td>
		</tr>
		<tr class="example-row">
			<td>Autocracy in upheaval</td>
			<td>15</td>
			<td>50</td>
			<td>29%</td>
			<td>15%</td>
		</tr>
		<tr class="example-row">
			<td>Stable mass democracy</td>
			<td>75</td>
			<td>70</td>
			<td>19%</td>
			<td>14%</td>
		</tr>
	</table>
</div>

#### Approval

Approval moves toward a target made of what the group thinks of the country's current laws, its living conditions, and whether it is in the government. A change of government moves it halfway back to 50. Formula, moving up to 2 a month:

```
target = 40 + 30 × average view of the current laws + living conditions (−20 to +20) + 10 if in the government
```

The average can run from −4 to +4, and a little further with traits. Only categories the group cares about count. So it only has to be updated when a law changes. A group that is indifferent to the laws sits at 40, or 50 in the government.

The real 1857 laws give these targets, for a group outside the government with normal living conditions and no traits except the [religion traits](#traits-religion):

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Group</th>
			<th width=140px>United States</th>
			<th width=140px>Britain</th>
			<th width=140px>France</th>
			<th width=140px>Prussia</th>
			<th>Russia</th>
		</tr>
		<tr class="example-row">
			<td>Monarchists</td>
			<td>28</td>
			<td>48</td>
			<td>60</td>
			<td>63</td>
			<td>84</td>
		</tr>
		<tr class="example-row">
			<td>Landowners</td>
			<td>54</td>
			<td>59</td>
			<td>50</td>
			<td>55</td>
			<td>69</td>
		</tr>
		<tr class="example-row">
			<td>Reactionaries</td>
			<td>25</td>
			<td>40</td>
			<td>54</td>
			<td>54</td>
			<td>87</td>
		</tr>
		<tr class="example-row">
			<td>Conservatives</td>
			<td>60</td>
			<td>70</td>
			<td>65</td>
			<td>68</td>
			<td>58</td>
		</tr>
		<tr class="example-row">
			<td>Clergy</td>
			<td>47</td>
			<td>70</td>
			<td>42</td>
			<td>74</td>
			<td>78</td>
		</tr>
		<tr class="example-row">
			<td>Moralists</td>
			<td>46</td>
			<td>73</td>
			<td>60</td>
			<td>81</td>
			<td>68</td>
		</tr>
		<tr class="example-row">
			<td>Bureaucrats</td>
			<td>36</td>
			<td>39</td>
			<td>53</td>
			<td>57</td>
			<td>33</td>
		</tr>
		<tr class="example-row">
			<td>Capitalists</td>
			<td>71</td>
			<td>71</td>
			<td>58</td>
			<td>60</td>
			<td>56</td>
		</tr>
		<tr class="example-row">
			<td>Liberals</td>
			<td>71</td>
			<td>68</td>
			<td>41</td>
			<td>49</td>
			<td>17</td>
		</tr>
		<tr class="example-row">
			<td>Intelligentsia</td>
			<td>56</td>
			<td>52</td>
			<td>46</td>
			<td>50</td>
			<td>19</td>
		</tr>
		<tr class="example-row">
			<td>Laborists</td>
			<td>32</td>
			<td>28</td>
			<td>33</td>
			<td>27</td>
			<td>8</td>
		</tr>
	</table>
</div>

The first version compared averages on the axes, which put most groups between 55 and 90. Liberals had a fit of 55 with Russia's laws, and now their approval is 17.

Tested together with legitimacy, militancy and movements on seven large countries, with the [numbers behind the formulas](#numbers-behind-the-formulas) on a finished 1857 map:

- **Calm times:** none has a movement large enough to form. Austria comes closest, with workers, liberals and intellectuals.
- **After a lost war with falling wealth:** all seven have one.
- **Legitimacy** settles between 63 and 86 in calm times.

Across the 334 countries in the 1857 setup, the approval of the institutional and ideological groups runs from 0 to 87, and half of the results are below 34. Only 1.5% sit at a limit, so approval has room to move even with views of ±3 and ±4. The French Clergy is low because the state runs the schools and is separate from the Church, which a Catholic Clergy strongly dislikes.

#### Amenability

Amenability starts at 50 and is pushed by events, decisions, promises, leaders and context. It fades back by 4% of the gap each month, so half of a favour is gone after about 17 months, the time it takes to pass two or three laws. The `ig_x_amenability_modifier` modifiers move the value it fades back to.

#### Militancy

Militancy rises with low approval, low legitimacy and being shut out of power, and falls when the group gets something it wants. Strong and militant groups outside the government are what start [revolutions](#6-revolutions). It moves by up to 3 a month toward this target:

```
target = 60 − approval + (50 − legitimacy) ÷ 2 + 20 if outside the government + 20 if its party is banned
```

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Approval</th>
			<th width=140px>Legitimacy</th>
			<th width=140px>Outside the government</th>
			<th>Inside it</th>
		</tr>
		<tr class="example-row">
			<td>50</td>
			<td>70</td>
			<td>20</td>
			<td>0</td>
		</tr>
		<tr class="example-row">
			<td>30</td>
			<td>50</td>
			<td>50</td>
			<td>30</td>
		</tr>
		<tr class="example-row">
			<td>20</td>
			<td>30</td>
			<td>70</td>
			<td>50</td>
		</tr>
	</table>
</div>

### Numbers behind the formulas

These are starting values for [build step 1](#plan-for-build-step-1), to tune in playtests.

#### Class appeal

How strongly a group attracts each class. A blank means it has no followers there. Only the comparison between groups in the same half matters: with these numbers, a peasant is four times as likely to follow the Clergy as the Army.

<div>
	<table >
		<tr class="example-header">
			<th>Group</th>
			<th>Peasants</th>
			<th>Working class</th>
			<th>Middle class</th>
			<th>Upper class</th>
		</tr>
		<tr class="example-row">
			<td>Monarchists</td>
			<td>3</td>
			<td>1</td>
			<td>1</td>
			<td>3</td>
		</tr>
		<tr class="example-row">
			<td>Landowners</td>
			<td>2</td>
			<td></td>
			<td></td>
			<td>5</td>
		</tr>
		<tr class="example-row">
			<td>Clergy</td>
			<td>4</td>
			<td>2</td>
			<td>1</td>
			<td>1</td>
		</tr>
		<tr class="example-row">
			<td>Army</td>
			<td>1</td>
			<td>1</td>
			<td>1</td>
			<td>1</td>
		</tr>
		<tr class="example-row">
			<td>Navy</td>
			<td></td>
			<td>½</td>
			<td>½</td>
			<td>½</td>
		</tr>
		<tr class="example-row">
			<td>Bureaucrats</td>
			<td></td>
			<td></td>
			<td>3</td>
			<td>1</td>
		</tr>
		<tr class="example-row">
			<td>Capitalists</td>
			<td></td>
			<td></td>
			<td>1</td>
			<td>3</td>
		</tr>
		<tr class="example-row">
			<td>Laborists</td>
			<td></td>
			<td>5</td>
			<td></td>
			<td></td>
		</tr>
		<tr class="example-row">
			<td>Intelligentsia</td>
			<td></td>
			<td></td>
			<td>3</td>
			<td>1</td>
		</tr>
		<tr class="example-row">
			<td>Securocrats</td>
			<td></td>
			<td></td>
			<td>1</td>
			<td>1</td>
		</tr>
		<tr class="example-row">
			<td>Entrepreneurs</td>
			<td></td>
			<td></td>
			<td>3</td>
			<td>1</td>
		</tr>
		<tr class="example-row">
			<td>Urbanists</td>
			<td></td>
			<td>2</td>
			<td>2</td>
			<td></td>
		</tr>
		<tr class="example-row">
			<td>Ruralists</td>
			<td>4</td>
			<td></td>
			<td></td>
			<td></td>
		</tr>
		<tr class="example-row">
			<td>Foreign Interests</td>
			<td></td>
			<td></td>
			<td>1</td>
			<td>1</td>
		</tr>
		<tr class="example-row">
			<td>Moralists</td>
			<td>3</td>
			<td>2</td>
			<td>1</td>
			<td>1</td>
		</tr>
		<tr class="example-row">
			<td>Conservatives</td>
			<td>2</td>
			<td>1</td>
			<td>2</td>
			<td>4</td>
		</tr>
		<tr class="example-row">
			<td>Reactionaries</td>
			<td>1</td>
			<td></td>
			<td>1</td>
			<td>3</td>
		</tr>
		<tr class="example-row">
			<td>Liberals</td>
			<td>½</td>
			<td>1</td>
			<td>4</td>
			<td>2</td>
		</tr>
		<tr class="example-row">
			<td>Patriots</td>
			<td>2</td>
			<td>2</td>
			<td>2</td>
			<td>1</td>
		</tr>
		<tr class="example-row">
			<td>Agrarians</td>
			<td>4</td>
			<td></td>
			<td></td>
			<td></td>
		</tr>
		<tr class="example-row">
			<td>Anarchists</td>
			<td>1</td>
			<td>2</td>
			<td>½</td>
			<td></td>
		</tr>
		<tr class="example-row">
			<td>Collectivists</td>
			<td>½</td>
			<td>4</td>
			<td>1</td>
			<td></td>
		</tr>
		<tr class="example-row">
			<td>Vanguardists</td>
			<td>1</td>
			<td>3</td>
			<td>1</td>
			<td></td>
		</tr>
		<tr class="example-row">
			<td>Communists</td>
			<td>1</td>
			<td>4</td>
			<td>1</td>
			<td></td>
		</tr>
		<tr class="example-row">
			<td>Egalitarians</td>
			<td>1</td>
			<td>2</td>
			<td>3</td>
			<td></td>
		</tr>
		<tr class="example-row">
			<td>Solidarists</td>
			<td>2</td>
			<td>2</td>
			<td>1</td>
			<td></td>
		</tr>
		<tr class="example-row">
			<td>Chauvinists</td>
			<td>1</td>
			<td>2</td>
			<td>2</td>
			<td>2</td>
		</tr>
		<tr class="example-row">
			<td>Fascists</td>
			<td>1</td>
			<td>1</td>
			<td>3</td>
			<td>1</td>
		</tr>
		<tr class="example-row">
			<td>Environmentalists</td>
			<td></td>
			<td>1</td>
			<td>3</td>
			<td>1</td>
		</tr>
	</table>
</div>

- **Tribalists** have no class appeal. Every tribal pop follows them, and nobody else does.
- **Cultural and Religious Minorities** appeal to every class equally, by 20 × their share of the population. Slaves and tribal pops are taken out of that share first.
- **Separatists** work the same way, with the share of people living in states where a marginalized culture is the majority.
- **Supernationalists and Independence Supporters** have an appeal of 3 in every class.

#### Situation

Attraction is multiplied by each of these that applies:

<div>
	<table >
		<tr class="example-header">
			<th>Groups</th>
			<th>When</th>
			<th>Multiplied by</th>
		</tr>
		<tr class="example-row">
			<td>Monarchists</td>
			<td>The country is not a Monarchy or Social Monarchy</td>
			<td>0.2</td>
		</tr>
		<tr class="example-row">
			<td>Clergy</td>
			<td>State Religion</td>
			<td>1.2</td>
		</tr>
		<tr class="example-row">
			<td>Clergy</td>
			<td>Secularism, State Atheism</td>
			<td>0.8, 0.5</td>
		</tr>
		<tr class="example-row">
			<td>Laborists, Anarchists, Communists and both Socialist groups</td>
			<td>Unemployment in that class</td>
			<td>1 + 3 × unemployment, at most 2</td>
		</tr>
		<tr class="example-row">
			<td>Anarchists, Communists, Chauvinists, Fascists and both Socialist groups</td>
			<td>The class's wealth fell over the last year</td>
			<td>1.25</td>
		</tr>
		<tr class="example-row">
			<td>Army, Patriots, Chauvinists</td>
			<td>At war</td>
			<td>1.5</td>
		</tr>
		<tr class="example-row">
			<td>Reactionaries, Communists, Chauvinists, Fascists</td>
			<td>Lost a war in the last five years</td>
			<td>1.5</td>
		</tr>
		<tr class="example-row">
			<td>Monarchists</td>
			<td>Lost a war in the last five years</td>
			<td>0.7</td>
		</tr>
	</table>
</div>

*Global climate* starts at 1 for every group. Events move it between 0.5 and 2, and it closes 2% of the gap back to 1 each month.

#### Institutional position

Each institutional group gets points, at most 35. Its share of all points is its share of institutional position. "Share" means the share of the whole population, from 0 to 1.

<div>
	<table >
		<tr class="example-header">
			<th>Group</th>
			<th>Points</th>
		</tr>
		<tr class="example-row">
			<td>Landowners</td>
			<td>10 + 25 × share of peasants and slaves. × 1.15 under Estate Society, × 1.3 under Serfdom or a Caste System</td>
		</tr>
		<tr class="example-row">
			<td>Capitalists</td>
			<td>35 × share of the working and middle class, + company lobbying</td>
		</tr>
		<tr class="example-row">
			<td>Laborists</td>
			<td>25 × share of the working class × Labor Associations: Combination Acts 0.2, Guild System 0.4, Anti-Strike Laws 0.5, Corporatized Unions 0.8, Right to Associate 1, Union Protections and Factory Councils 1.5</td>
		</tr>
		<tr class="example-row">
			<td>Bureaucrats</td>
			<td>50 × percentage of people in government jobs × administrative capacity</td>
		</tr>
		<tr class="example-row">
			<td>Army</td>
			<td>10 × percentage of people who are soldiers + 10 × the army's share of government spending</td>
		</tr>
		<tr class="example-row">
			<td>Navy</td>
			<td>15 × the navy's share of government spending</td>
		</tr>
		<tr class="example-row">
			<td>Monarchists</td>
			<td>15 × legitimacy ÷ 60</td>
		</tr>
		<tr class="example-row">
			<td>Clergy</td>
			<td>State Religion 20, Freedom of Conscience 12, Separation of Church and State 6, Secularism 3, State Atheism 0. +5 with Religious Schools, +5 with Religious Law</td>
		</tr>
		<tr class="example-row">
			<td>Intelligentsia</td>
			<td>0.1 × literacy percentage</td>
		</tr>
		<tr class="example-row">
			<td>Entrepreneurs</td>
			<td>40 × share of the middle class</td>
		</tr>
		<tr class="example-row">
			<td>Urbanists</td>
			<td>10 × share of the working and middle class</td>
		</tr>
		<tr class="example-row">
			<td>Ruralists</td>
			<td>8 × share of peasants</td>
		</tr>
		<tr class="example-row">
			<td>Securocrats</td>
			<td>Police State 10, Secret Police 7, Domestic Intelligence 5, anything else 2</td>
		</tr>
		<tr class="example-row">
			<td>Tribalists</td>
			<td>30 × share of tribal pops</td>
		</tr>
		<tr class="example-row">
			<td>Foreign Interests</td>
			<td>60 × share of industry owned by foreigners, +10 with Foreign Concessions</td>
		</tr>
	</table>
</div>

They use class sizes instead of profits and rents, because those are close to zero until the 1857 map has its industry.

#### Strength modifiers from laws

Two laws raise or lower the strength of certain groups directly, in percent. They use the `ig_<group>_strength_factor` modifiers, which already exist.

- The percentages of the two laws are added together. A group with +25 and +50 has its strength × 1.75.
- The result can't go below × 0.1.
- Afterwards all groups are scaled so that strength adds up to 100% again. A bonus for one group takes a little from everyone else.
- Distribution of Power's weight and voting rights still apply first, so these modifiers only cover what those miss.

**Governance Principles:**

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Law</th>
			<th>Raises</th>
			<th>Lowers</th>
		</tr>
		<tr class="example-row">
			<td>Chiefdom</td>
			<td>Tribalists +100</td>
			<td>Bureaucrats −50, Capitalists −50, Intelligentsia −50, Monarchists −25</td>
		</tr>
		<tr class="example-row">
			<td>Monarchy</td>
			<td>Monarchists +50, Landowners +25, Army +25, Reactionaries +25</td>
			<td>Egalitarians −25</td>
		</tr>
		<tr class="example-row">
			<td>Theocracy</td>
			<td>Clergy +100, Moralists +50</td>
			<td>Intelligentsia −50, Liberals −50, Religious Minorities −50, Monarchists −25</td>
		</tr>
		<tr class="example-row">
			<td>Stratocracy</td>
			<td>Army +200, Navy +75, Securocrats +25</td>
			<td>Liberals −50, Landowners −25, Intelligentsia −25, Egalitarians −25, Monarchists −10, Clergy −10</td>
		</tr>
		<tr class="example-row">
			<td>Republic</td>
			<td>Liberals +50, Conservatives +50, Patriots +25, Egalitarians +25, Capitalists +25</td>
			<td>Monarchists −75, Clergy −25, Army −25, Reactionaries −25</td>
		</tr>
		<tr class="example-row">
			<td>Council Republic</td>
			<td>Communists +75, Vanguardists +75, Collectivists +50, Laborists +50, Bureaucrats +25</td>
			<td>Foreign Interests −75, Capitalists −75, Landowners −75, Monarchists −75, Clergy −50, Entrepreneurs −50</td>
		</tr>
		<tr class="example-row">
			<td>Corporate State</td>
			<td>Fascists +75, Solidarists +50, Bureaucrats +25, Capitalists +25, Army +25</td>
			<td>Communists −75, Liberals −50, Egalitarians −50, Collectivists −50, Laborists −25</td>
		</tr>
		<tr class="example-row">
			<td>Social Monarchy</td>
			<td>Monarchists +50, Bureaucrats +25, Solidarists +25, Laborists +25</td>
			<td>Communists −25, Anarchists −25</td>
		</tr>
		<tr class="example-row">
			<td>AI Governance</td>
			<td>Bureaucrats +50, Intelligentsia +25</td>
			<td>Monarchists −75, Army −25, Clergy −25, Landowners −25</td>
		</tr>
	</table>
</div>

**Distribution of Power:**

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Law</th>
			<th>Raises</th>
			<th>Lowers</th>
		</tr>
		<tr class="example-row">
			<td>Single-Party State</td>
			<td>Bureaucrats +50, Securocrats +50, Army +25</td>
			<td>Clergy −50, Landowners −50, Monarchists −50, Capitalists −25</td>
		</tr>
		<tr class="example-row">
			<td>Autocracy</td>
			<td>Bureaucrats +50, Securocrats +50, Monarchists +25, Army +25</td>
			<td>Ruralists −50, Laborists −50, Clergy −25, Intelligentsia −25</td>
		</tr>
		<tr class="example-row">
			<td>Oligarchy</td>
			<td>Landowners +50, Capitalists +25, Conservatives +25</td>
			<td>Ruralists −50, Laborists −50</td>
		</tr>
		<tr class="example-row">
			<td>Technocracy</td>
			<td>Bureaucrats +50, Intelligentsia +50, Entrepreneurs +25</td>
			<td>Clergy −25, Landowners −25, Monarchists −25, Ruralists −25, Laborists −25</td>
		</tr>
		<tr class="example-row">
			<td>Landed Voting</td>
			<td>Landowners +100, Conservatives +50, Capitalists +25</td>
			<td>Laborists −50, Monarchists −25, Clergy −25, Ruralists −25</td>
		</tr>
		<tr class="example-row">
			<td>Wealth Voting</td>
			<td>Capitalists +50, Landowners +25, Entrepreneurs +25, Conservatives +25, Liberals +25</td>
			<td>Laborists −50, Monarchists −25, Clergy −25, Ruralists −25</td>
		</tr>
		<tr class="example-row">
			<td>Census Voting</td>
			<td>Capitalists +25, Entrepreneurs +25, Intelligentsia +25, Liberals +25</td>
			<td>Monarchists −25, Laborists −25</td>
		</tr>
		<tr class="example-row">
			<td>Universal Suffrage</td>
			<td>Ruralists +25, Laborists +25, Urbanists +25, Egalitarians +25</td>
			<td>Monarchists −25, Army −25, Clergy −25</td>
		</tr>
		<tr class="example-row">
			<td>Direct Democracy</td>
			<td>Ruralists +50, Urbanists +50, Egalitarians +50, Laborists +25</td>
			<td>Bureaucrats −50, Securocrats −50, Monarchists −50, Army −25, Capitalists −25, Landowners −25</td>
		</tr>
		<tr class="example-row">
			<td>Anarchy</td>
			<td>Anarchists +100, Tribalists +50, Ruralists +25, Laborists +25</td>
			<td>Bureaucrats −75, Securocrats −75, Monarchists −75, Army −50, Capitalists −50, Landowners −50, Clergy −25</td>
		</tr>
	</table>
</div>

#### Consciousness target

```
target = base + 0.3 × literacy + 0.1 × schooling + speech law + 1 for each unlocked ideological group + inequality
```

- *Base:* peasants 5, working class 20, middle and upper class 35.
- *Literacy and schooling* are the percentages of that class.
- *Speech law:* Outlawed Dissent −15, Censorship −8, Socially Regulated −5, Right of Assembly +5, Protected Speech +10.
- *Inequality:* only for peasants and workers, and only below rigidity 60: 25 × (Gini − 0.4), from 0 to 10.

It moves 0.25 a month.

#### Rigidity target

```
target = 20 + 0.3 × legitimacy + 10 × administrative capacity + form of government + distribution of power + quiet years
```

- *Form of government:* Chiefdom and Theocracy +10. Monarchy, Stratocracy, Council Republic, Corporate State and AI Governance +5. Republic and Social Monarchy 0.
- *Distribution of power:* Single-Party State and Autocracy +10. Oligarchy, Technocracy and Landed Voting +5. Wealth and Census Voting 0. Universal Suffrage −5, Direct Democracy −10, Anarchy −20.
- *Quiet years:* +1 for each year since the last shock, at most 10. In 1857 every country starts with 8, counted from 1849.

It moves 0.25 a month. A shock lowers it at once and sets the quiet years back to 0: revolution or coup −20, lost war −15, default −10, banking crisis −5, a revolution in a Great Power or a neighbor −3. A law that fails lowers it by 2, but isn't a shock.

#### Living conditions

Worked out for each class, then averaged over a group's followers. The total stays between −20 and +20:

- *Wealth over the last year:* +1 for every 2% it rose, −1 for every 2% it fell, at most 10 either way.
- *Unemployment:* −1 for every 2% above 5%, at most −10.
- *Famine* up to −10, and *crowded homes* up to −5.

#### What it gives in 1857

Percentage of people / percentage of power:

<div>
	<table >
		<tr class="example-header">
			<th>Group</th>
			<th>USA</th>
			<th>Britain</th>
			<th>France</th>
			<th>Prussia</th>
			<th>Russia</th>
		</tr>
		<tr class="example-row">
			<td>Monarchists</td>
			<td>2 / 1</td>
			<td>9 / 12</td>
			<td>15 / 18</td>
			<td>15 / 16</td>
			<td>18 / 22</td>
		</tr>
		<tr class="example-row">
			<td>Landowners</td>
			<td>7 / 12</td>
			<td>3 / 18</td>
			<td>8 / 15</td>
			<td>9 / 23</td>
			<td>11 / 32</td>
		</tr>
		<tr class="example-row">
			<td>Clergy</td>
			<td>17 / 7</td>
			<td>14 / 9</td>
			<td>21 / 12</td>
			<td>22 / 10</td>
			<td>29 / 13</td>
		</tr>
		<tr class="example-row">
			<td>Army</td>
			<td>5 / 3</td>
			<td>6 / 7</td>
			<td>7 / 6</td>
			<td>7 / 10</td>
			<td>7 / 15</td>
		</tr>
		<tr class="example-row">
			<td>Navy</td>
			<td>1 / 1</td>
			<td>2 / 5</td>
			<td>1 / 2</td>
			<td>1 / 1</td>
			<td></td>
		</tr>
		<tr class="example-row">
			<td>Bureaucrats</td>
			<td>1 / 4</td>
			<td>2 / 4</td>
			<td>1 / 3</td>
			<td>1 / 6</td>
			<td>1 / 7</td>
		</tr>
		<tr class="example-row">
			<td>Capitalists</td>
			<td>1 / 5</td>
			<td>1 / 15</td>
			<td>1 / 4</td>
			<td>1 / 9</td>
			<td>0 / 3</td>
		</tr>
		<tr class="example-row">
			<td>Laborists</td>
			<td>9 / 11</td>
			<td>20 / 5</td>
			<td>10 / 9</td>
			<td>11 / 3</td>
			<td></td>
		</tr>
		<tr class="example-row">
			<td>Intelligentsia</td>
			<td>1 / 3</td>
			<td>2 / 5</td>
			<td>1 / 2</td>
			<td>1 / 3</td>
			<td>1 / 1</td>
		</tr>
		<tr class="example-row">
			<td>Entrepreneurs</td>
			<td>1 / 2</td>
			<td>2 / 3</td>
			<td>1 / 2</td>
			<td>1 / 4</td>
			<td>1 / 1</td>
		</tr>
		<tr class="example-row">
			<td>Ruralists</td>
			<td>13 / 14</td>
			<td>5 / 2</td>
			<td>16 / 16</td>
			<td>17 / 6</td>
			<td>21 / 3</td>
		</tr>
		<tr class="example-row">
			<td>Tribalists</td>
			<td>1 / 0</td>
			<td>1 / 0</td>
			<td>3 / 1</td>
			<td></td>
			<td>6 / 2</td>
		</tr>
		<tr class="example-row">
			<td>All ideological groups</td>
			<td>41 / 37</td>
			<td>35 / 14</td>
			<td>15 / 11</td>
			<td>14 / 9</td>
			<td>6 / 1</td>
		</tr>
		<tr class="example-row">
			<td>Rigidity</td>
			<td>51</td>
			<td>65</td>
			<td>56</td>
			<td>61</td>
			<td>71</td>
		</tr>
		<tr class="example-row">
			<td>Consciousness, from peasants to upper class</td>
			<td>54, 79, 87, 87</td>
			<td>40, 73, 88, 88</td>
			<td>13, 40, 66, 58</td>
			<td>13, 40, 66, 58</td>
			<td>9, 36, 63, 53</td>
		</tr>
	</table>
</div>

These use the real laws, techs, literacy, armies and budgets, with estimated classes for a finished map (Britain 62% working class, France 26%, Prussia 27%, Russia 7%, and the United States 30% of its free population). The map in the game today has almost no industry yet, so Britain is 93% peasants there and has almost no Laborists. Its landowners are far too strong until M14 is done, with about 40% of the power.

### Views on laws

Each interest group has its own view of specific laws, much as in Victoria 3. A view runs from −4 to +4:

<div>
	<table >
		<tr class="example-header">
			<th width=140px>View</th>
			<th>Meaning</th>
		</tr>
		<tr class="example-row">
			<td>+4</td>
			<td>Loves</td>
		</tr>
		<tr class="example-row">
			<td>+3</td>
			<td>Very strongly likes</td>
		</tr>
		<tr class="example-row">
			<td>+2</td>
			<td>Strongly likes</td>
		</tr>
		<tr class="example-row">
			<td>+1</td>
			<td>Likes</td>
		</tr>
		<tr class="example-row">
			<td>0</td>
			<td>Neutral</td>
		</tr>
		<tr class="example-row">
			<td>−1</td>
			<td>Dislikes</td>
		</tr>
		<tr class="example-row">
			<td>−2</td>
			<td>Strongly dislikes</td>
		</tr>
		<tr class="example-row">
			<td>−3</td>
			<td>Very strongly dislikes</td>
		</tr>
		<tr class="example-row">
			<td>−4</td>
			<td>Hates</td>
		</tr>
	</table>
</div>

- **Most groups care about only part of the law list.** A category a group has no view on doesn't move it at all: it abstains, whatever the law. The Navy cares about 14 of the 54 categories, Landowners about 32, and nobody more than 39.
- **The base views are the same in every country.** Traits, leaders and events make groups differ, and techs and events add traits over time.
- **Traits can add views where a group had none.** Landowners have no view on slavery, for example. Those in slave-owning countries get it from the Slaver trait, so British landowners don't fight for it.

**What we took from Victoria 3.** Its eight interest groups each have views on 6 to 18 of the game's 26 law groups, on a five-step scale. Ours has nine steps. Its groups get their views from small shared ideologies. Here the base views belong to the group itself, and traits do the job of ideologies.

The full tables are in [Appendix A](#appendix-a-views-of-each-group).

### Traits

Traits make groups differ between countries, and change them over time. A trait adds its own views on specific laws, on the same scale from −4 to +4.

- A trait can cover one category or several, including ones the group had no view on.
- There is no limit on how many traits a group can have, but they are meant to be used sparingly.
- A group gets traits from the country's 1857 setup, techs, events and leaders. A leader's trait leaves with the leader.
- A group can't have two opposite traits. Gaining one removes the other.

**How traits work.** A trait's view is added to the group's own view of the same law. Each point is then worth 30, as shown in [What a group thinks of a law change](#what-a-group-thinks-of-a-law-change).

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Group and trait</th>
			<th>Change</th>
			<th width=140px>Without</th>
			<th>With</th>
		</tr>
		<tr class="example-row">
			<td>Capitalists, Abolitionist</td>
			<td>Legacy Slavery to Slavery Banned</td>
			<td>0 (abstains)</td>
			<td>+100 (supports)</td>
		</tr>
		<tr class="example-row">
			<td>Laborists, Free Trade</td>
			<td>Protectionism to Free Trade</td>
			<td>−90 (rejects)</td>
			<td>+100 (supports)</td>
		</tr>
		<tr class="example-row">
			<td>Capitalists, Protectionist</td>
			<td>Protectionism to Free Trade</td>
			<td>+30 (supports)</td>
			<td>−100 (rejects)</td>
		</tr>
		<tr class="example-row">
			<td>Liberals, Democratic</td>
			<td>Census Voting to Universal Suffrage</td>
			<td>−30 (rejects)</td>
			<td>+90 (supports)</td>
		</tr>
		<tr class="example-row">
			<td>Conservatives, Democratic</td>
			<td>Universal Suffrage to Census Voting</td>
			<td>+60 (supports)</td>
			<td>−60 (rejects)</td>
		</tr>
		<tr class="example-row">
			<td>Laborists, Devout</td>
			<td>Public Schools to Religious Schools</td>
			<td>−30 (rejects)</td>
			<td>+60 (supports)</td>
		</tr>
	</table>
</div>

- **3 or 4 points:** what the trait is mainly about.
- **1 or 2 points:** a side subject, or a law it only mildly cares about.

The range is twice as wide as a group's own views, so a trait has the last word on its main subject. Checked for every trait and all 35 groups: when the two disagree about the best and the worst law there, the trait wins 843 times out of 851 and never loses. The religion traits win all 49 times for the Clergy and Moralists. On side subjects a strong view of the group can still cancel it out.

Positions stop at ±100, so any gap of more than 3 points already counts in full. The finer steps matter most between similar laws, and when a group's own view pulls the other way.

The full list is in [Appendix B](#appendix-b-trait-list). It includes two traits that make all of a group's own views weaker or stronger.

#### Example starting traits

The countries tested first, plus a few others. Every Clergy and Moralists group also starts with its [religion trait](#traits-religion).

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Country</th>
			<th width=200px>Group</th>
			<th>Traits</th>
			<th>Why</th>
		</tr>
		<tr class="example-row">
			<td>United States</td>
			<td>Landowners</td>
			<td>Slaver, Free Trade, Federalist, Republican</td>
			<td>Southern planters</td>
		</tr>
		<tr class="example-row">
			<td>United States</td>
			<td>Reactionaries</td>
			<td>Slaver, Segregationist, Republican</td>
			<td>The fire-eaters, who would rather leave the Union</td>
		</tr>
		<tr class="example-row">
			<td>United States</td>
			<td>Conservatives</td>
			<td>Republican, Constitutionalist</td>
			<td>The old Whigs</td>
		</tr>
		<tr class="example-row">
			<td>United States</td>
			<td>Clergy</td>
			<td>Free Church, Republican</td>
			<td>No state church</td>
		</tr>
		<tr class="example-row">
			<td>United States</td>
			<td>Moralists</td>
			<td>Public Schooling</td>
			<td>Horace Mann's common schools. Their religion trait already covers temperance and abolition</td>
		</tr>
		<tr class="example-row">
			<td>United States</td>
			<td>Liberals</td>
			<td>Abolitionist, Republican</td>
			<td>The new Republican Party</td>
		</tr>
		<tr class="example-row">
			<td>United States</td>
			<td>Intelligentsia</td>
			<td>Abolitionist, Public Schooling</td>
			<td>Emerson and the writers of New England</td>
		</tr>
		<tr class="example-row">
			<td>United States</td>
			<td>Ruralists</td>
			<td>Abolitionist, Land Reformer, Citizen Militia</td>
			<td>Free Soil farmers, who want homesteads and keep their rifles</td>
		</tr>
		<tr class="example-row">
			<td>United States</td>
			<td>Agrarians</td>
			<td>Land Reformer</td>
			<td>Free land in the West</td>
		</tr>
		<tr class="example-row">
			<td>United States</td>
			<td>Urbanists</td>
			<td>Abolitionist</td>
			<td>Appear in the 1860s, with their tech</td>
		</tr>
		<tr class="example-row">
			<td>United States</td>
			<td>Laborists</td>
			<td>Nativist</td>
			<td>Craft unions against cheap immigrant labor</td>
		</tr>
		<tr class="example-row">
			<td>United States</td>
			<td>Patriots</td>
			<td>Nativist, Republican</td>
			<td>The Know Nothings</td>
		</tr>
		<tr class="example-row">
			<td>United States</td>
			<td>Capitalists</td>
			<td>Protectionist, Open Door</td>
			<td>Northern industry wants tariffs and workers</td>
		</tr>
		<tr class="example-row">
			<td>United States</td>
			<td>Entrepreneurs</td>
			<td>Light Industry Lobby, Open Door</td>
			<td>The mills of New England</td>
		</tr>
		<tr class="example-row">
			<td>United States</td>
			<td>Bureaucrats</td>
			<td>Machine Politics</td>
			<td>The spoils system</td>
		</tr>
		<tr class="example-row">
			<td>United States</td>
			<td>Army</td>
			<td>Land Power</td>
			<td>A small regular army and coastal forts</td>
		</tr>
		<tr class="example-row">
			<td>Confederacy</td>
			<td>Moralists</td>
			<td>Slaver</td>
			<td></td>
		</tr>
		<tr class="example-row">
			<td>Britain</td>
			<td>Landowners, Conservatives, Monarchists</td>
			<td>Constitutionalist</td>
			<td>Parliament has ruled since 1689</td>
		</tr>
		<tr class="example-row">
			<td>Britain</td>
			<td>Monarchists</td>
			<td>Free Trade</td>
			<td>Victoria and Albert backed Peel's repeal of the Corn Laws</td>
		</tr>
		<tr class="example-row">
			<td>Britain</td>
			<td>Capitalists</td>
			<td>Free Trade, Hard Money</td>
			<td>The Manchester School and the gold standard</td>
		</tr>
		<tr class="example-row">
			<td>Britain</td>
			<td>Liberals</td>
			<td>Free Trade, Laissez-Faire</td>
			<td>Gladstone's budgets</td>
		</tr>
		<tr class="example-row">
			<td>Britain</td>
			<td>Laborists</td>
			<td>Free Trade, Factory Reformer</td>
			<td>Cheap bread and the Ten Hours movement</td>
		</tr>
		<tr class="example-row">
			<td>Britain</td>
			<td>Moralists</td>
			<td>Factory Reformer</td>
			<td>Lord Shaftesbury's Factory Acts</td>
		</tr>
		<tr class="example-row">
			<td>Britain</td>
			<td>Navy</td>
			<td>Blue Water, Colonialist</td>
			<td></td>
		</tr>
		<tr class="example-row">
			<td>France</td>
			<td>Liberals</td>
			<td>Republican, Anti-Clerical</td>
			<td></td>
		</tr>
		<tr class="example-row">
			<td>Prussia</td>
			<td>Landowners</td>
			<td>Royalist, Free Trade</td>
			<td>Junkers, who export grain</td>
		</tr>
		<tr class="example-row">
			<td>Prussia</td>
			<td>Monarchists</td>
			<td>Militarist</td>
			<td>The army reform of 1859</td>
		</tr>
		<tr class="example-row">
			<td>Prussia</td>
			<td>Reactionaries</td>
			<td>Absolutist</td>
			<td>They never accepted the constitution of 1850</td>
		</tr>
		<tr class="example-row">
			<td>Prussia</td>
			<td>Army</td>
			<td>Royalist, Land Power</td>
			<td>Sworn to the king, not the constitution</td>
		</tr>
		<tr class="example-row">
			<td>Prussia</td>
			<td>Bureaucrats</td>
			<td>Public Schooling</td>
			<td>State schools since the 18th century</td>
		</tr>
		<tr class="example-row">
			<td>Prussia</td>
			<td>Capitalists</td>
			<td>Heavy Industry Lobby</td>
			<td>The Ruhr and Silesia</td>
		</tr>
		<tr class="example-row">
			<td>Prussia</td>
			<td>Liberals</td>
			<td>Nationalist, Constitutionalist</td>
			<td>The heirs of 1848</td>
		</tr>
		<tr class="example-row">
			<td>Russia</td>
			<td>Monarchists, Reactionaries</td>
			<td>Absolutist</td>
			<td>The Tsar shares power with nobody</td>
		</tr>
		<tr class="example-row">
			<td>Russia</td>
			<td>Landowners</td>
			<td>Royalist, Free Trade</td>
			<td>Grain exporters</td>
		</tr>
		<tr class="example-row">
			<td>Russia</td>
			<td>Army</td>
			<td>Land Power, Colonialist</td>
			<td>The Caucasus and Central Asia</td>
		</tr>
		<tr class="example-row">
			<td>Russia</td>
			<td>Bureaucrats</td>
			<td>Land Reformer</td>
			<td>They drafted the end of serfdom in 1861</td>
		</tr>
		<tr class="example-row">
			<td>Russia</td>
			<td>Liberals, Intelligentsia</td>
			<td>Land Reformer</td>
			<td></td>
		</tr>
		<tr class="example-row">
			<td>Brazil</td>
			<td>Landowners</td>
			<td>Slaver</td>
			<td></td>
		</tr>
	</table>
</div>

## 3. Parties

Parties are dynamic collections of interest groups that have agreed to vote together.

### Values of a party

<div>
	<table >
		<tr class="define-header">
			<th width=140px>Value</th>
			<th width=140px>Variable</th>
			<th width=140px>Variable Type</th>
			<th>Additional Notes</th>
		</tr>
		<tr class="define-row">
			<td>Party</td>
			<td><i>&lt;party_object&gt;</i></td>
			<td>&lt;party_token&gt;</td>
			<td><p>Token that represents the party. It is stored in the <i>parties_array</i> of each country and all relevant information of individual parties are stored as targeted variables at their respective party token.</p><p></p></td>
		</tr>
		<tr class="define-row">
			<td>Party Name</td>
			<td>name_override</td>
			<td>&lt;party_token&gt;</td>
			<td><p><i>(Optional)</i> Token that can override a party's name, if not the same as your party token's default name. This can be used to represent parties that have changed their name throughout the timeline without reassigning the variables.</p><p></p></td>
		</tr>
		<tr class="define-row">
			<td>Party Color</td>
			<td>color</td>
			<td>&lt;color_token&gt;</td>
			<td><p>Token that represents a party's color identifier within national politics. This will be used in lists, labels and charts. It is not recommended that you have two parties with the same color.</p><p></p></td>
		</tr>
		<tr class="define-row">
			<td>Party Type</td>
			<td>type</td>
			<td>&lt;pr_token&gt;</td>
			<td><p>Token that represents a party's "type." This is used to determine which interest groups would be willing to align with the party, based on existing interest group membership.</p><p></p></td>
		</tr>
		<tr class="define-row">
			<td>Party Leader</td>
			<td>leader</td>
			<td>&lt;character_token&gt;</td>
			<td><p>Character that represents the leader of the party. This character comes from the party's <a href="#who-leads-a-party">leading group</a> and will become your head of state, if the party comes to power within the legislature (dependent on government type).</p><p></p></td>
		</tr>
		<tr class="define-row">
			<td>Marginalized</td>
			<td>marginalized</td>
			<td>&lt;boolean&gt;</td>
			<td><p>Represents whether the party is considered 'marginalized' in national politics. Marginalized Parties cannot join either the ruling coalition, nor the oppositional coalition. It depends on the country's politics, not on the party's size. See <a href="#marginalized-groups">Marginalized groups</a>.</p><p></p></td>
		</tr>
		<tr class="define-row">
			<td>Interest Groups</td>
			<td>interest_groups</td>
			<td>array of &lt;ig_token(s)&gt;</td>
			<td><p>Array that represents the group of Interest Groups that will vote together per Party Interests.</p><p></p></td>
		</tr>
		<tr class="define-row">
			<td>Rivals</td>
			<td>rivals</td>
			<td>array of &lt;party_token(s)&gt;</td>
			<td><p><i>(Optional)</i> Parties that this one never shares a government with, however well they fit. See <a href="#rival-parties">Rival parties</a>.</p><p></p></td>
		</tr>
		<tr class="define-row">
			<td>Treasury</td>
			<td>treasury</td>
			<td>&lt;float&gt;</td>
			<td><p>How much money the party has stockpiled.</p><p></p></td>
		</tr>
		<tr class="define-row">
			<td>Popularity</td>
			<td>popularity</td>
			<td>&lt;float&gt;</td>
			<td><p>How many relevant voters are considered members of this party.</p><p></p></td>
		</tr>
		<tr class="define-row">
			<td>Strength</td>
			<td>strength</td>
			<td>&lt;float&gt;</td>
			<td><p>How much power this party has outside the ballot box: the summed Strength of its interest groups. It changes monthly. It is what counts when there is no elected legislature.</p><p></p></td>
		</tr>
		<tr class="define-row">
			<td>Seats</td>
			<td>seats</td>
			<td>&lt;float&gt;</td>
			<td><p>The party's share of the legislature. Set by elections and fixed until the next one. It is what counts when an elected legislature votes on a law.</p><p></p></td>
		</tr>
	</table>
</div>

### Default parties

This is the list of parties that may appear in a country's legislature if no custom parties have been defined, and their default values.

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Party</th>
			<th width=140px>Token</th>
			<th width=140px>Type</th>
			<th width=140px>Color</th>
			<th width=240px>Root Interest Group(s)</th>
			<th>Additional Notes</th>
		</tr>
		<tr class="example-row">
			<td>Communist Party</td>
			<td>party_communist_party</td>
			<td>Ideological</td>
			<td>Red</td>
			<td>Communists, Vanguardists</td>
			<td><p></p></td>
		</tr>
		<tr class="example-row">
			<td>Socialist Party</td>
			<td>party_socialist_party</td>
			<td>Ideological</td>
			<td>Light Red</td>
			<td>Collectivists, Laborists</td>
			<td><p></p></td>
		</tr>
		<tr class="example-row">
			<td>Liberal Party</td>
			<td>party_liberal_party</td>
			<td>Ideological</td>
			<td>Yellow</td>
			<td>Liberals, Egalitarians, Entrepreneurs</td>
			<td><p></p></td>
		</tr>
		<tr class="example-row">
			<td>Conservative Party</td>
			<td>party_conservative_party</td>
			<td>Ideological</td>
			<td>Light Blue</td>
			<td>Conservatives, Capitalists</td>
			<td><p></p></td>
		</tr>
		<tr class="example-row">
			<td>Fascist Party</td>
			<td>party_fascist_party</td>
			<td>Ideological</td>
			<td>Brown</td>
			<td>Leader, Fascists</td>
			<td><p></p></td>
		</tr>
		<tr class="example-row">
			<td>National Party</td>
			<td>party_national_party</td>
			<td>Ideological</td>
			<td>Black</td>
			<td>Chauvinists, Patriots</td>
			<td><p></p></td>
		</tr>
		<tr class="example-row">
			<td>Reactionary Party</td>
			<td>party_reactionary_party</td>
			<td>Institutional</td>
			<td>Black</td>
			<td>Reactionaries, Landowners</td>
			<td><p></p></td>
		</tr>
		<tr class="example-row">
			<td>Monarchist Party</td>
			<td>party_monarchist_party</td>
			<td>Institutional</td>
			<td>Purple</td>
			<td>Monarchists</td>
			<td><p></p></td>
		</tr>
		<tr class="example-row">
			<td>Fundamentalist Party</td>
			<td>party_fundamentalist_party</td>
			<td>Institutional</td>
			<td>Beige</td>
			<td>Clergy, Moralists</td>
			<td><p></p></td>
		</tr>
		<tr class="example-row">
			<td>Military Junta</td>
			<td>party_stratocratic_party</td>
			<td>Institutional</td>
			<td>Gray</td>
			<td>Army, Navy, Securocrats</td>
			<td><p></p></td>
		</tr>
		<tr class="example-row">
			<td>Agrarian Party</td>
			<td>party_agrarian_party</td>
			<td>Ideological</td>
			<td>Light Green</td>
			<td>Agrarians</td>
			<td><p></p></td>
		</tr>
		<tr class="example-row">
			<td>Anarchist Party</td>
			<td>party_anarchist_party</td>
			<td>Ideological</td>
			<td>Dark Red</td>
			<td>Anarchists</td>
			<td><p></p></td>
		</tr>
		<tr class="example-row">
			<td>Tribal Council</td>
			<td>party_tribal_council</td>
			<td>Institutional</td>
			<td>Dark Green</td>
			<td>Tribalists</td>
			<td><p>Only takes other groups <a href="#joining-and-leaving">where tribal people are the majority</a></p></td>
		</tr>
		<tr class="example-row">
			<td>Independence Party</td>
			<td>party_independence_party</td>
			<td>Single Issue</td>
			<td>Blue</td>
			<td>Independence Supporters</td>
			<td><p></p></td>
		</tr>
		<tr class="example-row">
			<td>Green Party</td>
			<td>party_green_party</td>
			<td>Ideological</td>
			<td>Green</td>
			<td>Environmentalists</td>
			<td><p></p></td>
		</tr>
		<tr class="example-row">
			<td>Christian Social Party</td>
			<td>party_christian_social_party</td>
			<td>Ideological</td>
			<td>Orange</td>
			<td>Solidarists</td>
			<td><p></p></td>
		</tr>
	</table>
</div>

### How groups choose a party

**One group, one party.** A group belongs to one party at a time. It is an abstraction, but it keeps the system simple to read. All the hand-made parties already work this way: none of the 18 countries that have them splits a group between two parties.

#### Fit

Fit says how well two groups get along, from 0 to 100:

```
fit = 50 + 50 × how alike their views are      (from −1, opposite, to +1, the same)
```

- Laws they both like or both dislike raise it. Laws that one likes and the other dislikes lower it. Only categories both care about count, and strong views count more.
- Two groups that share fewer than 6 categories are pulled toward 50, because there is too little to compare.
- A group's fit with a party is its average fit with the party's groups, weighted by their popularity.
- A party has views of its own: the average of its groups' views, weighted by their strength. No view counts as 0. The fit between two parties compares these averages, so two groups that could never share a party can still share a government, when the other groups in their parties bridge the gap.
- Each trait two groups share adds 10, and each pair of opposite traits takes away 10.

<div>
	<table >
		<tr class="example-header">
			<th>Pair</th>
			<th width=140px>Fit</th>
			<th width=140px>Pair</th>
			<th>Fit</th>
		</tr>
		<tr class="example-row">
			<td>Monarchists and Reactionaries</td>
			<td>90</td>
			<td>Liberals and Conservatives</td>
			<td>70</td>
		</tr>
		<tr class="example-row">
			<td>Conservatives and Capitalists</td>
			<td>86</td>
			<td>Clergy and Liberals</td>
			<td>49</td>
		</tr>
		<tr class="example-row">
			<td>Laborists and Collectivists</td>
			<td>91</td>
			<td>Landowners and Laborists</td>
			<td>22</td>
		</tr>
		<tr class="example-row">
			<td>Liberals and Entrepreneurs</td>
			<td>90</td>
			<td>Monarchists and Liberals</td>
			<td>33</td>
		</tr>
		<tr class="example-row">
			<td>Army and Securocrats</td>
			<td>85</td>
			<td>Reactionaries and Egalitarians</td>
			<td>13</td>
		</tr>
	</table>
</div>

**Fit of every pair.** This is without traits, and the numbers are rounded down. Blue pairs have 60 or more, enough to share a party. That is 250 of the 595 pairs. The groups are ordered so that similar ones sit together, which gives four blocs: nationalists and military, tradition, left with rural and minority groups, and business with liberals.

<div class="tablecontainer">
	<table class="fit-chart">
		<tr class="example-header">
			<th></th>
			<th><span>Vanguardists</span></th>
			<th><span>Patriots</span></th>
			<th><span>Chauvinists</span></th>
			<th><span>Supernationalists</span></th>
			<th><span>Fascists</span></th>
			<th><span>Securocrats</span></th>
			<th><span>Bureaucrats</span></th>
			<th><span>Army</span></th>
			<th><span>Navy</span></th>
			<th class=fit-gap><span>Conservatives</span></th>
			<th><span>Landowners</span></th>
			<th><span>Reactionaries</span></th>
			<th><span>Monarchists</span></th>
			<th><span>Moralists</span></th>
			<th><span>Clergy</span></th>
			<th class=fit-gap><span>Tribalists</span></th>
			<th><span>Ruralists</span></th>
			<th><span>Agrarians</span></th>
			<th><span>Solidarists</span></th>
			<th><span>Urbanists</span></th>
			<th><span>Intelligentsia</span></th>
			<th><span>Laborists</span></th>
			<th><span>Collectivists</span></th>
			<th><span>Egalitarians</span></th>
			<th><span>Communists</span></th>
			<th><span>Environmentalists</span></th>
			<th><span>Anarchists</span></th>
			<th><span>Separatists</span></th>
			<th><span>Independence Supporters</span></th>
			<th><span>Cultural Minorities</span></th>
			<th><span>Religious Minorities</span></th>
			<th class=fit-gap><span>Liberals</span></th>
			<th><span>Entrepreneurs</span></th>
			<th><span>Capitalists</span></th>
			<th><span>Foreign Interests</span></th>
		</tr>
		<tr>
			<th>Vanguardists</th>
			<td class="fit-self"></td><td class="fit-0">57</td><td class="fit-0">54</td><td class="fit-a1">60</td><td class="fit-a2">73</td><td class="fit-a2">76</td><td class="fit-a1">63</td><td class="fit-a1">67</td><td class="fit-0">52</td><td class="fit-d1 fit-gap">33</td><td class="fit-d2">26</td><td class="fit-d1">42</td><td class="fit-0">49</td><td class="fit-0">46</td><td class="fit-d1">36</td><td class="fit-d1 fit-gap">40</td><td class="fit-d1">44</td><td class="fit-0">56</td><td class="fit-0">54</td><td class="fit-0">59</td><td class="fit-0">58</td><td class="fit-a1">68</td><td class="fit-a2">71</td><td class="fit-a1">62</td><td class="fit-a3">84</td><td class="fit-0">50</td><td class="fit-0">59</td><td class="fit-d1">42</td><td class="fit-d1">39</td><td class="fit-a1">60</td><td class="fit-d1">40</td><td class="fit-d1 fit-gap">42</td><td class="fit-d1">42</td><td class="fit-d1">32</td><td class="fit-d2">29</td>
		</tr>
		<tr>
			<th>Patriots</th>
			<td class="fit-0">57</td><td class="fit-self"></td><td class="fit-a3">91</td><td class="fit-a3">85</td><td class="fit-a3">81</td><td class="fit-a2">76</td><td class="fit-a2">72</td><td class="fit-a3">83</td><td class="fit-a2">79</td><td class="fit-a3 fit-gap">82</td><td class="fit-0">56</td><td class="fit-a2">76</td><td class="fit-a2">72</td><td class="fit-a1">67</td><td class="fit-a1">62</td><td class="fit-d1 fit-gap">43</td><td class="fit-0">56</td><td class="fit-0">47</td><td class="fit-a1">62</td><td class="fit-d1">33</td><td class="fit-d1">40</td><td class="fit-0">54</td><td class="fit-d1">36</td><td class="fit-d1">30</td><td class="fit-d1">38</td><td class="fit-d3">11</td><td class="fit-d2">23</td><td class="fit-d2">21</td><td class="fit-d1">31</td><td class="fit-d3">17</td><td class="fit-d1">33</td><td class="fit-d1 fit-gap">42</td><td class="fit-0">45</td><td class="fit-0">45</td><td class="fit-d2">21</td>
		</tr>
		<tr>
			<th>Chauvinists</th>
			<td class="fit-0">54</td><td class="fit-a3">91</td><td class="fit-self"></td><td class="fit-a3">87</td><td class="fit-a3">89</td><td class="fit-a3">83</td><td class="fit-a1">66</td><td class="fit-a3">83</td><td class="fit-a2">73</td><td class="fit-a2 fit-gap">74</td><td class="fit-0">59</td><td class="fit-a3">80</td><td class="fit-a2">71</td><td class="fit-a1">67</td><td class="fit-a1">63</td><td class="fit-d1 fit-gap">42</td><td class="fit-0">52</td><td class="fit-d1">37</td><td class="fit-0">50</td><td class="fit-d1">30</td><td class="fit-d1">30</td><td class="fit-0">48</td><td class="fit-d2">24</td><td class="fit-d2">21</td><td class="fit-d1">32</td><td class="fit-d3">7</td><td class="fit-d2">20</td><td class="fit-d3">16</td><td class="fit-d1">30</td><td class="fit-d3">13</td><td class="fit-d2">26</td><td class="fit-d1 fit-gap">30</td><td class="fit-d1">37</td><td class="fit-0">45</td><td class="fit-d2">21</td>
		</tr>
		<tr>
			<th>Supernationalists</th>
			<td class="fit-a1">60</td><td class="fit-a3">85</td><td class="fit-a3">87</td><td class="fit-self"></td><td class="fit-a3">84</td><td class="fit-a2">78</td><td class="fit-0">53</td><td class="fit-a2">79</td><td class="fit-a1">65</td><td class="fit-a2 fit-gap">71</td><td class="fit-0">55</td><td class="fit-a2">73</td><td class="fit-a2">76</td><td class="fit-0">45</td><td class="fit-d1">44</td><td class="fit-d1 fit-gap">42</td><td class="fit-d1">34</td><td class="fit-d1">41</td><td class="fit-d1">41</td><td class="fit-d1">40</td><td class="fit-d1">39</td><td class="fit-d1">43</td><td class="fit-d1">34</td><td class="fit-d1">32</td><td class="fit-d1">42</td><td class="fit-d1">35</td><td class="fit-d2">20</td><td class="fit-d1">35</td><td class="fit-0">50</td><td class="fit-d1">37</td><td class="fit-d1">44</td><td class="fit-0 fit-gap">46</td><td class="fit-0">50</td><td class="fit-0">56</td><td class="fit-d1">36</td>
		</tr>
		<tr>
			<th>Fascists</th>
			<td class="fit-a2">73</td><td class="fit-a3">81</td><td class="fit-a3">89</td><td class="fit-a3">84</td><td class="fit-self"></td><td class="fit-a3">88</td><td class="fit-a1">63</td><td class="fit-a3">82</td><td class="fit-a1">68</td><td class="fit-0 fit-gap">49</td><td class="fit-0">47</td><td class="fit-a1">68</td><td class="fit-a1">65</td><td class="fit-0">50</td><td class="fit-d1">43</td><td class="fit-d1 fit-gap">36</td><td class="fit-d1">40</td><td class="fit-d1">39</td><td class="fit-d1">40</td><td class="fit-d1">39</td><td class="fit-d2">29</td><td class="fit-0">46</td><td class="fit-d1">38</td><td class="fit-d2">27</td><td class="fit-0">49</td><td class="fit-d2">23</td><td class="fit-d2">27</td><td class="fit-d3">15</td><td class="fit-d3">14</td><td class="fit-d3">14</td><td class="fit-d3">16</td><td class="fit-d2 fit-gap">25</td><td class="fit-d1">36</td><td class="fit-d1">41</td><td class="fit-d2">28</td>
		</tr>
		<tr>
			<th>Securocrats</th>
			<td class="fit-a2">76</td><td class="fit-a2">76</td><td class="fit-a3">83</td><td class="fit-a2">78</td><td class="fit-a3">88</td><td class="fit-self"></td><td class="fit-a2">70</td><td class="fit-a3">85</td><td class="fit-a3">80</td><td class="fit-a1 fit-gap">62</td><td class="fit-0">53</td><td class="fit-a2">77</td><td class="fit-a2">74</td><td class="fit-a1">67</td><td class="fit-0">53</td><td class="fit-d2 fit-gap">25</td><td class="fit-d1">36</td><td class="fit-d2">27</td><td class="fit-d1">41</td><td class="fit-d1">40</td><td class="fit-d1">32</td><td class="fit-d2">24</td><td class="fit-d2">25</td><td class="fit-d2">20</td><td class="fit-d1">37</td><td class="fit-d1">40</td><td class="fit-d3">13</td><td class="fit-d3">5</td><td class="fit-d3">7</td><td class="fit-d3">9</td><td class="fit-d3">16</td><td class="fit-d2 fit-gap">28</td><td class="fit-d1">41</td><td class="fit-0">56</td><td class="fit-0">48</td>
		</tr>
		<tr>
			<th>Bureaucrats</th>
			<td class="fit-a1">63</td><td class="fit-a2">72</td><td class="fit-a1">66</td><td class="fit-0">53</td><td class="fit-a1">63</td><td class="fit-a2">70</td><td class="fit-self"></td><td class="fit-a2">75</td><td class="fit-a1">69</td><td class="fit-a1 fit-gap">60</td><td class="fit-d1">37</td><td class="fit-d1">37</td><td class="fit-0">56</td><td class="fit-a1">60</td><td class="fit-0">54</td><td class="fit-d2 fit-gap">25</td><td class="fit-0">53</td><td class="fit-a1">60</td><td class="fit-a2">78</td><td class="fit-a3">80</td><td class="fit-a2">77</td><td class="fit-a2">73</td><td class="fit-a2">72</td><td class="fit-a1">67</td><td class="fit-0">59</td><td class="fit-a2">73</td><td class="fit-d1">41</td><td class="fit-d2">27</td><td class="fit-d1">40</td><td class="fit-d1">41</td><td class="fit-0">45</td><td class="fit-a1 fit-gap">63</td><td class="fit-0">52</td><td class="fit-d1">44</td><td class="fit-d1">39</td>
		</tr>
		<tr>
			<th>Army</th>
			<td class="fit-a1">67</td><td class="fit-a3">83</td><td class="fit-a3">83</td><td class="fit-a2">79</td><td class="fit-a3">82</td><td class="fit-a3">85</td><td class="fit-a2">75</td><td class="fit-self"></td><td class="fit-a3">92</td><td class="fit-a1 fit-gap">69</td><td class="fit-0">57</td><td class="fit-a2">79</td><td class="fit-a2">76</td><td class="fit-a1">64</td><td class="fit-a1">61</td><td class="fit-d1 fit-gap">30</td><td class="fit-d1">32</td><td class="fit-d1">43</td><td class="fit-a1">60</td><td class="fit-0">48</td><td class="fit-d1">40</td><td class="fit-0">50</td><td class="fit-d1">41</td><td class="fit-d1">30</td><td class="fit-d1">42</td><td class="fit-d3">17</td><td class="fit-d2">20</td><td class="fit-d3">10</td><td class="fit-d2">24</td><td class="fit-d2">21</td><td class="fit-d1">36</td><td class="fit-d1 fit-gap">36</td><td class="fit-d1">41</td><td class="fit-0">46</td><td class="fit-d1">40</td>
		</tr>
		<tr>
			<th>Navy</th>
			<td class="fit-0">52</td><td class="fit-a2">79</td><td class="fit-a2">73</td><td class="fit-a1">65</td><td class="fit-a1">68</td><td class="fit-a3">80</td><td class="fit-a1">69</td><td class="fit-a3">92</td><td class="fit-self"></td><td class="fit-a1 fit-gap">63</td><td class="fit-0">47</td><td class="fit-a1">64</td><td class="fit-a2">71</td><td class="fit-0">50</td><td class="fit-0">45</td><td class="fit-d2 fit-gap">24</td><td class="fit-d2">22</td><td class="fit-d1">36</td><td class="fit-0">53</td><td class="fit-a1">65</td><td class="fit-0">47</td><td class="fit-a1">60</td><td class="fit-0">48</td><td class="fit-d1">42</td><td class="fit-d1">38</td><td class="fit-d2">28</td><td class="fit-d2">22</td><td class="fit-d1">33</td><td class="fit-d1">36</td><td class="fit-d1">42</td><td class="fit-0">50</td><td class="fit-0 fit-gap">47</td><td class="fit-0">53</td><td class="fit-0">53</td><td class="fit-d1">43</td>
		</tr>
		<tr class=fit-gap-row>
			<th>Conservatives</th>
			<td class="fit-d1">33</td><td class="fit-a3">82</td><td class="fit-a2">74</td><td class="fit-a2">71</td><td class="fit-0">49</td><td class="fit-a1">62</td><td class="fit-a1">60</td><td class="fit-a1">69</td><td class="fit-a1">63</td><td class="fit-self fit-gap"></td><td class="fit-a3">85</td><td class="fit-a2">76</td><td class="fit-a2">74</td><td class="fit-a3">81</td><td class="fit-a3">81</td><td class="fit-0 fit-gap">54</td><td class="fit-a1">61</td><td class="fit-0">45</td><td class="fit-a1">62</td><td class="fit-d1">42</td><td class="fit-0">52</td><td class="fit-d1">33</td><td class="fit-d2">29</td><td class="fit-d1">31</td><td class="fit-d3">19</td><td class="fit-d1">33</td><td class="fit-d1">33</td><td class="fit-d1">32</td><td class="fit-d1">39</td><td class="fit-d1">35</td><td class="fit-0">52</td><td class="fit-a2 fit-gap">70</td><td class="fit-a2">73</td><td class="fit-a3">86</td><td class="fit-a2">77</td>
		</tr>
		<tr>
			<th>Landowners</th>
			<td class="fit-d2">26</td><td class="fit-0">56</td><td class="fit-0">59</td><td class="fit-0">55</td><td class="fit-0">47</td><td class="fit-0">53</td><td class="fit-d1">37</td><td class="fit-0">57</td><td class="fit-0">47</td><td class="fit-a3 fit-gap">85</td><td class="fit-self"></td><td class="fit-a3">90</td><td class="fit-a3">83</td><td class="fit-a2">75</td><td class="fit-a3">83</td><td class="fit-a2 fit-gap">71</td><td class="fit-a1">64</td><td class="fit-d1">40</td><td class="fit-0">49</td><td class="fit-d2">24</td><td class="fit-d1">32</td><td class="fit-d2">22</td><td class="fit-d3">19</td><td class="fit-d2">21</td><td class="fit-d3">15</td><td class="fit-d1">38</td><td class="fit-d1">33</td><td class="fit-d1">44</td><td class="fit-0">45</td><td class="fit-d1">35</td><td class="fit-0">51</td><td class="fit-0 fit-gap">49</td><td class="fit-0">55</td><td class="fit-a2">77</td><td class="fit-a2">74</td>
		</tr>
		<tr>
			<th>Reactionaries</th>
			<td class="fit-d1">42</td><td class="fit-a2">76</td><td class="fit-a3">80</td><td class="fit-a2">73</td><td class="fit-a1">68</td><td class="fit-a2">77</td><td class="fit-d1">37</td><td class="fit-a2">79</td><td class="fit-a1">64</td><td class="fit-a2 fit-gap">76</td><td class="fit-a3">90</td><td class="fit-self"></td><td class="fit-a3">90</td><td class="fit-a2">78</td><td class="fit-a2">77</td><td class="fit-a1 fit-gap">69</td><td class="fit-0">56</td><td class="fit-d2">25</td><td class="fit-d1">40</td><td class="fit-d3">14</td><td class="fit-d3">18</td><td class="fit-d3">15</td><td class="fit-d3">13</td><td class="fit-d3">13</td><td class="fit-d3">19</td><td class="fit-d2">27</td><td class="fit-d2">23</td><td class="fit-d2">23</td><td class="fit-d2">25</td><td class="fit-d3">13</td><td class="fit-d2">24</td><td class="fit-d1 fit-gap">31</td><td class="fit-d1">43</td><td class="fit-a1">68</td><td class="fit-a1">62</td>
		</tr>
		<tr>
			<th>Monarchists</th>
			<td class="fit-0">49</td><td class="fit-a2">72</td><td class="fit-a2">71</td><td class="fit-a2">76</td><td class="fit-a1">65</td><td class="fit-a2">74</td><td class="fit-0">56</td><td class="fit-a2">76</td><td class="fit-a2">71</td><td class="fit-a2 fit-gap">74</td><td class="fit-a3">83</td><td class="fit-a3">90</td><td class="fit-self"></td><td class="fit-a2">72</td><td class="fit-a2">79</td><td class="fit-a1 fit-gap">60</td><td class="fit-0">48</td><td class="fit-d2">25</td><td class="fit-0">52</td><td class="fit-d2">28</td><td class="fit-d1">30</td><td class="fit-d2">22</td><td class="fit-d2">23</td><td class="fit-d3">19</td><td class="fit-d2">25</td><td class="fit-d1">37</td><td class="fit-d2">23</td><td class="fit-d3">17</td><td class="fit-d2">23</td><td class="fit-d3">17</td><td class="fit-d1">31</td><td class="fit-d1 fit-gap">33</td><td class="fit-d2">28</td><td class="fit-a1">62</td><td class="fit-a1">63</td>
		</tr>
		<tr>
			<th>Moralists</th>
			<td class="fit-0">46</td><td class="fit-a1">67</td><td class="fit-a1">67</td><td class="fit-0">45</td><td class="fit-0">50</td><td class="fit-a1">67</td><td class="fit-a1">60</td><td class="fit-a1">64</td><td class="fit-0">50</td><td class="fit-a3 fit-gap">81</td><td class="fit-a2">75</td><td class="fit-a2">78</td><td class="fit-a2">72</td><td class="fit-self"></td><td class="fit-a3">89</td><td class="fit-a1 fit-gap">63</td><td class="fit-a2">73</td><td class="fit-a1">66</td><td class="fit-a2">77</td><td class="fit-d1">42</td><td class="fit-0">48</td><td class="fit-0">56</td><td class="fit-d1">41</td><td class="fit-d1">39</td><td class="fit-d1">36</td><td class="fit-0">45</td><td class="fit-d1">35</td><td class="fit-d1">39</td><td class="fit-0">45</td><td class="fit-d1">43</td><td class="fit-d1">40</td><td class="fit-0 fit-gap">55</td><td class="fit-a1">60</td><td class="fit-0">59</td><td class="fit-d1">40</td>
		</tr>
		<tr>
			<th>Clergy</th>
			<td class="fit-d1">36</td><td class="fit-a1">62</td><td class="fit-a1">63</td><td class="fit-d1">44</td><td class="fit-d1">43</td><td class="fit-0">53</td><td class="fit-0">54</td><td class="fit-a1">61</td><td class="fit-0">45</td><td class="fit-a3 fit-gap">81</td><td class="fit-a3">83</td><td class="fit-a2">77</td><td class="fit-a2">79</td><td class="fit-a3">89</td><td class="fit-self"></td><td class="fit-a2 fit-gap">74</td><td class="fit-a2">77</td><td class="fit-0">50</td><td class="fit-a2">75</td><td class="fit-d1">39</td><td class="fit-d1">44</td><td class="fit-d1">42</td><td class="fit-d1">35</td><td class="fit-d1">35</td><td class="fit-d2">27</td><td class="fit-0">52</td><td class="fit-d1">40</td><td class="fit-0">51</td><td class="fit-0">51</td><td class="fit-0">50</td><td class="fit-d1">40</td><td class="fit-0 fit-gap">49</td><td class="fit-0">58</td><td class="fit-a1">63</td><td class="fit-a1">60</td>
		</tr>
		<tr class=fit-gap-row>
			<th>Tribalists</th>
			<td class="fit-d1">40</td><td class="fit-d1">43</td><td class="fit-d1">42</td><td class="fit-d1">42</td><td class="fit-d1">36</td><td class="fit-d2">25</td><td class="fit-d2">25</td><td class="fit-d1">30</td><td class="fit-d2">24</td><td class="fit-0 fit-gap">54</td><td class="fit-a2">71</td><td class="fit-a1">69</td><td class="fit-a1">60</td><td class="fit-a1">63</td><td class="fit-a2">74</td><td class="fit-self fit-gap"></td><td class="fit-a2">79</td><td class="fit-a1">60</td><td class="fit-0">53</td><td class="fit-d1">35</td><td class="fit-d1">39</td><td class="fit-0">46</td><td class="fit-d1">42</td><td class="fit-0">45</td><td class="fit-d1">43</td><td class="fit-a1">63</td><td class="fit-a1">69</td><td class="fit-a3">86</td><td class="fit-a3">81</td><td class="fit-a2">70</td><td class="fit-0">51</td><td class="fit-0 fit-gap">48</td><td class="fit-0">45</td><td class="fit-d1">40</td><td class="fit-d1">42</td>
		</tr>
		<tr>
			<th>Ruralists</th>
			<td class="fit-d1">44</td><td class="fit-0">56</td><td class="fit-0">52</td><td class="fit-d1">34</td><td class="fit-d1">40</td><td class="fit-d1">36</td><td class="fit-0">53</td><td class="fit-d1">32</td><td class="fit-d2">22</td><td class="fit-a1 fit-gap">61</td><td class="fit-a1">64</td><td class="fit-0">56</td><td class="fit-0">48</td><td class="fit-a2">73</td><td class="fit-a2">77</td><td class="fit-a2 fit-gap">79</td><td class="fit-self"></td><td class="fit-a3">86</td><td class="fit-a2">73</td><td class="fit-d1">44</td><td class="fit-0">52</td><td class="fit-a2">70</td><td class="fit-0">55</td><td class="fit-0">56</td><td class="fit-0">46</td><td class="fit-a1">62</td><td class="fit-a1">68</td><td class="fit-a2">73</td><td class="fit-a1">66</td><td class="fit-0">55</td><td class="fit-d1">39</td><td class="fit-a1 fit-gap">66</td><td class="fit-a1">63</td><td class="fit-0">49</td><td class="fit-0">49</td>
		</tr>
		<tr>
			<th>Agrarians</th>
			<td class="fit-0">56</td><td class="fit-0">47</td><td class="fit-d1">37</td><td class="fit-d1">41</td><td class="fit-d1">39</td><td class="fit-d2">27</td><td class="fit-a1">60</td><td class="fit-d1">43</td><td class="fit-d1">36</td><td class="fit-0 fit-gap">45</td><td class="fit-d1">40</td><td class="fit-d2">25</td><td class="fit-d2">25</td><td class="fit-a1">66</td><td class="fit-0">50</td><td class="fit-a1 fit-gap">60</td><td class="fit-a3">86</td><td class="fit-self"></td><td class="fit-a3">81</td><td class="fit-a2">73</td><td class="fit-a3">83</td><td class="fit-a3">81</td><td class="fit-a3">82</td><td class="fit-a3">85</td><td class="fit-a2">71</td><td class="fit-a2">76</td><td class="fit-a2">79</td><td class="fit-a1">64</td><td class="fit-a1">64</td><td class="fit-a2">79</td><td class="fit-0">54</td><td class="fit-a2 fit-gap">71</td><td class="fit-a1">67</td><td class="fit-d1">42</td><td class="fit-d1">39</td>
		</tr>
		<tr>
			<th>Solidarists</th>
			<td class="fit-0">54</td><td class="fit-a1">62</td><td class="fit-0">50</td><td class="fit-d1">41</td><td class="fit-d1">40</td><td class="fit-d1">41</td><td class="fit-a2">78</td><td class="fit-a1">60</td><td class="fit-0">53</td><td class="fit-a1 fit-gap">62</td><td class="fit-0">49</td><td class="fit-d1">40</td><td class="fit-0">52</td><td class="fit-a2">77</td><td class="fit-a2">75</td><td class="fit-0 fit-gap">53</td><td class="fit-a2">73</td><td class="fit-a3">81</td><td class="fit-self"></td><td class="fit-a3">83</td><td class="fit-a3">81</td><td class="fit-a2">77</td><td class="fit-a2">74</td><td class="fit-a2">75</td><td class="fit-a1">62</td><td class="fit-a2">72</td><td class="fit-a1">62</td><td class="fit-0">59</td><td class="fit-a1">61</td><td class="fit-a2">75</td><td class="fit-a1">60</td><td class="fit-a2 fit-gap">70</td><td class="fit-a1">62</td><td class="fit-d1">44</td><td class="fit-d1">41</td>
		</tr>
		<tr>
			<th>Urbanists</th>
			<td class="fit-0">59</td><td class="fit-d1">33</td><td class="fit-d1">30</td><td class="fit-d1">40</td><td class="fit-d1">39</td><td class="fit-d1">40</td><td class="fit-a3">80</td><td class="fit-0">48</td><td class="fit-a1">65</td><td class="fit-d1 fit-gap">42</td><td class="fit-d2">24</td><td class="fit-d3">14</td><td class="fit-d2">28</td><td class="fit-d1">42</td><td class="fit-d1">39</td><td class="fit-d1 fit-gap">35</td><td class="fit-d1">44</td><td class="fit-a2">73</td><td class="fit-a3">83</td><td class="fit-self"></td><td class="fit-a3">93</td><td class="fit-a3">80</td><td class="fit-a3">86</td><td class="fit-a3">90</td><td class="fit-a2">74</td><td class="fit-a3">80</td><td class="fit-a1">69</td><td class="fit-0">55</td><td class="fit-0">59</td><td class="fit-a3">83</td><td class="fit-a3">86</td><td class="fit-a2 fit-gap">78</td><td class="fit-a1">69</td><td class="fit-0">45</td><td class="fit-d1">43</td>
		</tr>
		<tr>
			<th>Intelligentsia</th>
			<td class="fit-0">58</td><td class="fit-d1">40</td><td class="fit-d1">30</td><td class="fit-d1">39</td><td class="fit-d2">29</td><td class="fit-d1">32</td><td class="fit-a2">77</td><td class="fit-d1">40</td><td class="fit-0">47</td><td class="fit-0 fit-gap">52</td><td class="fit-d1">32</td><td class="fit-d3">18</td><td class="fit-d1">30</td><td class="fit-0">48</td><td class="fit-d1">44</td><td class="fit-d1 fit-gap">39</td><td class="fit-0">52</td><td class="fit-a3">83</td><td class="fit-a3">81</td><td class="fit-a3">93</td><td class="fit-self"></td><td class="fit-a3">85</td><td class="fit-a3">87</td><td class="fit-a3">89</td><td class="fit-a2">76</td><td class="fit-a3">85</td><td class="fit-a2">73</td><td class="fit-a1">69</td><td class="fit-a2">75</td><td class="fit-a3">86</td><td class="fit-a3">82</td><td class="fit-a3 fit-gap">90</td><td class="fit-a3">83</td><td class="fit-0">51</td><td class="fit-0">53</td>
		</tr>
		<tr>
			<th>Laborists</th>
			<td class="fit-a1">68</td><td class="fit-0">54</td><td class="fit-0">48</td><td class="fit-d1">43</td><td class="fit-0">46</td><td class="fit-d2">24</td><td class="fit-a2">73</td><td class="fit-0">50</td><td class="fit-a1">60</td><td class="fit-d1 fit-gap">33</td><td class="fit-d2">22</td><td class="fit-d3">15</td><td class="fit-d2">22</td><td class="fit-0">56</td><td class="fit-d1">42</td><td class="fit-0 fit-gap">46</td><td class="fit-a2">70</td><td class="fit-a3">81</td><td class="fit-a2">77</td><td class="fit-a3">80</td><td class="fit-a3">85</td><td class="fit-self"></td><td class="fit-a3">91</td><td class="fit-a3">89</td><td class="fit-a3">83</td><td class="fit-a2">71</td><td class="fit-a2">79</td><td class="fit-a3">80</td><td class="fit-a3">85</td><td class="fit-a3">81</td><td class="fit-a1">68</td><td class="fit-a1 fit-gap">61</td><td class="fit-0">45</td><td class="fit-d2">25</td><td class="fit-d2">21</td>
		</tr>
		<tr>
			<th>Collectivists</th>
			<td class="fit-a2">71</td><td class="fit-d1">36</td><td class="fit-d2">24</td><td class="fit-d1">34</td><td class="fit-d1">38</td><td class="fit-d2">25</td><td class="fit-a2">72</td><td class="fit-d1">41</td><td class="fit-0">48</td><td class="fit-d2 fit-gap">29</td><td class="fit-d3">19</td><td class="fit-d3">13</td><td class="fit-d2">23</td><td class="fit-d1">41</td><td class="fit-d1">35</td><td class="fit-d1 fit-gap">42</td><td class="fit-0">55</td><td class="fit-a3">82</td><td class="fit-a2">74</td><td class="fit-a3">86</td><td class="fit-a3">87</td><td class="fit-a3">91</td><td class="fit-self"></td><td class="fit-a3">94</td><td class="fit-a3">90</td><td class="fit-a3">87</td><td class="fit-a3">85</td><td class="fit-a3">88</td><td class="fit-a3">85</td><td class="fit-a3">90</td><td class="fit-a2">78</td><td class="fit-a1 fit-gap">64</td><td class="fit-0">50</td><td class="fit-d2">27</td><td class="fit-d2">27</td>
		</tr>
		<tr>
			<th>Egalitarians</th>
			<td class="fit-a1">62</td><td class="fit-d1">30</td><td class="fit-d2">21</td><td class="fit-d1">32</td><td class="fit-d2">27</td><td class="fit-d2">20</td><td class="fit-a1">67</td><td class="fit-d1">30</td><td class="fit-d1">42</td><td class="fit-d1 fit-gap">31</td><td class="fit-d2">21</td><td class="fit-d3">13</td><td class="fit-d3">19</td><td class="fit-d1">39</td><td class="fit-d1">35</td><td class="fit-0 fit-gap">45</td><td class="fit-0">56</td><td class="fit-a3">85</td><td class="fit-a2">75</td><td class="fit-a3">90</td><td class="fit-a3">89</td><td class="fit-a3">89</td><td class="fit-a3">94</td><td class="fit-self"></td><td class="fit-a3">88</td><td class="fit-a3">90</td><td class="fit-a3">88</td><td class="fit-a3">88</td><td class="fit-a3">84</td><td class="fit-a3">92</td><td class="fit-a3">84</td><td class="fit-a2 fit-gap">75</td><td class="fit-a1">63</td><td class="fit-d1">34</td><td class="fit-d1">37</td>
		</tr>
		<tr>
			<th>Communists</th>
			<td class="fit-a3">84</td><td class="fit-d1">38</td><td class="fit-d1">32</td><td class="fit-d1">42</td><td class="fit-0">49</td><td class="fit-d1">37</td><td class="fit-0">59</td><td class="fit-d1">42</td><td class="fit-d1">38</td><td class="fit-d3 fit-gap">19</td><td class="fit-d3">15</td><td class="fit-d3">19</td><td class="fit-d2">25</td><td class="fit-d1">36</td><td class="fit-d2">27</td><td class="fit-d1 fit-gap">43</td><td class="fit-0">46</td><td class="fit-a2">71</td><td class="fit-a1">62</td><td class="fit-a2">74</td><td class="fit-a2">76</td><td class="fit-a3">83</td><td class="fit-a3">90</td><td class="fit-a3">88</td><td class="fit-self"></td><td class="fit-a2">79</td><td class="fit-a3">86</td><td class="fit-a2">73</td><td class="fit-a1">69</td><td class="fit-a3">84</td><td class="fit-a1">65</td><td class="fit-0 fit-gap">52</td><td class="fit-d1">44</td><td class="fit-d2">23</td><td class="fit-d2">26</td>
		</tr>
		<tr>
			<th>Environmentalists</th>
			<td class="fit-0">50</td><td class="fit-d3">11</td><td class="fit-d3">7</td><td class="fit-d1">35</td><td class="fit-d2">23</td><td class="fit-d1">40</td><td class="fit-a2">73</td><td class="fit-d3">17</td><td class="fit-d2">28</td><td class="fit-d1 fit-gap">33</td><td class="fit-d1">38</td><td class="fit-d2">27</td><td class="fit-d1">37</td><td class="fit-0">45</td><td class="fit-0">52</td><td class="fit-a1 fit-gap">63</td><td class="fit-a1">62</td><td class="fit-a2">76</td><td class="fit-a2">72</td><td class="fit-a3">80</td><td class="fit-a3">85</td><td class="fit-a2">71</td><td class="fit-a3">87</td><td class="fit-a3">90</td><td class="fit-a2">79</td><td class="fit-self"></td><td class="fit-a2">78</td><td class="fit-a1">64</td><td class="fit-0">59</td><td class="fit-a2">72</td><td class="fit-0">57</td><td class="fit-a1 fit-gap">63</td><td class="fit-0">46</td><td class="fit-d2">22</td><td class="fit-d2">27</td>
		</tr>
		<tr>
			<th>Anarchists</th>
			<td class="fit-0">59</td><td class="fit-d2">23</td><td class="fit-d2">20</td><td class="fit-d2">20</td><td class="fit-d2">27</td><td class="fit-d3">13</td><td class="fit-d1">41</td><td class="fit-d2">20</td><td class="fit-d2">22</td><td class="fit-d1 fit-gap">33</td><td class="fit-d1">33</td><td class="fit-d2">23</td><td class="fit-d2">23</td><td class="fit-d1">35</td><td class="fit-d1">40</td><td class="fit-a1 fit-gap">69</td><td class="fit-a1">68</td><td class="fit-a2">79</td><td class="fit-a1">62</td><td class="fit-a1">69</td><td class="fit-a2">73</td><td class="fit-a2">79</td><td class="fit-a3">85</td><td class="fit-a3">88</td><td class="fit-a3">86</td><td class="fit-a2">78</td><td class="fit-self"></td><td class="fit-a3">94</td><td class="fit-a3">88</td><td class="fit-a3">91</td><td class="fit-a3">80</td><td class="fit-a2 fit-gap">72</td><td class="fit-a1">65</td><td class="fit-d1">42</td><td class="fit-0">45</td>
		</tr>
		<tr>
			<th>Separatists</th>
			<td class="fit-d1">42</td><td class="fit-d2">21</td><td class="fit-d3">16</td><td class="fit-d1">35</td><td class="fit-d3">15</td><td class="fit-d3">5</td><td class="fit-d2">27</td><td class="fit-d3">10</td><td class="fit-d1">33</td><td class="fit-d1 fit-gap">32</td><td class="fit-d1">44</td><td class="fit-d2">23</td><td class="fit-d3">17</td><td class="fit-d1">39</td><td class="fit-0">51</td><td class="fit-a3 fit-gap">86</td><td class="fit-a2">73</td><td class="fit-a1">64</td><td class="fit-0">59</td><td class="fit-0">55</td><td class="fit-a1">69</td><td class="fit-a3">80</td><td class="fit-a3">88</td><td class="fit-a3">88</td><td class="fit-a2">73</td><td class="fit-a1">64</td><td class="fit-a3">94</td><td class="fit-self"></td><td class="fit-a3">97</td><td class="fit-a3">92</td><td class="fit-a2">75</td><td class="fit-a3 fit-gap">83</td><td class="fit-0">59</td><td class="fit-d1">37</td><td class="fit-0">51</td>
		</tr>
		<tr>
			<th>Independence Supporters</th>
			<td class="fit-d1">39</td><td class="fit-d1">31</td><td class="fit-d1">30</td><td class="fit-0">50</td><td class="fit-d3">14</td><td class="fit-d3">7</td><td class="fit-d1">40</td><td class="fit-d2">24</td><td class="fit-d1">36</td><td class="fit-d1 fit-gap">39</td><td class="fit-0">45</td><td class="fit-d2">25</td><td class="fit-d2">23</td><td class="fit-0">45</td><td class="fit-0">51</td><td class="fit-a3 fit-gap">81</td><td class="fit-a1">66</td><td class="fit-a1">64</td><td class="fit-a1">61</td><td class="fit-0">59</td><td class="fit-a2">75</td><td class="fit-a3">85</td><td class="fit-a3">85</td><td class="fit-a3">84</td><td class="fit-a1">69</td><td class="fit-0">59</td><td class="fit-a3">88</td><td class="fit-a3">97</td><td class="fit-self"></td><td class="fit-a3">93</td><td class="fit-a2">71</td><td class="fit-a2 fit-gap">73</td><td class="fit-0">58</td><td class="fit-d1">40</td><td class="fit-d1">43</td>
		</tr>
		<tr>
			<th>Cultural Minorities</th>
			<td class="fit-a1">60</td><td class="fit-d3">17</td><td class="fit-d3">13</td><td class="fit-d1">37</td><td class="fit-d3">14</td><td class="fit-d3">9</td><td class="fit-d1">41</td><td class="fit-d2">21</td><td class="fit-d1">42</td><td class="fit-d1 fit-gap">35</td><td class="fit-d1">35</td><td class="fit-d3">13</td><td class="fit-d3">17</td><td class="fit-d1">43</td><td class="fit-0">50</td><td class="fit-a2 fit-gap">70</td><td class="fit-0">55</td><td class="fit-a2">79</td><td class="fit-a2">75</td><td class="fit-a3">83</td><td class="fit-a3">86</td><td class="fit-a3">81</td><td class="fit-a3">90</td><td class="fit-a3">92</td><td class="fit-a3">84</td><td class="fit-a2">72</td><td class="fit-a3">91</td><td class="fit-a3">92</td><td class="fit-a3">93</td><td class="fit-self"></td><td class="fit-a3">94</td><td class="fit-a3 fit-gap">82</td><td class="fit-a2">74</td><td class="fit-0">47</td><td class="fit-0">55</td>
		</tr>
		<tr>
			<th>Religious Minorities</th>
			<td class="fit-d1">40</td><td class="fit-d1">33</td><td class="fit-d2">26</td><td class="fit-d1">44</td><td class="fit-d3">16</td><td class="fit-d3">16</td><td class="fit-0">45</td><td class="fit-d1">36</td><td class="fit-0">50</td><td class="fit-0 fit-gap">52</td><td class="fit-0">51</td><td class="fit-d2">24</td><td class="fit-d1">31</td><td class="fit-d1">40</td><td class="fit-d1">40</td><td class="fit-0 fit-gap">51</td><td class="fit-d1">39</td><td class="fit-0">54</td><td class="fit-a1">60</td><td class="fit-a3">86</td><td class="fit-a3">82</td><td class="fit-a1">68</td><td class="fit-a2">78</td><td class="fit-a3">84</td><td class="fit-a1">65</td><td class="fit-0">57</td><td class="fit-a3">80</td><td class="fit-a2">75</td><td class="fit-a2">71</td><td class="fit-a3">94</td><td class="fit-self"></td><td class="fit-a3 fit-gap">81</td><td class="fit-a1">65</td><td class="fit-a1">67</td><td class="fit-a1">65</td>
		</tr>
		<tr class=fit-gap-row>
			<th>Liberals</th>
			<td class="fit-d1">42</td><td class="fit-d1">42</td><td class="fit-d1">30</td><td class="fit-0">46</td><td class="fit-d2">25</td><td class="fit-d2">28</td><td class="fit-a1">63</td><td class="fit-d1">36</td><td class="fit-0">47</td><td class="fit-a2 fit-gap">70</td><td class="fit-0">49</td><td class="fit-d1">31</td><td class="fit-d1">33</td><td class="fit-0">55</td><td class="fit-0">49</td><td class="fit-0 fit-gap">48</td><td class="fit-a1">66</td><td class="fit-a2">71</td><td class="fit-a2">70</td><td class="fit-a2">78</td><td class="fit-a3">90</td><td class="fit-a1">61</td><td class="fit-a1">64</td><td class="fit-a2">75</td><td class="fit-0">52</td><td class="fit-a1">63</td><td class="fit-a2">72</td><td class="fit-a3">83</td><td class="fit-a2">73</td><td class="fit-a3">82</td><td class="fit-a3">81</td><td class="fit-self fit-gap"></td><td class="fit-a3">90</td><td class="fit-a3">80</td><td class="fit-a2">76</td>
		</tr>
		<tr>
			<th>Entrepreneurs</th>
			<td class="fit-d1">42</td><td class="fit-0">45</td><td class="fit-d1">37</td><td class="fit-0">50</td><td class="fit-d1">36</td><td class="fit-d1">41</td><td class="fit-0">52</td><td class="fit-d1">41</td><td class="fit-0">53</td><td class="fit-a2 fit-gap">73</td><td class="fit-0">55</td><td class="fit-d1">43</td><td class="fit-d2">28</td><td class="fit-a1">60</td><td class="fit-0">58</td><td class="fit-0 fit-gap">45</td><td class="fit-a1">63</td><td class="fit-a1">67</td><td class="fit-a1">62</td><td class="fit-a1">69</td><td class="fit-a3">83</td><td class="fit-0">45</td><td class="fit-0">50</td><td class="fit-a1">63</td><td class="fit-d1">44</td><td class="fit-0">46</td><td class="fit-a1">65</td><td class="fit-0">59</td><td class="fit-0">58</td><td class="fit-a2">74</td><td class="fit-a1">65</td><td class="fit-a3 fit-gap">90</td><td class="fit-self"></td><td class="fit-a3">85</td><td class="fit-a2">73</td>
		</tr>
		<tr>
			<th>Capitalists</th>
			<td class="fit-d1">32</td><td class="fit-0">45</td><td class="fit-0">45</td><td class="fit-0">56</td><td class="fit-d1">41</td><td class="fit-0">56</td><td class="fit-d1">44</td><td class="fit-0">46</td><td class="fit-0">53</td><td class="fit-a3 fit-gap">86</td><td class="fit-a2">77</td><td class="fit-a1">68</td><td class="fit-a1">62</td><td class="fit-0">59</td><td class="fit-a1">63</td><td class="fit-d1 fit-gap">40</td><td class="fit-0">49</td><td class="fit-d1">42</td><td class="fit-d1">44</td><td class="fit-0">45</td><td class="fit-0">51</td><td class="fit-d2">25</td><td class="fit-d2">27</td><td class="fit-d1">34</td><td class="fit-d2">23</td><td class="fit-d2">22</td><td class="fit-d1">42</td><td class="fit-d1">37</td><td class="fit-d1">40</td><td class="fit-0">47</td><td class="fit-a1">67</td><td class="fit-a3 fit-gap">80</td><td class="fit-a3">85</td><td class="fit-self"></td><td class="fit-a3">90</td>
		</tr>
		<tr>
			<th>Foreign Interests</th>
			<td class="fit-d2">29</td><td class="fit-d2">21</td><td class="fit-d2">21</td><td class="fit-d1">36</td><td class="fit-d2">28</td><td class="fit-0">48</td><td class="fit-d1">39</td><td class="fit-d1">40</td><td class="fit-d1">43</td><td class="fit-a2 fit-gap">77</td><td class="fit-a2">74</td><td class="fit-a1">62</td><td class="fit-a1">63</td><td class="fit-d1">40</td><td class="fit-a1">60</td><td class="fit-d1 fit-gap">42</td><td class="fit-0">49</td><td class="fit-d1">39</td><td class="fit-d1">41</td><td class="fit-d1">43</td><td class="fit-0">53</td><td class="fit-d2">21</td><td class="fit-d2">27</td><td class="fit-d1">37</td><td class="fit-d2">26</td><td class="fit-d2">27</td><td class="fit-0">45</td><td class="fit-0">51</td><td class="fit-d1">43</td><td class="fit-0">55</td><td class="fit-a1">65</td><td class="fit-a2 fit-gap">76</td><td class="fit-a2">73</td><td class="fit-a3">90</td><td class="fit-self"></td>
		</tr>
		<tr class="example-header">
			<th></th>
			<th><span>Vanguardists</span></th>
			<th><span>Patriots</span></th>
			<th><span>Chauvinists</span></th>
			<th><span>Supernationalists</span></th>
			<th><span>Fascists</span></th>
			<th><span>Securocrats</span></th>
			<th><span>Bureaucrats</span></th>
			<th><span>Army</span></th>
			<th><span>Navy</span></th>
			<th class=fit-gap><span>Conservatives</span></th>
			<th><span>Landowners</span></th>
			<th><span>Reactionaries</span></th>
			<th><span>Monarchists</span></th>
			<th><span>Moralists</span></th>
			<th><span>Clergy</span></th>
			<th class=fit-gap><span>Tribalists</span></th>
			<th><span>Ruralists</span></th>
			<th><span>Agrarians</span></th>
			<th><span>Solidarists</span></th>
			<th><span>Urbanists</span></th>
			<th><span>Intelligentsia</span></th>
			<th><span>Laborists</span></th>
			<th><span>Collectivists</span></th>
			<th><span>Egalitarians</span></th>
			<th><span>Communists</span></th>
			<th><span>Environmentalists</span></th>
			<th><span>Anarchists</span></th>
			<th><span>Separatists</span></th>
			<th><span>Independence Supporters</span></th>
			<th><span>Cultural Minorities</span></th>
			<th><span>Religious Minorities</span></th>
			<th class=fit-gap><span>Liberals</span></th>
			<th><span>Entrepreneurs</span></th>
			<th><span>Capitalists</span></th>
			<th><span>Foreign Interests</span></th>
		</tr>
	</table>
</div>

<div>
	<table class="fit-chart">
		<tr>
			<td class="fit-a3">80 and up</td><td class="fit-a2">70–79</td><td class="fit-a1">60–69</td><td class="fit-0">45–59</td><td class="fit-d1">30–44</td><td class="fit-d2">20–29</td><td class="fit-d3">Under 20</td>
		</tr>
	</table>
</div>

- The chart shows who can share a party. Governments are formed by comparing whole parties, so groups under 60 can still end up in one together.
- [interest_group_fit.html](interest_group_fit.html) has a clickable map of the groups and this chart in two color versions: the spectrum, and plain blue or red for eligible or not. Open it in a browser.
- The chart is calculated from [Appendix A](#appendix-a-views-of-each-group) as it was on 2026-12-31. Both the chart and the page have to be recalculated when views change.

The root groups of every default party fit together at 63 or more. The hand-made parties are looser: 39 of the 63 with more than one group have a pair under the limit (60, or 45 in a Big Tent), 159 of 689 pairs in all. They keep their starting groups, but couldn't form that way during a game.

*In code:* the base views are the same in every country, so the fit of every pair is a stored table. The similarity is the cosine of the two lists of views.

#### Joining and leaving

- **Root groups** (see [Default parties](#default-parties)) define a party and never leave it.
- **Other groups** join the party with the best fit, if it is at least 60. They also need a fit of at least 60 with every single group already in it, or 45 in a Big Tent party.
- **The Tribal Council** only takes Tribalists, however well another group fits. Where tribal people are more than half of the population, it takes other groups by the rules above, like any party. Without this rule, Britain's Ruralists would join it.
- They leave if their fit with the party falls below 45. A pair that falls below 60 later doesn't split the party by itself.
- A group that fits nowhere is independent. It keeps its own seats and votes for itself, and it can [join a government](#independent-groups-in-a-government).
- A party without groups disappears.

#### Who leads a party
A party is led by its root group, or the strongest one if it has several. Its leader and any elected head of state come from that group.

- If the root group has under 15% of the strength inside its own party, the party's strongest group takes over the leadership at the next election.
- Without elections this never happens by default. Only events can change it.
- The root group stays in the party, and leads again from the next election after it is back at 15%.

#### Marginalized groups
A marginalized group is one the rest of politics refuses to work with. It depends on the country, not on size: a very popular group can be marginalized, as the AfD is in modern Germany, and a tiny one can be fully accepted. Most are marked in the country's setup, and events can add or remove the mark during a game.

- The Political Parties law decides [who can be marginalized, and what it costs them](#marginalized-groups-under-each-law).
- It can't join the ruling coalition.
- It can only share a party with other marginalized groups, and only founds one together with another.
- A party made of marginalized groups is marginalized as well.
- Its seats still count in votes, except under Only Underground, where it is banned and has none. So a large marginalized party makes a majority harder to find for everyone else.
- If a group is marked while it is in a normal party, it leaves at once.
- The head of state's own group is never marginalized.

#### New parties

A group without a party founds one if either is true:

- it holds at least 15% of all political strength, or
- there is another group without a party that it fits with, at 60 or more.

It founds the default party it is a root group of, if there is one.

Nine groups are not a root of any default party.

- Intelligentsia usually join the Liberal Party, and found parties by the same rule as Bureaucrats below.
- Cultural Minorities, Religious Minorities, Separatists, Supernationalists and Foreign Interests found a Single Issue party named after the group.
- Bureaucrats, Urbanists and Ruralists only found a party together with another group, and use that group's default party if it has one.

#### When groups move

Groups join, leave and found parties at the election itself, just before the votes are counted. In countries without elections they do it on 1 January. Events can move them at any time.

**Alert.** The player gets an alert three months ahead, so three months before the election or on 1 October. It lists the groups about to move, and where to. Moves made by events have no alert. A snap election is therefore held three months after it is called.

The alert is only a warning for now. A later version could let the player ask one group to stay put until the next election, at a cost in amenability. **[Proposed, for later]**

#### Party types

A party's type changes these rules:

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Type</th>
			<th width=140px>Joins at</th>
			<th width=140px>Leaves below</th>
			<th>Also</th>
		</tr>
		<tr class="example-row">
			<td>Big Tent</td>
			<td>50</td>
			<td>35</td>
			<td>Only needs 45 between each pair of its groups, where other types need 60. Its groups vote together less</td>
		</tr>
		<tr class="example-row">
			<td>Ideological</td>
			<td>75</td>
			<td>60</td>
			<td>Its groups vote together more</td>
		</tr>
		<tr class="example-row">
			<td>Institutional</td>
			<td>60</td>
			<td>45</td>
			<td>+15 fit for institutional groups, −15 for ideological ones</td>
		</tr>
		<tr class="example-row">
			<td>Establishment</td>
			<td>60</td>
			<td>45</td>
			<td>Fits better the more a group approves of the government</td>
		</tr>
		<tr class="example-row">
			<td>Oppositional</td>
			<td>60</td>
			<td>45</td>
			<td>Fits better the less a group approves of the government</td>
		</tr>
		<tr class="example-row">
			<td>Single Issue</td>
			<td>60</td>
			<td>45</td>
			<td>Only the categories its own group cares about count</td>
		</tr>
	</table>
</div>

### Voting together

In a vote decided by seats, a party pulls its groups toward its shared line, which is their average position weighted by seats:

```
position in the vote = own position + discipline × (party line − own position)
```

Discipline is 25% for Big Tent parties, 75% for Ideological ones and 50% for the rest. These are starting values to adjust in playtests. When strength decides, groups act for themselves. A group moved by negotiation keeps its new level, and the party can't pull it back.

### Party treasuries

They fill from company lobbying (a company's money goes to the party of the group it funds), from wealthy members, and from money paid in negotiations. They are spent on elections.

## 4. Elections and government

### Elections

Elections turn popularity, weighed by who can vote, into seats. Seats stay fixed until the next election.

#### Votes

```
votes = followers × right to vote × turnout × campaign × Political Parties law
```

- *Right to vote* comes from Distribution of Power, for each pop class.
- *Turnout* rises with the class's consciousness, from 10% to 90%. It stays low until consciousness is high.
- *Campaign* is between 0.9 and 1.1, set by how much of its treasury the party spends compared with the others.
- Seats are shared out in proportion to votes. They are held by each group, and a party's seats are the sum of its groups'.

#### What the Political Parties law does
It changes election results, and it decides who can be [marginalized](#marginalized-groups) and what that costs them.

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Law</th>
			<th>Effect on elections</th>
		</tr>
		<tr class="example-row">
			<td>Only Underground</td>
			<td><p>Marginalized parties are banned and get no seats</p></td>
		</tr>
		<tr class="example-row">
			<td>Harassment</td>
			<td><p>Parties outside the government get 40% fewer votes</p></td>
		</tr>
		<tr class="example-row">
			<td>Patronage Politics</td>
			<td><p>Parties in the government get 25% more votes</p></td>
		</tr>
		<tr class="example-row">
			<td>Non-Secret Ballots</td>
			<td><p>Institutional groups get 25% more votes, since landlords and employers are watching</p></td>
		</tr>
		<tr class="example-row">
			<td>Secret Ballots</td>
			<td><p>None: votes count as they are</p></td>
		</tr>
		<tr class="example-row">
			<td>Non-Partisan Commissions</td>
			<td><p>None, and every election raises legitimacy</p></td>
		</tr>
	</table>
</div>

##### Marginalized groups under each law
These are starting numbers to adjust in playtests. Under strict laws the ruler decides who is shut out. Under free ones it takes most of the other parties.

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Law</th>
			<th width=140px>Who can be marginalized</th>
			<th width=140px>Party treasury growth</th>
			<th>Strength</th>
		</tr>
		<tr class="example-row">
			<td>Only Underground</td>
			<td><p>Everyone with a fit under 55 with the head of state's party, automatically</p></td>
			<td>−75%</td>
			<td>−50%</td>
		</tr>
		<tr class="example-row">
			<td>Harassment</td>
			<td><p>Groups with a fit under 45 with the leading party, by events</p></td>
			<td>−50%</td>
			<td>−25%</td>
		</tr>
		<tr class="example-row">
			<td>Patronage Politics</td>
			<td><p>Groups with a fit under 35 with the leading party, by events</p></td>
			<td>−50%</td>
			<td>−10%</td>
		</tr>
		<tr class="example-row">
			<td>Non-Secret Ballots</td>
			<td><p>Ideological and contextual groups with a fit under 35 with the leading party, by events</p></td>
			<td>−25%</td>
			<td>−10%</td>
		</tr>
		<tr class="example-row">
			<td>Secret Ballots</td>
			<td><p>Groups with a fit under 45 with parties that hold over half of the seats, by events</p></td>
			<td>−25%</td>
			<td>None</td>
		</tr>
		<tr class="example-row">
			<td>Non-Partisan Commissions</td>
			<td><p>Groups with a fit under 45 with parties that hold over two thirds of the seats, by events</p></td>
			<td>None</td>
			<td>None</td>
		</tr>
	</table>
</div>

- The country's setup can mark any group, whatever the law says. The limits are for marks added during a game.
- When the law changes, a group that can no longer be marginalized loses its mark, unless the setup gave it. Only events remove those.
- The strength column is the modifier `marginalized_parties_strength_factor` of each law, so it shows in the law's tooltip. It adds to a group's other [modifiers](#modifiers). Party treasury growth comes with the treasuries.
- The strength a marginalized group loses is shared out among the others. Its popularity doesn't change, so a popular group can be shut out but not made to disappear, and it can still start a [revolution](#6-revolutions).
- Without elections, seats equal strength, so the strength penalty lowers its seats too.

Other laws, such as Governance Principles, Distribution of Power and Anticorruption, also change how much strength and money interest groups have. Money is kept by parties, so in practice these laws change how much each group brings in for its party.

**Why Only Underground bans only unfriendly parties.** The first version banned every party outside the government. Marginalized parties can't join a government, so in the 261 countries that start with this law the government could never change except by revolution. A ruler tolerates factions that suit them. The limit of 55 is the same as the one for sharing a government, so every party that is still legal could join one.

#### When elections happen (for playtesting)

Every country that holds elections has a 4-year term for now. The Election Cycles law decides whether there can be an early one:

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Election Cycles law</th>
			<th>Early elections</th>
		</tr>
		<tr class="example-row">
			<td>No Elections</td>
			<td>No elections at all. Seats equal strength</td>
		</tr>
		<tr class="example-row">
			<td>Snap Elections</td>
			<td>When the player calls one or a government collapses</td>
		</tr>
		<tr class="example-row">
			<td>Term and Snap Elections</td>
			<td>When the player calls one or a government collapses</td>
		</tr>
		<tr class="example-row">
			<td>Term Elections</td>
			<td>Never</td>
		</tr>
	</table>
</div>

A snap election restarts the 4 years. One that the player calls gives no legitimacy, or the player could call one every three months to gain 10 each time. Snap Elections and Term and Snap Elections are the same until terms get their own lengths.

### Heads of state

The head of state always belongs to one interest group. For an elected one it is the group that [leads their party](#who-leads-a-party). For a monarch it is usually the Monarchists, but a ruler can belong to another group.

### Coalitions

Coalitions are dynamic groups of parties within a country's legislature that *typically* vote in blocks for and against policy. Each coalition represents a different portion of your legislature. A country without a legislature uses the same groups, with seats equal to strength.

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Coalition Type</th>
			<th width=140px>Token</th>
			<th width=140px>Rules</th>
			<th>Additional Notes</th>
		</tr>
		<tr class="example-row">
			<td>Ruling Coalition</td>
			<td>ruling_coalition</td>
			<td></td>
			<td><p>Represents the collection of parties that currently control the legislature. With exemption of <i>Executive Orders</i> and <i>Revolutions</i>, all legislation must be sponsored by the head of state or by a group in the Ruling Coalition.</p><p>Your head of state may or may not be party of your ruling coalition (dependent on your government type)</p></td>
		</tr>
		<tr class="example-row">
			<td>Opposition</td>
			<td>oppositional_parties</td>
			<td></td>
			<td><p>Represents the collection of parties that actively oppose the control of the <i>Ruling Coalition</i>.</p><p></p></td>
		</tr>
		<tr class="example-row">
			<td>Marginalized</td>
			<td>marginalized_parties</td>
			<td></td>
			<td><p>Represents the collection of parties or interest groups that have minimal authority (or popularity) within the national legislature.</p><p></p></td>
		</tr>
	</table>
</div>

### How a coalition forms

1. **Who leads.** If the head of state decides Sponsorship, their party leads, with or without a majority. Under Separation of Powers it is the president's party, which is the one with the most votes. In a monarchy with that law, such as Prussia, it is the monarch's party instead. Otherwise it is the party with the most seats.
2. **Partners.** A party or independent group can join if its fit with the leading party is at least 55. That is the default, and laws or events can change it. Fit is measured against the whole leading party, not only its root group. Partners don't need 55 with each other, but a poor fit between them lowers cohesion. [Rival parties](#rival-parties) are never in one government, whether as leader and partner or as two partners.
3. **The player chooses.** The game looks for every coalition with more than half the seats and no partner it could do without. An event offers the three with the highest base [cohesion](#coalition-cohesion), or fewer if there aren't three. The leading party is part of every choice. The AI takes the first one.
4. **Minority governments** are allowed when no majority is possible. The leading party then takes every partner that fits, and has 20 less cohesion.

Every party then falls into one group: ruling coalition, opposition, or [marginalized](#marginalized-groups). There is no minimum size. A head of state's party leads even if it is tiny, and being small never breaks a party or a coalition by itself.

Past dealings, approval and amenability don't affect who can join. Only fit counts for now.

#### Rival parties
A country's setup can mark two parties as rivals. They never share a government, however well they fit. Events can add or remove the mark during a game.

It is for two parties whose politics is built on opposing each other. The Democrats and Republicans of the United States have a fit of 58, so without the mark they would govern together.

#### Legitimacy from a coalition
Choosing a coalition changes Political Legitimacy by how far its share of the seats is from 55%:

```
legitimacy change = coalition's share of the seats − 55
```

A coalition with 44% costs 11 legitimacy, and one with 60% gives 5.

- Seats count, not strength, because the election has already weighed the groups. Without elections the two are the same number.
- A coalition gives 10 at most. The cost has no limit.
- Legitimacy can be gained after an election or when a new head of state takes over, and not after a collapse. Otherwise a player could break up a government to earn it again.

**Countries without elections** use the same rules, even where there is no real parliament. Seats equal strength, the head of state's party always leads, and banned parties can't join. They choose a new government when the head of state changes or the government collapses, and their seats are updated on 1 January.

**Too weak to offer.** A coalition that would start under 20 cohesion would fall apart at once, so it is never offered unless it is the only one. That can be a minority government, or one whose partners clash with each other.

#### Independent groups in a government
An independent group can join a government like a party can, with the same fit of 55. Its seats count in full for the majority and in votes. Inside the coalition it has less leverage than a party, so its views count for less: when the coalition's cohesion is averaged, and when its groups decide whether to sponsor a law.

```
leverage = Political Parties value + Distribution of Power value      (from 20% to 100%)
```

These are starting numbers to adjust in playtests. The idea is that a party matters most where votes and rewards run through parties, and least where a few people rule and knowing them is enough.

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Political Parties law</th>
			<th>Value</th>
		</tr>
		<tr class="example-row">
			<td>Only Underground</td>
			<td>80%</td>
		</tr>
		<tr class="example-row">
			<td>Harassment</td>
			<td>70%</td>
		</tr>
		<tr class="example-row">
			<td>Patronage Politics</td>
			<td>40%</td>
		</tr>
		<tr class="example-row">
			<td>Non-Secret Ballots</td>
			<td>50%</td>
		</tr>
		<tr class="example-row">
			<td>Secret Ballots</td>
			<td>60%</td>
		</tr>
		<tr class="example-row">
			<td>Non-Partisan Commissions</td>
			<td>70%</td>
		</tr>
	</table>
</div>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Distribution of Power law</th>
			<th>Value</th>
		</tr>
		<tr class="example-row">
			<td>Autocracy</td>
			<td>+20</td>
		</tr>
		<tr class="example-row">
			<td>Oligarchy, Technocracy</td>
			<td>+10</td>
		</tr>
		<tr class="example-row">
			<td>Landed, Wealth and Census Voting</td>
			<td>0</td>
		</tr>
		<tr class="example-row">
			<td>Universal Suffrage, Direct Democracy</td>
			<td>−10</td>
		</tr>
		<tr class="example-row">
			<td>Single-Party State</td>
			<td>−20</td>
		</tr>
		<tr class="example-row">
			<td>Anarchy</td>
			<td>+20</td>
		</tr>
	</table>
</div>

For example, an independent Clergy has 100% leverage in an Autocracy with Only Underground, 50% under Wealth Voting with Non-Secret Ballots, and 30% under Universal Suffrage with Patronage Politics.

### Coalition Cohesion

It moves toward a target, by up to 3 a month:

- **Base:** (average fit between the partners − 45) × 2, at most 100. A government of one party has a base of 100. Every pair of partners counts, so partners that clash with each other lower it even if both fit with the leading party. Two partners at the lowest allowed fit of 55 have a base of 20, the point where a government falls apart, so any setback breaks it. With 50 in the formula they would start at 10 and could never govern.
- **Down:** a minority government, passing laws that a partner rejects, and breaking deals.
- **Up:** passing laws that every partner supports.

When it falls below 20, the partner with the worst fit with the leading party leaves. If that ends the majority, a snap election follows where the Election Cycles law allows one. Elsewhere the player chooses a new government from the same seats.

There is no time limit on a government. Governments change through elections, events or a collapse, never just because they are old.

The old government stays in office until a snap election is held, and a law in progress carries on.

**Pushing players to switch parties.** There is no timer. A government that has passed what its groups wanted has no one left to sponsor new laws, so the player needs a different coalition to change anything else. Meanwhile the government can also start [laws the player didn't ask for](#laws-the-government-starts).

## 5. Laws and policies

### What a group thinks of a law change

```
opinion  = 30 × (view of the new law − view of the current law), traits included, limited to ±100
position = opinion + (amenability − 50) ÷ 2
```

A group supports a law it likes better than the current one, even if it doesn't like either. Position runs from −100 to +100.

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Position</th>
			<th>The group</th>
		</tr>
		<tr class="example-row">
			<td>+20 or more</td>
			<td>Supports</td>
		</tr>
		<tr class="example-row">
			<td>Between</td>
			<td>Abstains</td>
		</tr>
		<tr class="example-row">
			<td>−20 or less</td>
			<td>Rejects</td>
		</tr>
	</table>
</div>

One step of difference is worth 30, which is enough to take a side. Amenability moves a group by 25 points at most, so a very willing group can let a law through that it mildly dislikes. The player can also [negotiate](#negotiation) to move a group one level up, from Rejects to Abstains or from Abstains to Supports.

**Example: Serfdom to Estate Society**

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Group</th>
			<th width=140px>View of Serfdom</th>
			<th width=140px>View of Estate Society</th>
			<th width=140px>Opinion</th>
			<th width=140px>At amenability 50</th>
			<th>At amenability 100</th>
		</tr>
		<tr class="example-row">
			<td>Landowners</td>
			<td>+2</td>
			<td>+1</td>
			<td>−30</td>
			<td>Rejects</td>
			<td>Abstains (−5)</td>
		</tr>
		<tr class="example-row">
			<td>Monarchists</td>
			<td>+2</td>
			<td>+2</td>
			<td>0</td>
			<td>Abstains</td>
			<td>Supports (+25)</td>
		</tr>
		<tr class="example-row">
			<td>Bureaucrats</td>
			<td>−1</td>
			<td>0</td>
			<td>+30</td>
			<td>Supports</td>
			<td>Supports (+55)</td>
		</tr>
		<tr class="example-row">
			<td>Ruralists</td>
			<td>−2</td>
			<td>0</td>
			<td>+60</td>
			<td>Supports</td>
			<td>Supports (+85)</td>
		</tr>
		<tr class="example-row">
			<td>Laborists</td>
			<td>−2</td>
			<td>−1</td>
			<td>+30</td>
			<td>Supports</td>
			<td>Supports (+55)</td>
		</tr>
	</table>
</div>

**Changing the form of government.** On a new Governance Principles law, every group's position drops by 1.2 × Political Legitimacy. Nobody questions a government that is widely accepted. Without this rule, 9 of the 29 institutional and ideological groups would want to turn Britain into a republic on the first day. Across the world, about 200 of the 330 countries start as monarchies.

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Legitimacy</th>
			<th>Groups that want a republic in Britain</th>
			<th>Groups that want a monarchy in the United States</th>
		</tr>
		<tr class="example-row">
			<td>0</td>
			<td>9</td>
			<td>5</td>
		</tr>
		<tr class="example-row">
			<td>30</td>
			<td>3</td>
			<td>1</td>
		</tr>
		<tr class="example-row">
			<td>50</td>
			<td>1</td>
			<td>1</td>
		</tr>
		<tr class="example-row">
			<td>70</td>
			<td>0</td>
			<td>0</td>
		</tr>
	</table>
</div>

### Passing a law

A law passes through three stages of 2 months each, 6 months in all. High Political Rigidity slows it down by up to 25%:

```
length of a stage = 2 months × (1 + 0.25 × rigidity)
```

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Stage</th>
			<th width=140px>Length at rigidity 0</th>
			<th width=140px>At 50</th>
			<th width=140px>At 100</th>
			<th>What it is about</th>
		</tr>
		<tr class="example-row">
			<td>1. Sponsorship</td>
			<td>2 months</td>
			<td>2¼</td>
			<td>2½</td>
			<td><p>Someone in power has to want it. Most negotiating happens here</p></td>
		</tr>
		<tr class="example-row">
			<td>2. Passage</td>
			<td>2 months</td>
			<td>2¼</td>
			<td>2½</td>
			<td><p>The first vote</p></td>
		</tr>
		<tr class="example-row">
			<td>3. Assent</td>
			<td>2 months</td>
			<td>2¼</td>
			<td>2½</td>
			<td><p>The final vote or signature</p></td>
		</tr>
		<tr class="example-row">
			<td>Whole law</td>
			<td>6 months</td>
			<td>6¾</td>
			<td>7½</td>
			<td></td>
		</tr>
	</table>
</div>

**Two slots.** The player and the government each have their own, so neither has to wait for the other:

- The **player's slot** holds the law the player is sponsoring.
- The **government's slot** holds a law that [the government starts itself](#laws-the-government-starts).
- The only limit is that both can't work on the same law category at once. While one side has a law in a category, the other can't sponsor one there.

Each stage has a **decider**, set by the Role of the Legislature law: either **seats** or the **strength of the head of state**. A stage is judged on its last day, so positions can change until then.

#### Who decides each stage

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Role of the Legislature</th>
			<th width=140px>1. Sponsorship</th>
			<th>2. Passage</th>
			<th>3. Assent</th>
		</tr>
		<tr class="example-row">
			<td>Executive Legislation</td>
			<td>Head of state</td>
			<td>Head of state</td>
			<td>Head of state</td>
		</tr>
		<tr class="example-row">
			<td>Consultative Assembly</td>
			<td>Head of state</td>
			<td>Head of state, advised by seats</td>
			<td>Head of state</td>
		</tr>
		<tr class="example-row">
			<td>Crown in Council</td>
			<td>Head of state</td>
			<td>Seats</td>
			<td>Head of state</td>
		</tr>
		<tr class="example-row">
			<td>Separation of Powers</td>
			<td>Seats</td>
			<td>Seats</td>
			<td>Head of state</td>
		</tr>
		<tr class="example-row">
			<td>Parliamentary Government</td>
			<td>Seats</td>
			<td>Seats</td>
			<td>Seats</td>
		</tr>
		<tr class="example-row">
			<td>Rationalized Parliament</td>
			<td>Head of state</td>
			<td>Seats, passes unless over half of all seats reject it</td>
			<td>Head of state</td>
		</tr>
		<tr class="example-row">
			<td>Directoral Government</td>
			<td>Seats</td>
			<td>Seats, needs 60%</td>
			<td>Seats, needs 60%</td>
		</tr>
		<tr class="example-row">
			<td>Party-State Assembly</td>
			<td>Head of state</td>
			<td>Seats of the ruling party only</td>
			<td>Head of state</td>
		</tr>
	</table>
</div>

- **Advised by seats:** the assembly can't stop the law, but going against it costs 5 legitimacy.
- **Veto:** under Separation of Powers, a head of state who refuses stops the law. There is no override in the first version.

#### When seats decide

- **Sponsorship** looks only at the governing coalition. At least one of its groups has to support the law, and more of the coalition's seats have to support it than reject it.
- **Passage and Assent** look at the whole legislature. More seats have to support the law than reject it. Abstaining groups don't count, and a tie or a vote where everyone abstains is a rejection.
- **Without elections, seats are appointed.** Each group's seats equal its strength, updated on 1 January. 266 of the 332 countries start without elections, and 127 of those have a Consultative Assembly.

#### When the head of state decides

Two things have to be true:

1. **They want it.** For Sponsorship they have to support it (+20 or more), since they are the sponsor. After that it is enough that they don't reject it (above −20).
2. **They are strong enough.** Their strength has to be higher than the combined strength of all groups that reject the law. The Assent stage of Separation of Powers skips this: a president only signs or refuses.

```
strength of the head of state = (base + strength of their own party's groups that don't reject the law)
                                × (0.25 + legitimacy)
```

- *Base* comes from Governance Principles, such as 20 for a monarchy and 10 for a republic.
- A head of state's **views** are those of their leading group, shifted by the leader's own interest traits. A reforming tsar can want what the Monarchists don't, and a succession or election can change what is possible.
- So an autocrat is not all-powerful. One with little legitimacy can be stopped by the groups that hold real power.

#### Setbacks

When a stage is rejected, because of the vote, a change of government or anything else, the player is asked to **cancel** the law or **continue** despite the setback.

- A law survives one setback. A second one cancels it.
- A change of government does not stop a law by itself. The new government judges the stage it is in.

**Details:**

- Continuing repeats the rejected stage at its full length.
- If no one in a new coalition supports a law that is still in Sponsorship, that counts as a rejection at once.
- A law cancelled in Passage or Assent costs 2 legitimacy, and can't be proposed again for 24 months.

#### After it passes

Groups that rejected the law lose a quarter of their position in approval of the government, as with executive orders. They don't lose amenability, because the player followed the rules.

### Negotiation

The player can talk to an interest group to move it to the next level on the law in progress: Rejects to Abstains, or Abstains to Supports. The player always has to give something up for it.

On a law the government started, it works in both directions: the player can also move a group one level down, from Supports to Abstains or from Abstains to Rejects, at the same kind of cost.

1. **Talking costs Negotiation Power**, paid up front.
2. **An event fires** with up to four choices.
3. **The player picks one.** If the group gets something, it moves up a level.

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Choice</th>
			<th>What it means</th>
			<th>Offered when</th>
		</tr>
		<tr class="example-row">
			<td>Money</td>
			<td><p>Pay the group</p></td>
			<td>Always</td>
		</tr>
		<tr class="example-row">
			<td>Promise a law</td>
			<td><p>Pass a law the group wants within 5 years</p></td>
			<td>There is a law it is interested in</td>
		</tr>
		<tr class="example-row">
			<td>Policy or cabinet post</td>
			<td><p>Change a policy the way it wants, or give it a post</p></td>
			<td>It wants one</td>
		</tr>
		<tr class="example-row">
			<td>Never mind</td>
			<td><p>Half of the Negotiation Power comes back, and nothing changes</p></td>
			<td>Always</td>
		</tr>
	</table>
</div>

If the group is interested in several laws, or several policies and posts, the one it asks for is picked at random. Breaking a promise costs amenability and approval.

**Cost.** It depends on how strong the group is and how far it is from the next level, and Negotiation Efficiency scales it. Earlier notes and code call Negotiation Power "Debate Leverage". Formula:

```
cost = strength × points to the next level ÷ 10 × (0.5 + rigidity) ÷ (1 + negotiation efficiency)
```

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Group</th>
			<th width=140px>Strength</th>
			<th width=140px>Position</th>
			<th width=140px>Next level</th>
			<th width=140px>Points</th>
			<th>Cost at rigidity 50</th>
		</tr>
		<tr class="example-row">
			<td>Landowners</td>
			<td>26</td>
			<td>−60</td>
			<td>Abstains</td>
			<td>40</td>
			<td>104</td>
		</tr>
		<tr class="example-row">
			<td>Landowners</td>
			<td>26</td>
			<td>−30</td>
			<td>Abstains</td>
			<td>10</td>
			<td>26</td>
		</tr>
		<tr class="example-row">
			<td>Monarchists</td>
			<td>25</td>
			<td>0</td>
			<td>Supports</td>
			<td>20</td>
			<td>50</td>
		</tr>
		<tr class="example-row">
			<td>Army</td>
			<td>14</td>
			<td>−30</td>
			<td>Abstains</td>
			<td>10</td>
			<td>14</td>
		</tr>
		<tr class="example-row">
			<td>Capitalists</td>
			<td>4</td>
			<td>0</td>
			<td>Supports</td>
			<td>20</td>
			<td>8</td>
		</tr>
	</table>
</div>

A strong group that strongly dislikes a law costs more than one law's whole budget, so it has to be won over in other ways.

An amenable group is already closer to the next level, so it is cheaper to win over.

**The head of state** can be negotiated with in the same way. They always belong to one interest group, and that group's strength sets the cost.

**Details**

- *Budget:* each law starts with its own 30 Negotiation Power and gains 10 × (0.5 + cohesion) every month until it ends, a repeated stage included. At cohesion 50 that is about 50 by the end of Sponsorship and 90 in all. The gain was 5 when laws took 12 months, so a law's total stays the same. What is left over is lost.
- *Level:* a group can be moved one level per law, up or down, and stays there until the law ends.
- *Interested in* a law or policy means its position on it would be +20 or more. The law has to be unlocked.
- *Money* comes from the country's treasury and grows with the group's strength and the country's GDP. It goes to the treasury of the group's party and raises corruption.
- *Cabinet post:* the group counts as part of the governing coalition, so it can sponsor laws, gains approval and is less militant. Its party stays where it is. A marginalized group can't be given one. Taking the post away before the government ends breaks the deal.
- *Policy:* changing it back within 24 months breaks the deal.
- *Promises:* one open promise per group. A broken one costs 30 amenability and 20 approval, or half of that if the player tried and the law was rejected. A kept one gives 10 amenability.

### Laws the government starts

The ruling coalition can sponsor a law without the player, in its own slot. This only happens when the law is very popular with those in power, and both of these are true:

- Groups with **at least 67% of all seats** support it.
- The **head of state** supports it too, wherever they decide at least one stage. Parliamentary and Directoral Governments skip this.

"Support" means a position of +20 or more, and the coalition still needs a sponsor for it as usual. In countries without elections, seats are the appointed ones. The law then goes through the same three stages as any other.

- **How often:** at most one every 2 years, counted from the start of the last one. Calling a snap election doesn't change the count.
- **Warning:** the player is told 3 months ahead which law is coming.
- **Which law:** the one supported by the most seats, then the one with the highest average position.
- **No cancelling:** the law is popular, so the player can't cancel it. The player can [negotiate](#negotiation) groups down a level instead. If opinions change and it has a setback, the player gets the usual choice to cancel or continue.
- **The warning reserves the category.** Otherwise the player could block the law by quickly sponsoring one in the same category. If the player already has a law running there, the government picks its next most popular law from another category.
- **It isn't dropped automatically.** Both conditions are only checked when the law is announced. If support falls during the warning, the law still starts, and its stages decide what happens.

**How often it would happen.** Tested on seven countries in 1857, with the [numbers behind the formulas](#numbers-behind-the-formulas), legitimacy 70 and the example traits:

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Country</th>
			<th width=140px>Laws that qualify</th>
			<th>Laws in a row before it runs out</th>
			<th>First one it would start</th>
		</tr>
		<tr class="example-row">
			<td>USA</td>
			<td>0</td>
			<td>0</td>
			<td>None. Closest: Freedom of Conscience (55% of seats)</td>
		</tr>
		<tr class="example-row">
			<td>Britain</td>
			<td>0</td>
			<td>0</td>
			<td>None. Closest: Meritocracy (50%)</td>
		</tr>
		<tr class="example-row">
			<td>France</td>
			<td>2</td>
			<td>1</td>
			<td>Separation of Church and State to State Religion (67%)</td>
		</tr>
		<tr class="example-row">
			<td>Prussia</td>
			<td>0</td>
			<td>0</td>
			<td>None</td>
		</tr>
		<tr class="example-row">
			<td>Austria</td>
			<td>0</td>
			<td>0</td>
			<td>None. Closest: Estate Society (49%)</td>
		</tr>
		<tr class="example-row">
			<td>Russia</td>
			<td>1</td>
			<td>1</td>
			<td>Communal Policing to Local Police Force (86%)</td>
		</tr>
		<tr class="example-row">
			<td>Brazil</td>
			<td>0</td>
			<td>0</td>
			<td>None</td>
		</tr>
	</table>
</div>

Most groups abstain on most laws, so 67% is a high bar, and most governments start nothing in 1857. New laws come up when elections, traits or techs change what the government wants.

### Executive orders

An executive order passes a law without a vote, where the structure of government allows it. It costs legitimacy, and the approval and amenability of every group that dislikes the direction it takes.

**Rules:**

- Orders are allowed where the head of state decides Sponsorship, and under Separation of Powers at double the legitimacy cost. Parliamentary and Directoral Governments can't use them.
- The head of state must not reject the law. So a change the government will never accept still needs a [movement](#6-revolutions).
- An order uses the player's slot: it can't be given while the player has a law running, and the player's next law or order has to wait 6 months, about as long as a law takes. It can't touch a category where the government has a law running.

**Costs:** 5 legitimacy, plus 1 for every 5% of power held by groups that reject it. Each of those groups loses a quarter of its position in approval and a fifth in amenability. Landowners at −60 would lose 15 approval and 12 amenability.

### Pace of reform

At rigidity 50, a game from 1857 has time for about 76 laws from the player by 1900, 140 by 1936 and 343 by 2050, setbacks aside. The government can add up to 21, 39 and 96. There are 54 law categories, so there is plenty of time to change laws and to fail.

**Laws per term.** At rigidity 50, a 4-year term fits seven laws from the player if nothing goes wrong, or five if each has a setback. The government can add up to two.

### How the AI picks laws

When its own slot is free, it looks at the laws its coalition or head of state would sponsor, drops the ones that would fail a later stage as things stand, and picks the one with the most support in the government. It keeps promises first. The government's slot works for it as it does for the player.

### Policies

Policies are what the government sets without a vote. They are the four budget doctrines from `Planning/economy_rework/ui_planning.md` §4.5: fiscal management, economic development, sociopolitical policy and military readiness.

Interest groups have views on policies as well as laws, on the same scale from −4 to +4. They are listed with each [group's views](#appendix-a-views-of-each-group), marked "(policy)".

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Doctrine</th>
			<th>Options</th>
		</tr>
		<tr class="example-row">
			<td>Fiscal Management</td>
			<td><p>Austerity, Debt Reduction, Balanced Budget, Steady Deficit, Expansionary</p></td>
		</tr>
		<tr class="example-row">
			<td>Economic Development</td>
			<td><p>Laissez-Faire, Infrastructure First, Industrial Promotion, Developmental State</p></td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy</td>
			<td><p>Night-Watchman State, Order First, Paternalist, Welfare State</p></td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness</td>
			<td><p>Demobilised, Peacetime, Armed Peace, Rearmament, Total War</p></td>
		</tr>
	</table>
</div>

## 6. Revolutions

A revolution comes from strong, militant groups that are shut out of power. The player always sees it coming and has time to answer.

```mermaid
flowchart LR
	Militant[Militant groups outside the government] -->|want the same thing| Movement
	Movement -->|pressure grows| Full[Full pressure]
	Movement -.->|concede, split or repress| Over[Movement ends]
	Full --> Army{Army joins?}
	Army -->|yes| Coup
	Army -->|no, strong movement| War[Civil war]
	Army -->|no, weak movement| Unrest[Unrest and strikes]
```

Civil wars should be rare. Most movements end in a concession, a split or repression, so a war feels like a failure of politics.

### How a movement forms

Militant groups outside the government that want the same thing join a movement. It has one demand, taken from what its groups want most.

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Demand</th>
			<th>When</th>
		</tr>
		<tr class="example-row">
			<td>A law</td>
			<td><p>The groups all want the same law</p></td>
		</tr>
		<tr class="example-row">
			<td>A new government</td>
			<td><p>They want several different laws, and to be in power to pass them</p></td>
		</tr>
		<tr class="example-row">
			<td>A new form of government</td>
			<td><p>They want a different Governance Principles law. Legitimacy protects it, so this needs legitimacy below about 70</p></td>
		</tr>
		<tr class="example-row">
			<td>Independence</td>
			<td><p>Separatists or Independence Supporters lead it</p></td>
		</tr>
	</table>
</div>

**Details:**

- A group joins at 50 militancy and leaves below 40.
- *Weight* is the average of a group's strength and popularity, because the street counts in a revolution. In an autocracy in upheaval, ideological groups hold 15% of the power but have 29% of the people. On strength alone, an autocracy would almost never face a revolution.
- A movement needs at least 10% weight. It ends when it falls below that.
- A country has one movement at a time, plus one for independence.

### Pressure

Pressure runs from 0 to 100. It grows with the movement's strength and militancy, and slower when legitimacy is high. Formula:

```
pressure per month = weight × average militancy ÷ 200 × (1.2 − legitimacy ÷ 100), at most 8
```

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Weight</th>
			<th width=140px>Militancy</th>
			<th width=140px>Legitimacy</th>
			<th width=140px>Per month</th>
			<th>Months to 100</th>
		</tr>
		<tr class="example-row">
			<td>15</td>
			<td>60</td>
			<td>70</td>
			<td>2.2</td>
			<td>44</td>
		</tr>
		<tr class="example-row">
			<td>20</td>
			<td>60</td>
			<td>60</td>
			<td>3.6</td>
			<td>28</td>
		</tr>
		<tr class="example-row">
			<td>30</td>
			<td>70</td>
			<td>50</td>
			<td>7.3</td>
			<td>14</td>
		</tr>
		<tr class="example-row">
			<td>45</td>
			<td>80</td>
			<td>20</td>
			<td>8</td>
			<td>13</td>
		</tr>
	</table>
</div>

The limit of 8 means the player always has at least a year. The player gets an alert when a movement forms, and again at 50 and 75.

### What the player can do

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Answer</th>
			<th>What happens</th>
			<th>Cost</th>
		</tr>
		<tr class="example-row">
			<td>Concede</td>
			<td><p>The demand is met at once and the movement ends. Its groups lose 30 militancy</p></td>
			<td><p>10 legitimacy, and the approval of every group that rejects the demand</p></td>
		</tr>
		<tr class="example-row">
			<td>Negotiate</td>
			<td><p>One group leaves the movement, drops to 40 militancy, and can't rejoin this movement. It uses the normal negotiation event, so the player also gives something up</p></td>
			<td><p>Negotiation Power</p></td>
		</tr>
		<tr class="example-row">
			<td>Repress</td>
			<td><p>Pressure falls by 25, times 0.5 to 1.5 depending on the Internal Security law. Possible every 3 months</p></td>
			<td><p>5 legitimacy, and 5 militancy more for its groups</p></td>
		</tr>
		<tr class="example-row">
			<td>Ignore</td>
			<td><p>Nothing</p></td>
			<td><p>None</p></td>
		</tr>
	</table>
</div>

- A movement brings its own Negotiation Power: 30 at the start, then 5 × (0.5 + cohesion) a month. That is half of what a law gains, because movements last longer. The cost of talking uses militancy above 40 in place of points to the next level. A group with 15 strength and 70 militancy costs 45 at rigidity 50.
- Repression mostly buys time. Without real security services a large movement still breaks out. With average ones it is held back while legitimacy drains to nothing. Only a police state can crush one, and it comes out with much less legitimacy.

**Backing a movement.** The player can support a movement on purpose, at a heavy cost in legitimacy. It is the only way to force a change that the government will never pass. It costs 20 legitimacy, and 25 approval and amenability with every group in the government. Pressure then grows by 3 more a month, even above the limit of 8, and the player can't repress the movement.

### When pressure reaches 100

The result depends on how strong the movement is against the government, and on which side the Army takes.

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Army</th>
			<th width=140px>Movement</th>
			<th>Result</th>
		</tr>
		<tr class="example-row">
			<td>Joins the movement</td>
			<td>Any</td>
			<td>Coup, with little fighting</td>
		</tr>
		<tr class="example-row">
			<td>Loyal</td>
			<td>Strong</td>
			<td>Civil war</td>
		</tr>
		<tr class="example-row">
			<td>Loyal</td>
			<td>Weak</td>
			<td>Unrest and strikes</td>
		</tr>
	</table>
</div>

**Details:**

- **The Army joins** if it supports the demand (+20 or more) or its approval of the government is below 25. Otherwise it is loyal.
- **A movement is strong** at 40% or more of the two sides together: its weight ÷ (its weight + the ruling coalition's weight). The Army is left out of both. A movement of 30 against a government of 50 has 38% and causes unrest. One of 35 against 45 has 44% and starts a civil war.
- **Unrest and strikes** last 12 months, with lower stability and output. Pressure goes back to 50, so the problem isn't solved.
- **Independence** follows the same rules. Separatists fight for the states where their culture is the majority, and a subject fights its overlord.
- **Tribes and very small countries** have no civil wars. A strong movement replaces the chief or ruler instead.

### Afterwards

If the revolution wins, the player carries on as the new government, because the player is the soul of the state. In a civil war the player chooses a side.

**Details:**

- **The movement wins:** its demand is met, its groups form the government, any laws in progress are cancelled, legitimacy is set to 40 and rigidity falls by 20.
- **The government wins:** the movement's groups lose 40 militancy and half their strength, which returns over 5 years. Legitimacy rises by 10.
- No new movement forms for 3 years after an outbreak or a concession, except one for independence.
- **The AI** concedes if its own groups don't reject the demand, represses if its Internal Security law is harsh, and negotiates otherwise. It never backs a movement.

If the player's side loses a civil war, it is a normal HOI4 defeat. Otherwise choosing a side wouldn't matter.

## 7. Build plan

### Build order

Design is finished first. Then:

1. Interest groups, calculated for display only. Built, except for the last check.
2. Parties, coalitions and elections, also for display only. Built, except for the player's choices. The link to HOI4's own ideologies still has to be decided.
3. Opinions on laws, and debates.
4. National values, executive orders and revolutions.
5. The AI, then every country.

Each step is tried on the USA, Britain, Prussia and Russia before the rest.

### Plan for build step 1

The game works out every interest group each month and shows the result. Nothing else in the game reads it, so it can't change a playthrough.

**What the player sees at the end:** the groups of the country, with popularity, strength, approval, amenability, militancy and traits, and a tooltip that says where each number comes from.

#### 1. Fill in the missing numbers (done)

Drafted in [Numbers behind the formulas](#numbers-behind-the-formulas) and tested on seven countries. The four test countries start with the traits in the [example list](#example-starting-traits).

#### 2. Put the design into the game's files (done)

- [A script](#turning-this-document-into-game-data) reads the views, traits, unlocking techs and number tables from this document and writes them as game data. This document stays the only place to edit them.
- A group counts as unlocked when the country has its tech, the way laws already work. The `ig_<group>_unlocked` modifiers stay as a second way in, for events and national spirits. No tech gives them yet.
- The six contextual groups appear and disappear with the conditions in [Contextual groups](#contextual-groups).

#### 3. Calculate the groups (done)

1. **At the start of a game:** every value begins at its target, so nothing drifts in the first months.
2. **Each month:** rigidity, consciousness, popularity, strength, amenability and militancy, in that order.
3. **When a law or trait changes:** the average view, and approval's target with it. Approval then moves toward it monthly.

It uses the class figures the economy already works out each month, so it runs after them. The effects and variables are in the [script reference](#interest-groups).

Tested in the economy simulator: 332 countries at the start of 1857 match a separate calculation, and so does the first month's movement. Not tested in the game itself yet.

#### 4. Show them (done)

The Overview screen has an Interest Groups view: a bar with every group by strength or popularity, a list that can be sorted and filtered, and the open group with its traits, the laws it likes and dislikes, and what each of its numbers is made of. [How the screen works](#the-overview-screen) is in the script reference.

- Hovering over a group shows its type, all its numbers and its **stances**: up to three laws in force it likes most, then up to three it dislikes most. Hovering over a trait lists every law it changes the view of.
- The Parties view, the three coalition sections and Coalition Cohesion came with [build step 2](#plan-for-build-step-2).

Tested in the economy simulator and in a preview, and looked at in the game once (2026-12-31). The fixes from that check still need another look in the game.

#### 5. Check it

- The game's numbers must match the test outside the game for the USA, Britain, Prussia and Russia. Then it is switched on for every country.
- The four countries should look like themselves. For example, landowners and the monarchy are strong in Russia, and capitalists in Britain.
- The extra time per month is measured with all countries on.

#### Left out until later steps

- **No parties or government**, so no group got approval or militancy from them. Since build step 2 they count.
- **Legitimacy stays as it is now.** It already changes stability, corruption and tax efficiency, and moves toward 60 for almost everyone. The new target is only shown next to it until step 4.
- **The old party code is not touched**, and neither are focuses, events and decisions.

### Plan for build step 2

The game gives every country its parties, holds elections and forms governments, and the Overview screen shows them. It is still for display only. HOI4's own parties, elections and ideologies don't know about it.

#### 1. Parties (done)

- A country starts with the parties from its setup, or else with every [default party](#default-parties) that has a group. The rest of the groups join by the rules in [Parties](#3-parties), and those that fit nowhere are independent.
- Groups only change parties when there is a vote: an election, or 1 January in countries without elections. A group that is new goes to the party it is a root group of, or is independent until then.
- [Marginalized groups](#marginalized-groups) come from the country's setup, and from Only Underground, which bans by itself. The rest waits for its events.

#### 2. Elections and seats (done)

- Seats come from the votes that were cast, so turnout matters, and from the Election Integrity law. Without elections they equal strength and change on 1 January.
- The first elections are in May 1859 in Britain, November 1858 in Prussia and November 1860 in the USA. Their setups choose the month, counted from the start of the game. Britain's real election began on 28 April 1859, and votes are held on the first of a month. Its seats at the start stand for the election of April 1857. In other countries the first election comes after two, three or four years, so that they don't all come at once.

#### 3. Governments and cohesion (done)

- Governments form, lose partners and fall as described in [How a coalition forms](#how-a-coalition-forms) and [Coalition Cohesion](#coalition-cohesion).
- **For now players get the same government the AI would take**, the one with the highest base cohesion.
- Approval and militancy now count who governs, who doesn't and who is banned.

#### 4. The Parties view (done)

- It is the view the Overview screen opens with. A button switches to the Interest Groups view.
- The bar has a section for the ruling coalition, the opposition and the marginalized groups, with the parties on top and their groups below.
- Parties and coalitions have tooltips like those of the groups, and a click on a party opens its panel. [How the screen works](#the-overview-screen) is in the script reference.

#### What came out

<div>
	<table >
		<tr class="example-header">
			<th>Country</th>
			<th>Government in 1857</th>
			<th>Seats</th>
			<th>Cohesion</th>
			<th>Others</th>
		</tr>
		<tr class="example-row">
			<td>USA</td>
			<td>Democrats, a minority government</td>
			<td>35.9%</td>
			<td>80</td>
			<td>The Republicans are their rivals. The American and Anti-Federal parties are marginalized by the country's setup</td>
		</tr>
		<tr class="example-row">
			<td>Britain</td>
			<td>Whigs alone</td>
			<td>50.9%</td>
			<td>100</td>
			<td>The Conservatives are their rivals, and the Independent Irish Party is marginalized by the country's setup. To look at again after the economy is rebalanced</td>
		</tr>
		<tr class="example-row">
			<td>Prussia</td>
			<td>Monarchists, with the National, Reactionary and Fundamentalist parties and the Military Junta</td>
			<td>51.3%</td>
			<td>40</td>
			<td></td>
		</tr>
		<tr class="example-row">
			<td>Russia</td>
			<td>House of Romanov, with the Conservatives</td>
			<td>99.6%</td>
			<td>44</td>
			<td>Liberals, Peasants' Party and Tribalists are banned</td>
		</tr>
		<tr class="example-row">
			<td>Brazil</td>
			<td>House of Braganza alone</td>
			<td>56%</td>
			<td>100</td>
			<td></td>
		</tr>
	</table>
</div>

Of all countries, 120 start with one party in government, 123 with two and 87 with more. The USA, Denmark, the Cape Colony and Oromo have a minority government.

Tested in the economy simulator: at the start of 1857, the parties, bans and governments of 330 countries match a separate calculation. It ran for 24 months, and for 7 months with forced elections, collapses and law changes. The screen was checked in a preview. **Nothing in this step has been tested in the game itself yet.** It needs a full restart and a new game.

#### Left for a later part

- **The player's choices:** the event with up to three coalitions, the three-month alert before an election, and calling a snap election.
- **Party treasuries and campaigns.** The design has no numbers for them yet.
- **Events that marginalize a group**, or lift the mark.
- **Legitimacy from a coalition** and from elections. It comes with step 4, like the rest of legitimacy.
- **HOI4's own ideologies:** how a government sets the ruling party and ideology that the rest of the game sees. On hold for now.

### Open questions

- How a government of this system should set HOI4's own ruling party and ideology. On hold for now.
- Which other countries should start with Supernationalists. On hold for now.

### Left for later

- Another pass over the [views of each group](#appendix-a-views-of-each-group), and traits for the seven categories without one.
- Overriding a head of state's veto with two thirds of the seats.
- Parties merging.
- Asking a group not to change parties during the three-month alert, at a cost in amenability.

## 8. Script reference

This chapter will list the scripted effects, triggers and modifiers of the system as they are coded.

Attempting to use a scripted effect in the wrong scope may result in weird and unintended effects that can break the system. Please don't do that.

Presume by default that tooltips are done for you. Also, all temp variables used by these scripted effects will be reset to 0 after firing the effect.

### Turning this document into game data

After changing one of the tables below, run this from the repo's root folder and start a new game:

```
python toi/documentation/scripts/generate_interest_groups.py
```

With `--check` it changes nothing and only says which files are out of date.

<div>
	<table >
		<tr class="example-header">
			<th>What it reads here</th>
			<th>Where it goes</th>
		</tr>
		<tr class="example-row">
			<td><a href="#appendix-a-views-of-each-group">Appendix A</a>, <a href="#appendix-b-trait-list">Appendix B</a>, <a href="#unlocking-groups">Unlocking groups</a>, <a href="#class-appeal">Class appeal</a>, and the weights and voting rights under <a href="#strength">Strength</a></td>
			<td><i>common/scripted_effects/_internal_politics_ig_data.txt</i>. The top of that file lists every variable</td>
		</tr>
		<tr class="example-row">
			<td><a href="#strength-modifiers-from-laws">Strength modifiers from laws</a></td>
			<td>The laws in <i>common/ideas/_internal_politics_tokens.txt</i></td>
		</tr>
		<tr class="example-row">
			<td><a href="#example-starting-traits">Example starting traits</a></td>
			<td>The end of <i>eoanbr_history_1857</i></td>
		</tr>
		<tr class="example-row">
			<td><a href="#default-parties">Default parties</a> and the <a href="#policies">policies</a></td>
			<td><i>_internal_politics_ig_data.txt</i>, with the color and the length of the name of each party for the Overview screen</td>
		</tr>
		<tr class="example-row">
			<td>Names of traits, and what each one changes (for its tooltip)</td>
			<td><i>eoanbr_tokens.txt</i>, <i>internal_politics_l_english.yml</i> and <i>internal_politics_scripted_localisation.txt</i></td>
		</tr>
	</table>
</div>

- In the rows for laws, starting traits and names it only changes the lines between `BEGIN GENERATED INTEREST GROUPS` and `END GENERATED INTEREST GROUPS`. Don't edit those by hand.
- If something doesn't add up, such as a misspelled law, a law listed twice or two opposite traits on one group, it lists every problem and writes nothing.
- Laws, groups and techs are matched by the names the game shows, so rename them in both places.
- The views of the four [policies](#policies) only count for how well groups fit together, because the game doesn't have the policies yet.
- The other formulas, such as institutional position and situation, are not read from here. They become part of the code that calculates the groups.

### Scripted Effects

#### Interest groups

The effects are at the top of *common/scripted_effects/_internal_politics_effects.txt*. `ig_monthly` works out every group of a country. It runs once at the start of a game and then each month, right after the economy. Content must not call it.

Content can call these in a country's scope. `ig_temp` is the token of a group and `trait_temp` the token of a trait:

<div>
	<table >
		<tr class="example-header">
			<th>Effect</th>
			<th>What it does</th>
			<th>Set first</th>
		</tr>
		<tr class="example-row">
			<td><i>ig_add_trait</i></td>
			<td>Gives a group a trait, and takes away the ones it can't be combined with</td>
			<td><i>ig_temp</i>, <i>trait_temp</i></td>
		</tr>
		<tr class="example-row">
			<td><i>ig_remove_trait</i></td>
			<td>Takes a trait away</td>
			<td><i>ig_temp</i>, <i>trait_temp</i></td>
		</tr>
		<tr class="example-row">
			<td><i>ig_add_group</i></td>
			<td>Gives the country a group from the next month on, whatever its techs and situation. The only way to get Supernationalists</td>
			<td><i>ig_temp</i></td>
		</tr>
		<tr class="example-row">
			<td><i>ig_remove_group</i></td>
			<td>Takes that back. The group then only stays if the country has it by itself</td>
			<td><i>ig_temp</i></td>
		</tr>
		<tr class="example-row">
			<td><i>ig_change_amenability</i></td>
			<td>Raises or lowers amenability. It drifts back over time</td>
			<td><i>ig_temp</i>, <i>x_temp</i></td>
		</tr>
		<tr class="example-row">
			<td><i>ig_change_climate</i></td>
			<td>Makes a group more or less attractive in the whole world, between half and double. Works in any scope and drifts back over time</td>
			<td><i>ig_temp</i>, <i>x_temp</i></td>
		</tr>
		<tr class="example-row">
			<td><i>political_shock</i></td>
			<td>Lowers rigidity at once and starts the quiet years again</td>
			<td><i>x_temp</i>: how much rigidity it costs</td>
		</tr>
		<tr class="example-row">
			<td><i>political_war_lost</i></td>
			<td>A shock of 15, and five years in which Monarchists lose followers to the radicals</td>
			<td>Nothing</td>
		</tr>
	</table>
</div>

They have no tooltips yet, so describe what they do in the event or decision itself.

**Shocks the game notices by itself:** a government default, a banking crisis, and a capitulation (as a lost war). Everything else that should count as a shock has to call `political_shock`: revolutions, coups, and wars that end without a capitulation.

What each country stores. A name that ends in `@` is followed by the token of a group or a class, and most have a second variable that ends in `_target@`:

<div>
	<table >
		<tr class="example-header">
			<th>Variable</th>
			<th>What it is</th>
		</tr>
		<tr class="example-row">
			<td><i>ig_active</i></td>
			<td>The groups the country has (array)</td>
		</tr>
		<tr class="example-row">
			<td><i>ig_popularity@</i>, <i>ig_strength@</i>, <i>ig_position@</i></td>
			<td>Percentages. Popularity and strength add up to 100 over all groups, and position over the institutional ones</td>
		</tr>
		<tr class="example-row">
			<td><i>ig_approval@</i>, <i>ig_amenability@</i>, <i>ig_militancy@</i></td>
			<td>0 to 100</td>
		</tr>
		<tr class="example-row">
			<td><i>ig_view_average@</i>, <i>ig_living@</i></td>
			<td>The two parts of approval: the average view of the laws, and living conditions</td>
		</tr>
		<tr class="example-row">
			<td><i>ig_traits@</i></td>
			<td>The traits of a group (array)</td>
		</tr>
		<tr class="example-row">
			<td><i>pops_consciousness@</i></td>
			<td>Consciousness of a class</td>
		</tr>
		<tr class="example-row">
			<td><i>political_rigidity</i>, <i>political_quiet_months</i></td>
			<td>Rigidity, and the months since the last shock</td>
		</tr>
		<tr class="example-row">
			<td><i>political_legitimacy_group_target</i></td>
			<td>The new target for legitimacy. Nothing uses it yet</td>
		</tr>
	</table>
</div>

#### Parties and governments

They are in the same file, under *PARTIES AND GOVERNMENTS*. `parties_monthly` does everything for a country, as part of `ig_monthly`. Content must not call it.

Content can call these in a country's scope:

<div>
	<table >
		<tr class="example-header">
			<th>Effect</th>
			<th>What it does</th>
			<th>Set first</th>
		</tr>
		<tr class="example-row">
			<td><i>party_add_rivals</i></td>
			<td>Makes two parties rivals, which never share a government. It counts from the next government on</td>
			<td><i>party_temp</i>, <i>party_temp2</i></td>
		</tr>
		<tr class="example-row">
			<td><i>party_remove_rivals</i></td>
			<td>Takes that back</td>
			<td><i>party_temp</i>, <i>party_temp2</i></td>
		</tr>
		<tr class="example-row">
			<td><i>politics_set_election</i></td>
			<td>Moves the next election. Only where there are elections</td>
			<td><i>months_temp</i>: in how many months</td>
		</tr>
	</table>
</div>

What each country stores. An *actor* is a party or an independent group, which uses the group's own token:

<div>
	<table >
		<tr class="example-header">
			<th>Variable</th>
			<th>What it is</th>
		</tr>
		<tr class="example-row">
			<td><i>parties_array</i></td>
			<td>The parties (array)</td>
		</tr>
		<tr class="example-row">
			<td><i>interest_groups@&lt;party&gt;</i>, <i>party_roots@&lt;party&gt;</i></td>
			<td>Its groups, and those that never leave it (arrays)</td>
		</tr>
		<tr class="example-row">
			<td><i>party_lead@&lt;party&gt;</i></td>
			<td>The group that leads it</td>
		</tr>
		<tr class="example-row">
			<td><i>popularity@</i>, <i>strength@</i>, <i>seats@&lt;actor&gt;</i></td>
			<td>Percentages</td>
		</tr>
		<tr class="example-row">
			<td><i>party_fit@&lt;actor&gt;</i></td>
			<td>Its fit with the leading party, 0 to 100</td>
		</tr>
		<tr class="example-row">
			<td><i>party_coalition@&lt;actor&gt;</i></td>
			<td>1 ruling coalition, 2 opposition, 3 marginalized</td>
		</tr>
		<tr class="example-row">
			<td><i>parties@token:ruling_coalition</i>, <i>oppositional_parties</i>, <i>marginalized_parties</i></td>
			<td>The actors in each (arrays)</td>
		</tr>
		<tr class="example-row">
			<td><i>marginalized@&lt;actor&gt;</i></td>
			<td>1 if the setup or an event marked it, 2 if Only Underground bans it</td>
		</tr>
		<tr class="example-row">
			<td><i>ig_party@</i>, <i>ig_seats@</i>, <i>ig_coalition@&lt;group&gt;</i></td>
			<td>The party, seats and coalition of a group</td>
		</tr>
		<tr class="example-row">
			<td><i>ruler_group</i></td>
			<td>The group the head of state belongs to. The country's setup can choose it</td>
		</tr>
		<tr class="example-row">
			<td><i>government_leader</i>, <i>government_seats</i>, <i>government_minority</i></td>
			<td>The actor that leads, the government's seats, and 1 if it has no majority</td>
		</tr>
		<tr class="example-row">
			<td><i>political_cohesion</i>, <i>political_cohesion_target</i></td>
			<td>Coalition Cohesion, 0 to 100</td>
		</tr>
		<tr class="example-row">
			<td><i>politics_next_vote</i></td>
			<td>Months until the next election, or until January without elections. The setup can choose the first one</td>
		</tr>
	</table>
</div>

#### The Overview screen

It only works for human players, and only while the internal politics tab is open. `ig_ui_refresh` works out everything it shows when the tab opens, and again each month after `ig_monthly`. Clicks only redo their own part. Content must not call any of these.

<div>
	<table >
		<tr class="example-header">
			<th>Variable</th>
			<th>What it is</th>
			<th>After changing it, call</th>
		</tr>
		<tr class="example-row">
			<td><i>ig_ui_sort</i>, <i>ig_ui_sort_asc</i></td>
			<td>The column the list is sorted by (1 kind of group, 2 popularity, 3 strength, 4 approval, 5 militancy, 6 amenability), and 1 for lowest first</td>
			<td><i>ig_ui_rows_update</i>. The column headers use <i>ig_ui_set_sort</i>, which does both</td>
		</tr>
		<tr class="example-row">
			<td><i>ig_ui_mode</i></td>
			<td>0 Parties, 1 Interest Groups</td>
			<td>Set it with <i>ig_ui_set_mode</i></td>
		</tr>
		<tr class="example-row">
			<td><i>ig_ui_filter</i>, <i>ig_ui_filter_party</i></td>
			<td>0 everyone, 1 ruling coalition, 2 opposition, 3 marginalized. The second is the token of a party or independent group, or 0</td>
			<td>The cards use <i>ig_ui_open_card</i>, which does everything</td>
		</tr>
		<tr class="example-row">
			<td><i>ig_ui_bar</i></td>
			<td>What the bar and the cards show: 0 strength, 1 popularity</td>
			<td>Set it with <i>ig_ui_set_bar</i></td>
		</tr>
		<tr class="example-row">
			<td><i>ig_ui_group</i></td>
			<td>The token of the open group</td>
			<td>Set it with <i>ig_ui_open_group</i>, which redoes the bar and the panel</td>
		</tr>
		<tr class="example-row">
			<td><i>ig_ui_party</i></td>
			<td>The token of the open party, 0 while a group is open</td>
			<td>Set it with <i>ig_ui_open_party</i></td>
		</tr>
	</table>
</div>

- **Redrawing:** the game only redraws the screen when `ig_ui_dirty` changes. Otherwise it would redraw about a thousand parts every hour. The effects above already change it. Anything else that changes what the screen shows must add 1 to it too.
- **What a trait changes** comes from the texts `it_<trait>_views`, which the [script](#turning-this-document-into-game-data) writes from Appendix B.
- **What the numbers are made of** is only stored for human players (`ig_class_followers@`, `ig_voice@`). A country taken over during a game shows the classes behind popularity, and the parts of strength, from the next month on.
- **Colors** are pictures: *ig_colors_bar.dds* and *ig_colors_chip.dds* in *gfx/interface/country_interface/internal_politics*, one color for each group in the order of `global.ig_array`, and after them the 32 party colors. A new group needs a color in both.
- **Icons of the groups** are in *ig_icons_small.dds* (18 pixels) and *ig_icons_big.dds* (30 pixels) in the same folder, in the same order as the colors. A new group needs one in both. On the bar an icon shows where the group has at least 4 steps of 5 pixels.
- **Names of parties on the bar** only show where they fit. The script writes `global.party_label_slots@`, which says how many steps each name needs. For independent groups it is `global.ig_label_slots@` in `ig_constants_setup`, so change that when a group is renamed.
- **Hiding parts:** the game ignores the `_visible` triggers of containers. They only work on icons, buttons and texts. The boxes of the open panel are therefore lists with one entry or none (`ig_ui_group_boxes` and `ig_ui_party_boxes`).

#### How often each part runs

- **Every month:** rigidity, consciousness, popularity, strength, approval, amenability and militancy. Also cohesion, and the popularity and strength of parties.
- **At an election, or on 1 January without elections:** which party each group is in, seats, and a new government.
- **When Governance Principles, Role of Legislature, Political Parties or Election Cycles change:** a new government. A country that starts to hold elections has its first one three months later.
- **Every three months, or each month for players:** how well the partners in a government fit together.
- **Every three months, or at once when a law changes:** which groups exist, the shares of minorities, and the religion of the Clergy and Moralists. A new tech can therefore take up to three months to bring its group. A third of the countries take their turn each month.
- **When a law or trait changes:** the average views.

#### Details the design left open

- **Contextual groups** appear at 5% of the population and go again below 4%, so they don't flicker.
- **The short list** of a small country goes back to the full one at 80,000 people once it has been above 100,000, for the same reason.
- **Falling living conditions:** wealth is compared with its own level of about a year ago. A drop of less than 1% doesn't count.
- **Supernationalists** start in 30 countries: those with a German or Italian primary culture, Monaco included, and Schleswig-Holstein, whose people are mostly German. The list is near the end of <i>eoanbr_history_1857</i>. Countries with the short list have the group too.
- **Turnout** is the part of those who may vote that does: 10% + 80% × (consciousness ÷ 100)². That is 10% at a consciousness of 0, 30% at 50 and 90% at 100, so few people vote in the early game. In 1857 about half of the American workers vote, and a fifth of the Prussian ones.
- **Fit between parties** uses the views of their groups without traits. Views of the four policies count.
- **Root groups** of a party made by a country's setup are the groups it starts with, unless the setup fills `party_roots@` itself, as Britain's does.
- **The first elections** of countries whose setup doesn't choose a month come after 24, 36 or 48 months.
- **A partner that left a government** can't come back before the next vote.

### Scripted Triggers

### Scripted Localisation

### Modifiers

Laws, spirits and anything else that takes country modifiers can change the strength and popularity of groups. `<group>` is a group's token, such as `ig_army`, and these exist for all 35:

<div>
	<table >
		<tr class="example-header">
			<th>One group</th>
			<th>Every institutional group</th>
			<th>Every ideological group</th>
			<th>What it does</th>
		</tr>
		<tr class="example-row">
			<td><i>&lt;group&gt;_strength_modifier</i></td>
			<td><i>ig_institutional_strength_modifier</i></td>
			<td><i>ig_ideological_strength_modifier</i></td>
			<td>Adds points: 5 is 5 points of strength</td>
		</tr>
		<tr class="example-row">
			<td><i>&lt;group&gt;_strength_factor</i></td>
			<td><i>ig_institutional_strength_factor</i></td>
			<td><i>ig_ideological_strength_factor</i></td>
			<td>Multiplies: 0.25 is +25%</td>
		</tr>
		<tr class="example-row">
			<td><i>&lt;group&gt;_popularity_modifier</i></td>
			<td><i>ig_institutional_popularity_modifier</i></td>
			<td><i>ig_ideological_popularity_modifier</i></td>
			<td>Adds points: 5 is 5 points of popularity</td>
		</tr>
		<tr class="example-row">
			<td><i>&lt;group&gt;_popularity_factor</i></td>
			<td><i>ig_institutional_popularity_factor</i></td>
			<td><i>ig_ideological_popularity_factor</i></td>
			<td>Multiplies: 0.25 is +25%</td>
		</tr>
	</table>
</div>

The coalitions have the same four. They count for every group in the coalition, independent ones included:

<div>
	<table >
		<tr class="example-header">
			<th>Ruling coalition</th>
			<th>Opposition</th>
			<th>Marginalized groups</th>
		</tr>
		<tr class="example-row">
			<td><i>ruling_coalition_strength_modifier</i></td>
			<td><i>opposition_coalition_strength_modifier</i></td>
			<td><i>marginalized_parties_strength_modifier</i></td>
		</tr>
		<tr class="example-row">
			<td><i>ruling_coalition_strength_factor</i></td>
			<td><i>opposition_coalition_strength_factor</i></td>
			<td><i>marginalized_parties_strength_factor</i></td>
		</tr>
		<tr class="example-row">
			<td><i>ruling_coalition_popularity_modifier</i></td>
			<td><i>opposition_coalition_popularity_modifier</i></td>
			<td><i>marginalized_parties_popularity_modifier</i></td>
		</tr>
		<tr class="example-row">
			<td><i>ruling_coalition_popularity_factor</i></td>
			<td><i>opposition_coalition_popularity_factor</i></td>
			<td><i>marginalized_parties_popularity_factor</i></td>
		</tr>
	</table>
</div>

```
result = (value + all its points) × (1 + all its percentages)      (at least 0, and the percentages at least × 0.1)
```

- Afterwards all groups are scaled to add up to 100% again, so a group gains a little less than the modifier says.
- **Strength** changes with the next monthly update. **Popularity** changes where the group is heading, and it moves there by 2% to 8% of the gap a month.
- **A type's or coalition's modifier counts for each of its groups in full.** With 10 institutional groups, `ig_institutional_strength_modifier = 2` adds 20 points before scaling, 2 for each. Contextual groups count as ideological, except Foreign Interests.
- **Company lobbying** isn't one of these. It adds to a group's points of [institutional position](#institutional-position).

## Appendix A: Views of each group

This is the first full version, good enough to build with, and it will get another pass later. It covers all 334 laws and the four budget doctrines. Rows follow the order of `_internal_politics_tokens.txt`, with the four policies last. The **0** column lists the laws a group has no feelings about in a category it cares about. The categories where it is indifferent to every law are listed under its table.

### Views: Institutional groups

<details>
<summary><b>Monarchists</b>: crown, church, rank and an officer class of nobles (22 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>Monarchy</td>
			<td>Social Monarchy</td>
			<td>Theocracy</td>
			<td>Chiefdom, Corporate State, Stratocracy</td>
			<td>Republic, Council Republic, AI Governance</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>Autocracy</td>
			<td>Oligarchy, Landed Voting</td>
			<td>Wealth Voting</td>
			<td>Single-Party State, Technocracy, Census Voting</td>
			<td>Universal Suffrage, Direct Democracy, Anarchy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Role of the Legislature</td>
			<td>–</td>
			<td>–</td>
			<td>Executive Legislation</td>
			<td>Consultative Assembly, Crown in Council</td>
			<td>Rationalized Parliament</td>
			<td>Separation of Powers</td>
			<td>Parliamentary Government, Directoral Government, Party-State Assembly</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Centralization</td>
			<td>–</td>
			<td>–</td>
			<td>Centralized</td>
			<td>–</td>
			<td>Confederation, Devolved</td>
			<td>Fragmented</td>
			<td>Decentralized</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Citizenship</td>
			<td>–</td>
			<td>–</td>
			<td>Subjecthood</td>
			<td>National Supremacy, Cultural Exclusion</td>
			<td>Ethnostate, Racial Segregation, Cosmopolitanism</td>
			<td>Multiculturalism</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Religious Acceptance</td>
			<td>–</td>
			<td>–</td>
			<td>State Religion</td>
			<td>Freedom of Conscience</td>
			<td>–</td>
			<td>Separation of Church and State, Secularism</td>
			<td>State Atheism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Political Parties</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Only Underground, Harassment</td>
			<td>Patronage Politics, Non-Secret Ballots</td>
			<td>Secret Ballots</td>
			<td>Non-Partisan Commissions</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Election Cycles</td>
			<td>–</td>
			<td>–</td>
			<td>No Elections</td>
			<td>Snap Elections</td>
			<td>Term and Snap Elections</td>
			<td>Term Elections</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Anti-Corruption</td>
			<td>–</td>
			<td>–</td>
			<td>Gifts and Graft</td>
			<td>–</td>
			<td>Bribery Laws</td>
			<td>Anti-Corruption Agency</td>
			<td>Independent Inquiries</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Jingoism, Flexible Policy, Just War Doctrine</td>
			<td>Ideological Interventionism, Collective Security, Armed Neutrality</td>
			<td>Ultramilitarism, Pacifism</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Army Model</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Feudal Levies, Professional Army</td>
			<td>Tribal Levies, National Militia</td>
			<td>Private Military</td>
			<td>Abolished Army</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Conscription Model</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Inherited Service, Service by Requirement, Limited Conscription, Impressment</td>
			<td>No Conscription, Scraping the Barrel</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Officer Composition</td>
			<td>–</td>
			<td>–</td>
			<td>Aristocratic Officers</td>
			<td>Military Caste, Purchased Commissions</td>
			<td>Professional Officers</td>
			<td>–</td>
			<td>Politicized Officers, Elected Officers</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Navy Model</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Diplomatic Fleet, Capital Fleet</td>
			<td>Merchant Fleet, Raiding Fleet, Coastal Defense</td>
			<td>No Permanent Navy</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>Serfdom, Estate Society</td>
			<td>Caste System</td>
			<td>Stratified Society</td>
			<td>Meritocracy</td>
			<td>Affirmative Action</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Corporate Affairs</td>
			<td>–</td>
			<td>–</td>
			<td>Royal Monopolies</td>
			<td>State Enterprises Only</td>
			<td>Industry Titans, Non-Interference, Anti-Trust Regulation, Consumer Protection</td>
			<td>Stakeholder Corporations</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Bureaucracy</td>
			<td>–</td>
			<td>–</td>
			<td>Hereditary, Appointments</td>
			<td>Patronage</td>
			<td>Venal Offices</td>
			<td>Examinations, Managerial</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Religious Schools, Elite Schools</td>
			<td>Informal Schooling, Private Schools, Public Schools</td>
			<td>Subsidized Tertiary, Universal Education</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Policing</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Dedicated Police Force, Paramilitary Police</td>
			<td>Local Police Force</td>
			<td>Communal Policing, Private Police</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Internal Security</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Regional Bailiffs, Domestic Intelligence, Secret Police</td>
			<td>National Guard, Police State</td>
			<td>No Home Affairs, Guaranteed Liberties</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Criminal Justice</td>
			<td>–</td>
			<td>–</td>
			<td>Arbitrary Justice, Severe Punishments</td>
			<td>Political Incarceration, Penal Labor</td>
			<td>Penitentiary System, Penal Correction</td>
			<td>Criminal Rehabilitation</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>Censorship</td>
			<td>Socially Regulated, Outlawed Dissent</td>
			<td>–</td>
			<td>Right of Assembly</td>
			<td>Protected Speech</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Paternalist</td>
			<td>Order First</td>
			<td>Night-Watchman State</td>
			<td>Welfare State</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Armed Peace, Rearmament</td>
			<td>Peacetime</td>
			<td>Demobilised, Total War</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Trade, Foreign Direct Investment, Migration, Colonization, Personal Taxation, Asset Taxation, Taxation Level, Economic System, Monetary System, Financial System, Property Law, Industrial Policy, Regulatory Structure, Labor Associations, Work Hours, Worker Protections, Financial Regulations, Commodity Regulations, Environmental Protection, Land Development, Healthcare, Welfare, Pensions, Housing, Research System, Judicial Composition, Women's Rights, Child Growth, Slavery, Insolvency Law, Drug Regulations, Weapon Ownership, Fiscal Management (policy), Economic Development (policy).

</details>

<details>
<summary><b>Landowners</b>: land, rents, rank, low taxes on property, and votes for those who own it (32 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Monarchy, Theocracy</td>
			<td>Chiefdom, Republic, Corporate State, Social Monarchy, Stratocracy</td>
			<td>–</td>
			<td>Council Republic, AI Governance</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>Landed Voting</td>
			<td>Autocracy, Oligarchy, Wealth Voting</td>
			<td>–</td>
			<td>Single-Party State, Census Voting</td>
			<td>Technocracy, Universal Suffrage, Direct Democracy, Anarchy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Role of the Legislature</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Consultative Assembly, Crown in Council, Parliamentary Government</td>
			<td>Executive Legislation, Separation of Powers, Rationalized Parliament</td>
			<td>Directoral Government</td>
			<td>Party-State Assembly</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Centralization</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Decentralized, Fragmented, Confederation</td>
			<td>Devolved</td>
			<td>Centralized</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Citizenship</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Subjecthood, National Supremacy, Racial Segregation, Cultural Exclusion</td>
			<td>Ethnostate</td>
			<td>Cosmopolitanism</td>
			<td>Multiculturalism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Religious Acceptance</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>State Religion, Freedom of Conscience</td>
			<td>Separation of Church and State</td>
			<td>Secularism</td>
			<td>State Atheism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Political Parties</td>
			<td>–</td>
			<td>–</td>
			<td>Harassment</td>
			<td>Patronage Politics</td>
			<td>Only Underground, Non-Secret Ballots</td>
			<td>Secret Ballots</td>
			<td>Non-Partisan Commissions</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Anti-Corruption</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Gifts and Graft, Bribery Laws</td>
			<td>Independent Inquiries, Anti-Corruption Agency</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Army Model</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Feudal Levies, National Militia</td>
			<td>Professional Army, Private Military</td>
			<td>Tribal Levies</td>
			<td>Abolished Army</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Officer Composition</td>
			<td>–</td>
			<td>–</td>
			<td>Aristocratic Officers, Purchased Commissions</td>
			<td>–</td>
			<td>Military Caste</td>
			<td>Professional Officers</td>
			<td>Politicized Officers, Elected Officers</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Trade</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Mercantilism, Protectionism, Export Oriented</td>
			<td>Strategic Controls, Free Trade</td>
			<td>Autarky, State Controlled Trade</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Migration</td>
			<td>–</td>
			<td>–</td>
			<td>Contract Labor</td>
			<td>Encouraged Immigration, No Migration Controls</td>
			<td>Regulated Migration, Quota Migration</td>
			<td>No Borders, Closed Borders, Deportation</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Personal Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>Poll Taxation</td>
			<td>No Personal Taxation, Class-Based</td>
			<td>–</td>
			<td>Proportional</td>
			<td>Graduated, Profit Expropriation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Asset Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>Yield Tithe</td>
			<td>No Asset Taxation</td>
			<td>–</td>
			<td>Land Assessment, Property Valuation</td>
			<td>Wealth Tax</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Taxation Level</td>
			<td>–</td>
			<td>–</td>
			<td>Low Taxation</td>
			<td>Minimal Taxation</td>
			<td>Moderate Taxation</td>
			<td>High Taxation</td>
			<td>Extreme Taxation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic System</td>
			<td>–</td>
			<td>–</td>
			<td>Customary Economy, Agrarian Economy</td>
			<td>Rentier Economy</td>
			<td>Extraction Economy, State Guided Capitalism</td>
			<td>Free Market Capitalism</td>
			<td>Market Socialism, Command Economy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>Serfdom</td>
			<td>Caste System, Estate Society</td>
			<td>Stratified Society</td>
			<td>Meritocracy</td>
			<td>Affirmative Action</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Property Law</td>
			<td>–</td>
			<td>–</td>
			<td>Customary Tenure</td>
			<td>Property Rights, Intellectual Property Protections</td>
			<td>Arbitrary Enforcement</td>
			<td>State Ownership and Leasing</td>
			<td>Cooperative Ownership</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Industrial Policy</td>
			<td>–</td>
			<td>–</td>
			<td>Agriculture Focus</td>
			<td>Extraction Focus</td>
			<td>No Focus, Services Focus</td>
			<td>Light Industry Focus, Heavy Industry Focus</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Labor Associations</td>
			<td>–</td>
			<td>–</td>
			<td>Guild System</td>
			<td>Combination Acts, Anti-Strike Laws</td>
			<td>Right To Associate, Union Protections, Corporatized Unions</td>
			<td>Factory Councils</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Commodity Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>No Commodity Regulations</td>
			<td>Quality Standards</td>
			<td>Production Quotas</td>
			<td>Price Controls</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Land Development</td>
			<td>–</td>
			<td>–</td>
			<td>Unregulated Development</td>
			<td>Urban Planning</td>
			<td>Building Codes</td>
			<td>Municipal Zoning</td>
			<td>State Directed Development, Growth Controls</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Bureaucracy</td>
			<td>–</td>
			<td>–</td>
			<td>Hereditary, Patronage</td>
			<td>Venal Offices</td>
			<td>Appointments</td>
			<td>Examinations</td>
			<td>Managerial</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>Elite Schools</td>
			<td>Informal Schooling, Religious Schools, Private Schools</td>
			<td>Public Schools</td>
			<td>Subsidized Tertiary</td>
			<td>Universal Education</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Welfare</td>
			<td>–</td>
			<td>–</td>
			<td>Charity Only</td>
			<td>Poor Laws</td>
			<td>–</td>
			<td>Income Security, Safety Net</td>
			<td>Welfare State, Universal Basic Income</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Policing</td>
			<td>–</td>
			<td>–</td>
			<td>Local Police Force</td>
			<td>Private Police</td>
			<td>Communal Policing, Dedicated Police Force, Paramilitary Police</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Internal Security</td>
			<td>–</td>
			<td>–</td>
			<td>Regional Bailiffs</td>
			<td>National Guard</td>
			<td>No Home Affairs, Guaranteed Liberties, Domestic Intelligence, Secret Police</td>
			<td>Police State</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Housing</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>No Public Housing, Housing Assistance, Housing Projects</td>
			<td>Social Housing</td>
			<td>State Housing</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Criminal Justice</td>
			<td>–</td>
			<td>–</td>
			<td>Severe Punishments</td>
			<td>Arbitrary Justice, Penal Labor</td>
			<td>Political Incarceration, Penitentiary System</td>
			<td>Penal Correction, Criminal Rehabilitation</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Women's Rights</td>
			<td>–</td>
			<td>–</td>
			<td>Legal Guardianship</td>
			<td>Enforced Patriarchy, Propertied Women</td>
			<td>–</td>
			<td>Women in the Workplace, Women's Suffrage</td>
			<td>Gender Equality, Gender Equity</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Child Growth</td>
			<td>–</td>
			<td>–</td>
			<td>Child Labor Allowed</td>
			<td>Child Soldiers Allowed, Restricted Child Labor</td>
			<td>–</td>
			<td>Compulsory Primary School</td>
			<td>Compulsory Secondary School, Compulsory Tertiary Education</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Insolvency Law</td>
			<td>–</td>
			<td>–</td>
			<td>Peonage</td>
			<td>Debtors' Prison</td>
			<td>Creditor Liquidation, Bankruptcy Discharge, Debt Restructuring</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic Development (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Laissez-Faire, Infrastructure First</td>
			<td>–</td>
			<td>Industrial Promotion</td>
			<td>Developmental State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Night-Watchman State, Order First, Paternalist</td>
			<td>–</td>
			<td>–</td>
			<td>Welfare State</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Election Cycles, Diplomacy, Conscription Model, Navy Model, Foreign Direct Investment, Colonization, Monetary System, Financial System, Regulatory Structure, Corporate Affairs, Work Hours, Worker Protections, Financial Regulations, Environmental Protection, Healthcare, Pensions, Research System, Judicial Composition, Speech, Slavery, Drug Regulations, Weapon Ownership, Fiscal Management (policy), Military Readiness (policy).

</details>

<details>
<summary><b>Bureaucrats</b>: central rule, good tax income, state direction and paid officials (32 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>Technocracy</td>
			<td>–</td>
			<td>Autocracy, Oligarchy, Landed Voting, Wealth Voting, Census Voting</td>
			<td>Universal Suffrage, Single-Party State</td>
			<td>Direct Democracy, Anarchy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Role of the Legislature</td>
			<td>–</td>
			<td>–</td>
			<td>Rationalized Parliament</td>
			<td>Consultative Assembly, Parliamentary Government</td>
			<td>Crown in Council, Separation of Powers</td>
			<td>Directoral Government, Executive Legislation, Party-State Assembly</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Centralization</td>
			<td>–</td>
			<td>–</td>
			<td>Centralized</td>
			<td>Devolved</td>
			<td>–</td>
			<td>Confederation</td>
			<td>Decentralized, Fragmented</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Anti-Corruption</td>
			<td>–</td>
			<td>–</td>
			<td>Gifts and Graft, Anti-Corruption Agency</td>
			<td>Bribery Laws</td>
			<td>Independent Inquiries</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>Flexible Policy</td>
			<td>Collective Security</td>
			<td>Armed Neutrality, Just War Doctrine, Ideological Interventionism, Jingoism, Pacifism</td>
			<td>–</td>
			<td>Ultramilitarism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Officer Composition</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Professional Officers</td>
			<td>Politicized Officers</td>
			<td>Military Caste, Aristocratic Officers, Purchased Commissions, Elected Officers</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Trade</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Mercantilism, Protectionism, Strategic Controls</td>
			<td>Autarky, Export Oriented, State Controlled Trade</td>
			<td>Free Trade</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Foreign Direct Investment</td>
			<td>–</td>
			<td>–</td>
			<td>Regulated Foreign Investment</td>
			<td>Capital Controls</td>
			<td>Foreign Investment Banned, FDI Encouraged</td>
			<td>–</td>
			<td>Foreign Concessions</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Migration</td>
			<td>–</td>
			<td>–</td>
			<td>Regulated Migration</td>
			<td>Quota Migration</td>
			<td>Encouraged Immigration, Contract Labor, Closed Borders, Deportation</td>
			<td>No Migration Controls</td>
			<td>No Borders</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Personal Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>Graduated</td>
			<td>Proportional</td>
			<td>Poll Taxation, Class-Based, Profit Expropriation</td>
			<td>–</td>
			<td>No Personal Taxation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Asset Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>Property Valuation</td>
			<td>Land Assessment</td>
			<td>Wealth Tax</td>
			<td>Yield Tithe</td>
			<td>No Asset Taxation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Taxation Level</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>High Taxation</td>
			<td>Moderate Taxation, Extreme Taxation</td>
			<td>Low Taxation</td>
			<td>Minimal Taxation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic System</td>
			<td>–</td>
			<td>–</td>
			<td>State Guided Capitalism</td>
			<td>–</td>
			<td>Agrarian Economy, Extraction Economy, Command Economy, Market Socialism</td>
			<td>Customary Economy, Rentier Economy</td>
			<td>Free Market Capitalism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Monetary System</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Mixed Standard, Pegged Currency</td>
			<td>Single Commodity Standard, Dual Commodity Standard, Fiat Standard</td>
			<td>–</td>
			<td>No Standard</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Financial System</td>
			<td>–</td>
			<td>–</td>
			<td>Independent Central Bank</td>
			<td>–</td>
			<td>Commercial Banking, Bank Nationalization, Central Bank Interference, Capital Markets</td>
			<td>–</td>
			<td>No Banking System, Free Banking</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>Meritocracy</td>
			<td>Stratified Society</td>
			<td>Estate Society</td>
			<td>Serfdom, Affirmative Action</td>
			<td>Caste System</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Property Law</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Property Rights</td>
			<td>Cooperative Ownership, Intellectual Property Protections, State Ownership and Leasing</td>
			<td>Arbitrary Enforcement, Customary Tenure</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Regulatory Structure</td>
			<td>–</td>
			<td>–</td>
			<td>Command and Control</td>
			<td>Management-Based, Responsive and Risk Based</td>
			<td>Performance-Based</td>
			<td>Incentive-Based</td>
			<td>Self-Regulation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Corporate Affairs</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Royal Monopolies, Anti-Trust Regulation, Consumer Protection</td>
			<td>Stakeholder Corporations</td>
			<td>Industry Titans, State Enterprises Only</td>
			<td>Non-Interference</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Labor Associations</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Anti-Strike Laws</td>
			<td>Guild System, Combination Acts, Right To Associate, Union Protections, Corporatized Unions</td>
			<td>Factory Councils</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Financial Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>Prudential Regulations, Investment Regulations</td>
			<td>Financial Disclosure</td>
			<td>Usury Laws</td>
			<td>–</td>
			<td>No Financial Regulations</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Commodity Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Quality Standards, Price Controls</td>
			<td>Production Quotas</td>
			<td>No Commodity Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Land Development</td>
			<td>–</td>
			<td>–</td>
			<td>State Directed Development</td>
			<td>Urban Planning, Building Codes</td>
			<td>Municipal Zoning, Growth Controls</td>
			<td>–</td>
			<td>Unregulated Development</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Bureaucracy</td>
			<td>–</td>
			<td>–</td>
			<td>Managerial</td>
			<td>Examinations</td>
			<td>Patronage, Appointments</td>
			<td>Hereditary, Venal Offices</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>Public Schools</td>
			<td>Subsidized Tertiary, Universal Education</td>
			<td>Religious Schools, Elite Schools, Private Schools</td>
			<td>–</td>
			<td>Informal Schooling</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Healthcare</td>
			<td>–</td>
			<td>–</td>
			<td>Universal Healthcare</td>
			<td>Mixed-System Healthcare, National Health Service</td>
			<td>–</td>
			<td>Charity Clinics, Private Healthcare</td>
			<td>Traditional Remedies</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Welfare</td>
			<td>–</td>
			<td>–</td>
			<td>Safety Net</td>
			<td>Income Security</td>
			<td>Poor Laws, Welfare State</td>
			<td>Universal Basic Income</td>
			<td>Charity Only</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Pensions</td>
			<td>–</td>
			<td>–</td>
			<td>Old-Age Pensions, Disability Pensions</td>
			<td>Public Servant Pensions</td>
			<td>Military Pensions</td>
			<td>–</td>
			<td>No Pensions</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Policing</td>
			<td>–</td>
			<td>–</td>
			<td>Dedicated Police Force</td>
			<td>–</td>
			<td>Local Police Force, Paramilitary Police</td>
			<td>Private Police</td>
			<td>Communal Policing</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Internal Security</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Domestic Intelligence</td>
			<td>Guaranteed Liberties, Regional Bailiffs, National Guard, Secret Police, Police State</td>
			<td>No Home Affairs</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Research System</td>
			<td>–</td>
			<td>–</td>
			<td>State Research Institutes</td>
			<td>Academic Societies, Research Councils, Mission Oriented Research</td>
			<td>Corporate Laboratories</td>
			<td>Uninstitutionalized, Independent Scholarship</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Criminal Justice</td>
			<td>–</td>
			<td>–</td>
			<td>Penitentiary System</td>
			<td>Penal Correction</td>
			<td>Severe Punishments, Criminal Rehabilitation, Penal Labor</td>
			<td>Political Incarceration</td>
			<td>Arbitrary Justice</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Fiscal Management (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Balanced Budget</td>
			<td>Debt Reduction, Expansionary, Steady Deficit</td>
			<td>–</td>
			<td>Austerity</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic Development (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Developmental State</td>
			<td>Infrastructure First, Industrial Promotion</td>
			<td>–</td>
			<td>–</td>
			<td>Laissez-Faire</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Paternalist, Welfare State</td>
			<td>Order First</td>
			<td>–</td>
			<td>Night-Watchman State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Peacetime</td>
			<td>–</td>
			<td>Armed Peace, Demobilised</td>
			<td>Rearmament</td>
			<td>Total War</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Governance Principles, Citizenship, Religious Acceptance, Political Parties, Election Cycles, Army Model, Conscription Model, Navy Model, Colonization, Industrial Policy, Work Hours, Worker Protections, Environmental Protection, Housing, Judicial Composition, Speech, Women's Rights, Child Growth, Slavery, Insolvency Law, Drug Regulations, Weapon Ownership.

</details>

<details>
<summary><b>Intelligentsia</b>: free speech, schools, research, secular government and merit (28 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Republic</td>
			<td>Monarchy, AI Governance</td>
			<td>Chiefdom, Council Republic, Corporate State, Social Monarchy</td>
			<td>Theocracy, Stratocracy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Technocracy, Wealth Voting, Census Voting</td>
			<td>Universal Suffrage, Direct Democracy</td>
			<td>Oligarchy, Landed Voting</td>
			<td>Single-Party State, Autocracy, Anarchy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Role of the Legislature</td>
			<td>–</td>
			<td>–</td>
			<td>Separation of Powers</td>
			<td>Parliamentary Government, Directoral Government</td>
			<td>Crown in Council, Rationalized Parliament</td>
			<td>Consultative Assembly</td>
			<td>Executive Legislation, Party-State Assembly</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Citizenship</td>
			<td>–</td>
			<td>–</td>
			<td>Cultural Exclusion</td>
			<td>Cosmopolitanism</td>
			<td>Racial Segregation</td>
			<td>Subjecthood, National Supremacy, Multiculturalism</td>
			<td>Ethnostate</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Religious Acceptance</td>
			<td>–</td>
			<td>–</td>
			<td>Separation of Church and State, Secularism</td>
			<td>Freedom of Conscience</td>
			<td>–</td>
			<td>State Atheism</td>
			<td>State Religion</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Political Parties</td>
			<td>–</td>
			<td>–</td>
			<td>Non-Partisan Commissions</td>
			<td>Secret Ballots</td>
			<td>Non-Secret Ballots</td>
			<td>Harassment, Patronage Politics</td>
			<td>Only Underground</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Election Cycles</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Term and Snap Elections, Term Elections</td>
			<td>Snap Elections</td>
			<td>–</td>
			<td>No Elections</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Anti-Corruption</td>
			<td>–</td>
			<td>–</td>
			<td>Independent Inquiries</td>
			<td>Anti-Corruption Agency</td>
			<td>Bribery Laws</td>
			<td>–</td>
			<td>Gifts and Graft</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>Just War Doctrine</td>
			<td>Flexible Policy, Collective Security</td>
			<td>Ideological Interventionism, Armed Neutrality, Pacifism</td>
			<td>Jingoism</td>
			<td>Ultramilitarism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Officer Composition</td>
			<td>–</td>
			<td>–</td>
			<td>Professional Officers</td>
			<td>–</td>
			<td>Elected Officers</td>
			<td>Aristocratic Officers, Purchased Commissions, Politicized Officers</td>
			<td>Military Caste</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Migration</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Encouraged Immigration, No Migration Controls, Regulated Migration</td>
			<td>No Borders</td>
			<td>Quota Migration, Closed Borders</td>
			<td>Contract Labor, Deportation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Colonization</td>
			<td>–</td>
			<td>–</td>
			<td>Nation Building</td>
			<td>Decolonization</td>
			<td>No Colonial Affairs, Frontier Colonization, Indirect Colonization, Colonial Resettlement</td>
			<td>Neo-Imperialism</td>
			<td>Colonial Exploitation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>Meritocracy</td>
			<td>Stratified Society</td>
			<td>Affirmative Action</td>
			<td>Estate Society</td>
			<td>Caste System, Serfdom</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Bureaucracy</td>
			<td>–</td>
			<td>–</td>
			<td>Examinations</td>
			<td>Managerial</td>
			<td>Appointments</td>
			<td>Patronage</td>
			<td>Hereditary, Venal Offices</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>Subsidized Tertiary, Universal Education</td>
			<td>Public Schools</td>
			<td>Elite Schools, Private Schools</td>
			<td>Religious Schools</td>
			<td>Informal Schooling</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Healthcare</td>
			<td>–</td>
			<td>–</td>
			<td>Mixed-System Healthcare</td>
			<td>Universal Healthcare, National Health Service</td>
			<td>–</td>
			<td>Charity Clinics, Private Healthcare</td>
			<td>Traditional Remedies</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Welfare</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Income Security, Safety Net, Welfare State</td>
			<td>Universal Basic Income</td>
			<td>Charity Only, Poor Laws</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Policing</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Local Police Force, Dedicated Police Force</td>
			<td>Communal Policing</td>
			<td>–</td>
			<td>Paramilitary Police, Private Police</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Internal Security</td>
			<td>–</td>
			<td>–</td>
			<td>Guaranteed Liberties</td>
			<td>–</td>
			<td>No Home Affairs, Regional Bailiffs, National Guard</td>
			<td>Domestic Intelligence</td>
			<td>Secret Police, Police State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Research System</td>
			<td>–</td>
			<td>–</td>
			<td>Academic Societies, Research Councils</td>
			<td>Independent Scholarship</td>
			<td>Mission Oriented Research, State Research Institutes</td>
			<td>Corporate Laboratories</td>
			<td>Uninstitutionalized</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Criminal Justice</td>
			<td>–</td>
			<td>–</td>
			<td>Penal Correction</td>
			<td>Penitentiary System, Criminal Rehabilitation</td>
			<td>–</td>
			<td>Penal Labor, Severe Punishments</td>
			<td>Arbitrary Justice, Political Incarceration</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Judicial Composition</td>
			<td>–</td>
			<td>–</td>
			<td>Adversarial</td>
			<td>Inquisitive, Restorative</td>
			<td>–</td>
			<td>Customary</td>
			<td>Religious Law</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>Protected Speech</td>
			<td>Right of Assembly</td>
			<td>Socially Regulated</td>
			<td>Censorship</td>
			<td>Outlawed Dissent</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Women's Rights</td>
			<td>–</td>
			<td>–</td>
			<td>Women's Suffrage</td>
			<td>Propertied Women, Women in the Workplace, Gender Equality</td>
			<td>Gender Equity</td>
			<td>Legal Guardianship</td>
			<td>Enforced Patriarchy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Child Growth</td>
			<td>–</td>
			<td>–</td>
			<td>Compulsory Secondary School</td>
			<td>Compulsory Primary School, Compulsory Tertiary Education</td>
			<td>Restricted Child Labor</td>
			<td>–</td>
			<td>Child Soldiers Allowed, Child Labor Allowed</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Slavery</td>
			<td>–</td>
			<td>–</td>
			<td>Slavery Banned</td>
			<td>Gradual Emancipation</td>
			<td>–</td>
			<td>Legacy Slavery</td>
			<td>Slave Trade, Colonial Slavery</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Drug Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>Controlled Substances</td>
			<td>Safe Injection Sites</td>
			<td>Traditional Substances Only, Drug Legalization</td>
			<td>Total Prohibition, Alcohol Banned</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Weapon Ownership</td>
			<td>–</td>
			<td>–</td>
			<td>Gun Control</td>
			<td>Firearm Licensing</td>
			<td>Military and Security Only</td>
			<td>Unregulated Firearms, Mandatory Ownership</td>
			<td>Gun Handouts</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic Development (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Infrastructure First, Industrial Promotion</td>
			<td>Developmental State</td>
			<td>Laissez-Faire</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Welfare State</td>
			<td>Night-Watchman State, Paternalist</td>
			<td>Order First</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Demobilised, Peacetime</td>
			<td>Armed Peace</td>
			<td>Rearmament</td>
			<td>Total War</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Centralization, Army Model, Conscription Model, Navy Model, Trade, Foreign Direct Investment, Personal Taxation, Asset Taxation, Taxation Level, Economic System, Monetary System, Financial System, Property Law, Industrial Policy, Regulatory Structure, Corporate Affairs, Labor Associations, Work Hours, Worker Protections, Financial Regulations, Commodity Regulations, Environmental Protection, Land Development, Pensions, Housing, Insolvency Law, Fiscal Management (policy).

</details>

<details>
<summary><b>Tribalists</b>: local rule, customary law and land held in common (27 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>Chiefdom</td>
			<td>–</td>
			<td>Monarchy, Theocracy, Social Monarchy</td>
			<td>Republic, Corporate State, Stratocracy</td>
			<td>Council Republic, AI Governance</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Oligarchy, Direct Democracy</td>
			<td>Autocracy, Landed Voting, Anarchy</td>
			<td>Single-Party State, Technocracy, Wealth Voting, Census Voting, Universal Suffrage</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Role of the Legislature</td>
			<td>–</td>
			<td>–</td>
			<td>Consultative Assembly</td>
			<td>–</td>
			<td>Executive Legislation, Crown in Council, Directoral Government</td>
			<td>Separation of Powers, Parliamentary Government, Rationalized Parliament, Party-State Assembly</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Centralization</td>
			<td>–</td>
			<td>–</td>
			<td>Decentralized, Fragmented</td>
			<td>Confederation</td>
			<td>–</td>
			<td>Devolved</td>
			<td>Centralized</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Citizenship</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Subjecthood, Ethnostate, National Supremacy</td>
			<td>Cultural Exclusion</td>
			<td>Racial Segregation, Cosmopolitanism</td>
			<td>Multiculturalism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Religious Acceptance</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>State Religion, Freedom of Conscience</td>
			<td>–</td>
			<td>Separation of Church and State</td>
			<td>Secularism, State Atheism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>Armed Neutrality</td>
			<td>–</td>
			<td>Ultramilitarism, Jingoism, Flexible Policy, Just War Doctrine</td>
			<td>Ideological Interventionism, Collective Security, Pacifism</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Army Model</td>
			<td>Tribal Levies</td>
			<td>–</td>
			<td>Feudal Levies</td>
			<td>National Militia</td>
			<td>–</td>
			<td>Professional Army, Private Military</td>
			<td>Abolished Army</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Conscription Model</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Inherited Service, No Conscription</td>
			<td>Limited Conscription</td>
			<td>Impressment</td>
			<td>Service by Requirement, Scraping the Barrel</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Colonization</td>
			<td>–</td>
			<td>–</td>
			<td>Decolonization</td>
			<td>No Colonial Affairs</td>
			<td>Indirect Colonization</td>
			<td>Nation Building, Neo-Imperialism</td>
			<td>Frontier Colonization, Colonial Resettlement, Colonial Exploitation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Taxation Level</td>
			<td>–</td>
			<td>–</td>
			<td>Minimal Taxation</td>
			<td>Low Taxation</td>
			<td>–</td>
			<td>Moderate Taxation</td>
			<td>High Taxation, Extreme Taxation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic System</td>
			<td>–</td>
			<td>–</td>
			<td>Customary Economy</td>
			<td>Agrarian Economy</td>
			<td>Market Socialism</td>
			<td>Rentier Economy, Free Market Capitalism</td>
			<td>Extraction Economy, State Guided Capitalism, Command Economy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Monetary System</td>
			<td>–</td>
			<td>–</td>
			<td>No Standard</td>
			<td>–</td>
			<td>Single Commodity Standard, Dual Commodity Standard</td>
			<td>Mixed Standard, Pegged Currency</td>
			<td>Fiat Standard</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Financial System</td>
			<td>–</td>
			<td>–</td>
			<td>No Banking System</td>
			<td>–</td>
			<td>–</td>
			<td>Commercial Banking, Free Banking, Independent Central Bank, Central Bank Interference, Bank Nationalization</td>
			<td>Capital Markets</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Caste System, Estate Society</td>
			<td>Stratified Society</td>
			<td>Serfdom, Meritocracy, Affirmative Action</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Property Law</td>
			<td>–</td>
			<td>–</td>
			<td>Customary Tenure</td>
			<td>Cooperative Ownership</td>
			<td>Arbitrary Enforcement</td>
			<td>–</td>
			<td>State Ownership and Leasing, Property Rights, Intellectual Property Protections</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Industrial Policy</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>No Focus, Agriculture Focus</td>
			<td>Services Focus</td>
			<td>Light Industry Focus</td>
			<td>Extraction Focus, Heavy Industry Focus</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Environmental Protection</td>
			<td>–</td>
			<td>–</td>
			<td>Nature Conservation</td>
			<td>Forest Protection, Pollution Controls</td>
			<td>Emission Controls, Net Zero, Industry Bans</td>
			<td>No Environmental Laws</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Bureaucracy</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Hereditary</td>
			<td>Patronage</td>
			<td>Venal Offices, Appointments</td>
			<td>Examinations, Managerial</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>Informal Schooling</td>
			<td>–</td>
			<td>Religious Schools</td>
			<td>Elite Schools, Private Schools, Public Schools, Subsidized Tertiary</td>
			<td>Universal Education</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Healthcare</td>
			<td>–</td>
			<td>–</td>
			<td>Traditional Remedies</td>
			<td>–</td>
			<td>Charity Clinics</td>
			<td>Private Healthcare, Mixed-System Healthcare, Universal Healthcare</td>
			<td>National Health Service</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Policing</td>
			<td>–</td>
			<td>–</td>
			<td>Communal Policing</td>
			<td>–</td>
			<td>Local Police Force</td>
			<td>Dedicated Police Force, Private Police</td>
			<td>Paramilitary Police</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Internal Security</td>
			<td>–</td>
			<td>–</td>
			<td>No Home Affairs</td>
			<td>–</td>
			<td>Guaranteed Liberties</td>
			<td>Regional Bailiffs, National Guard, Domestic Intelligence</td>
			<td>Secret Police, Police State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Judicial Composition</td>
			<td>–</td>
			<td>–</td>
			<td>Customary, Restorative</td>
			<td>Religious Law</td>
			<td>–</td>
			<td>Adversarial</td>
			<td>Inquisitive</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Women's Rights</td>
			<td>–</td>
			<td>–</td>
			<td>Enforced Patriarchy</td>
			<td>Legal Guardianship</td>
			<td>Women in the Workplace</td>
			<td>Propertied Women, Women's Suffrage, Gender Equality</td>
			<td>Gender Equity</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Drug Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>Traditional Substances Only</td>
			<td>–</td>
			<td>Drug Legalization</td>
			<td>Total Prohibition, Alcohol Banned, Controlled Substances, Safe Injection Sites</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Weapon Ownership</td>
			<td>–</td>
			<td>–</td>
			<td>Unregulated Firearms</td>
			<td>Gun Handouts</td>
			<td>Mandatory Ownership</td>
			<td>Firearm Licensing, Gun Control</td>
			<td>Military and Security Only</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic Development (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Laissez-Faire</td>
			<td>Infrastructure First</td>
			<td>Industrial Promotion</td>
			<td>Developmental State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Night-Watchman State, Paternalist</td>
			<td>Welfare State</td>
			<td>–</td>
			<td>Order First</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Political Parties, Election Cycles, Anti-Corruption, Officer Composition, Navy Model, Trade, Foreign Direct Investment, Migration, Personal Taxation, Asset Taxation, Regulatory Structure, Corporate Affairs, Labor Associations, Work Hours, Worker Protections, Financial Regulations, Commodity Regulations, Land Development, Welfare, Pensions, Housing, Research System, Criminal Justice, Speech, Child Growth, Slavery, Insolvency Law, Fiscal Management (policy), Military Readiness (policy).

</details>

<details>
<summary><b>Clergy</b>: the state church, church schools, charity and a weekly rest day (17 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>Theocracy</td>
			<td>Monarchy</td>
			<td>Chiefdom, Republic, Corporate State, Social Monarchy, Stratocracy</td>
			<td>–</td>
			<td>Council Republic, AI Governance</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Autocracy, Oligarchy, Landed Voting</td>
			<td>Wealth Voting, Census Voting</td>
			<td>Technocracy, Universal Suffrage, Direct Democracy</td>
			<td>Single-Party State, Anarchy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Religious Acceptance</td>
			<td>–</td>
			<td>–</td>
			<td>State Religion</td>
			<td>Freedom of Conscience</td>
			<td>–</td>
			<td>Separation of Church and State</td>
			<td>Secularism, State Atheism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>Just War Doctrine</td>
			<td>Collective Security, Pacifism</td>
			<td>Ideological Interventionism, Flexible Policy, Armed Neutrality</td>
			<td>Jingoism</td>
			<td>Ultramilitarism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic System</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Customary Economy, Agrarian Economy</td>
			<td>Extraction Economy, Rentier Economy, Free Market Capitalism, State Guided Capitalism</td>
			<td>Market Socialism</td>
			<td>Command Economy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Estate Society, Stratified Society</td>
			<td>Meritocracy, Affirmative Action</td>
			<td>Caste System, Serfdom</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Work Hours</td>
			<td>–</td>
			<td>–</td>
			<td>Weekly Rest Day</td>
			<td>Work Week Limitations, Parental Leave</td>
			<td>Right To Rest</td>
			<td>No Work Time Limit, Voluntary Work</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>Religious Schools</td>
			<td>Informal Schooling, Elite Schools</td>
			<td>Private Schools</td>
			<td>Public Schools, Subsidized Tertiary, Universal Education</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Healthcare</td>
			<td>–</td>
			<td>–</td>
			<td>Charity Clinics</td>
			<td>Mixed-System Healthcare</td>
			<td>Traditional Remedies, Private Healthcare, Universal Healthcare</td>
			<td>National Health Service</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Welfare</td>
			<td>–</td>
			<td>–</td>
			<td>Charity Only</td>
			<td>Poor Laws</td>
			<td>Income Security, Safety Net</td>
			<td>Welfare State</td>
			<td>Universal Basic Income</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Policing</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Communal Policing, Local Police Force</td>
			<td>Dedicated Police Force</td>
			<td>Paramilitary Police, Private Police</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Research System</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Uninstitutionalized, Independent Scholarship, Academic Societies</td>
			<td>Corporate Laboratories, Research Councils, Mission Oriented Research, State Research Institutes</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Judicial Composition</td>
			<td>–</td>
			<td>–</td>
			<td>Religious Law</td>
			<td>Customary, Restorative</td>
			<td>Inquisitive</td>
			<td>Adversarial</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>Socially Regulated</td>
			<td>Censorship</td>
			<td>Outlawed Dissent, Right of Assembly</td>
			<td>Protected Speech</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Women's Rights</td>
			<td>–</td>
			<td>–</td>
			<td>Legal Guardianship</td>
			<td>Enforced Patriarchy</td>
			<td>Propertied Women</td>
			<td>Women in the Workplace, Women's Suffrage</td>
			<td>Gender Equality, Gender Equity</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Child Growth</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Child Labor Allowed, Restricted Child Labor, Compulsory Primary School, Compulsory Secondary School, Compulsory Tertiary Education</td>
			<td>Child Soldiers Allowed</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Drug Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Traditional Substances Only, Controlled Substances</td>
			<td>Total Prohibition, Alcohol Banned</td>
			<td>–</td>
			<td>Drug Legalization, Safe Injection Sites</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Paternalist</td>
			<td>–</td>
			<td>Order First, Welfare State</td>
			<td>Night-Watchman State</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Role of the Legislature, Centralization, Citizenship, Political Parties, Election Cycles, Anti-Corruption, Army Model, Conscription Model, Officer Composition, Navy Model, Trade, Foreign Direct Investment, Migration, Colonization, Personal Taxation, Asset Taxation, Taxation Level, Monetary System, Financial System, Property Law, Industrial Policy, Regulatory Structure, Corporate Affairs, Labor Associations, Worker Protections, Financial Regulations, Commodity Regulations, Environmental Protection, Land Development, Bureaucracy, Pensions, Internal Security, Housing, Criminal Justice, Slavery, Insolvency Law, Weapon Ownership, Fiscal Management (policy), Economic Development (policy), Military Readiness (policy).

</details>

<details>
<summary><b>Army</b>: a professional army, conscription, its own officers, and order at home (19 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>Stratocracy</td>
			<td>Monarchy</td>
			<td>Chiefdom, Theocracy, Republic, Corporate State, Social Monarchy, AI Governance</td>
			<td>Council Republic</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Centralization</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Devolved, Centralized</td>
			<td>Confederation</td>
			<td>Fragmented</td>
			<td>Decentralized</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Anti-Corruption</td>
			<td>–</td>
			<td>–</td>
			<td>Gifts and Graft</td>
			<td>Bribery Laws</td>
			<td>Anti-Corruption Agency</td>
			<td>Independent Inquiries</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>Jingoism</td>
			<td>Ultramilitarism, Ideological Interventionism, Flexible Policy</td>
			<td>Just War Doctrine, Collective Security, Armed Neutrality</td>
			<td>–</td>
			<td>Pacifism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Army Model</td>
			<td>–</td>
			<td>–</td>
			<td>Professional Army</td>
			<td>–</td>
			<td>–</td>
			<td>National Militia, Private Military</td>
			<td>Tribal Levies, Feudal Levies, Abolished Army</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Conscription Model</td>
			<td>–</td>
			<td>–</td>
			<td>Service by Requirement</td>
			<td>Limited Conscription, Scraping the Barrel</td>
			<td>Inherited Service, Impressment</td>
			<td>–</td>
			<td>No Conscription</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Officer Composition</td>
			<td>–</td>
			<td>–</td>
			<td>Professional Officers</td>
			<td>Military Caste, Aristocratic Officers</td>
			<td>–</td>
			<td>Purchased Commissions</td>
			<td>Politicized Officers, Elected Officers</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Trade</td>
			<td>–</td>
			<td>–</td>
			<td>Strategic Controls</td>
			<td>Protectionism</td>
			<td>Autarky, State Controlled Trade, Mercantilism, Free Trade, Export Oriented</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Migration</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Regulated Migration</td>
			<td>Contract Labor, Quota Migration, Closed Borders, Deportation, Encouraged Immigration</td>
			<td>No Migration Controls</td>
			<td>No Borders</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Taxation Level</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>High Taxation, Extreme Taxation</td>
			<td>Moderate Taxation</td>
			<td>Minimal Taxation, Low Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>Stratified Society</td>
			<td>Estate Society, Meritocracy</td>
			<td>Caste System</td>
			<td>Serfdom</td>
			<td>Affirmative Action</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Industrial Policy</td>
			<td>–</td>
			<td>–</td>
			<td>Heavy Industry Focus</td>
			<td>Extraction Focus</td>
			<td>No Focus, Agriculture Focus, Light Industry Focus</td>
			<td>Services Focus</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Pensions</td>
			<td>–</td>
			<td>–</td>
			<td>Military Pensions, Public Servant Pensions, Old-Age Pensions, Disability Pensions</td>
			<td>–</td>
			<td>–</td>
			<td>No Pensions</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Policing</td>
			<td>–</td>
			<td>–</td>
			<td>Paramilitary Police</td>
			<td>Dedicated Police Force</td>
			<td>Local Police Force</td>
			<td>Communal Policing, Private Police</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Internal Security</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>National Guard, Domestic Intelligence, Secret Police</td>
			<td>Regional Bailiffs, Police State</td>
			<td>No Home Affairs</td>
			<td>Guaranteed Liberties</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Research System</td>
			<td>–</td>
			<td>–</td>
			<td>Mission Oriented Research</td>
			<td>State Research Institutes</td>
			<td>Uninstitutionalized, Independent Scholarship, Academic Societies, Corporate Laboratories, Research Councils</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Outlawed Dissent, Censorship</td>
			<td>Socially Regulated</td>
			<td>Right of Assembly, Protected Speech</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Women's Rights</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Legal Guardianship</td>
			<td>Enforced Patriarchy, Propertied Women, Women in the Workplace</td>
			<td>Women's Suffrage</td>
			<td>Gender Equality, Gender Equity</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Weapon Ownership</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Military and Security Only, Firearm Licensing, Mandatory Ownership</td>
			<td>Gun Control</td>
			<td>Unregulated Firearms, Gun Handouts</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Fiscal Management (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Steady Deficit, Expansionary</td>
			<td>Balanced Budget</td>
			<td>Debt Reduction</td>
			<td>Austerity</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic Development (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Industrial Promotion</td>
			<td>Infrastructure First, Developmental State</td>
			<td>Laissez-Faire</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Order First</td>
			<td>Paternalist</td>
			<td>Night-Watchman State, Welfare State</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Rearmament</td>
			<td>Armed Peace, Total War</td>
			<td>–</td>
			<td>Peacetime</td>
			<td>Demobilised</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Distribution of Power, Role of the Legislature, Citizenship, Religious Acceptance, Political Parties, Election Cycles, Navy Model, Foreign Direct Investment, Colonization, Personal Taxation, Asset Taxation, Economic System, Monetary System, Financial System, Property Law, Regulatory Structure, Corporate Affairs, Labor Associations, Work Hours, Worker Protections, Financial Regulations, Commodity Regulations, Environmental Protection, Land Development, Bureaucracy, Education System, Healthcare, Welfare, Housing, Criminal Justice, Judicial Composition, Child Growth, Slavery, Insolvency Law, Drug Regulations.

</details>

<details>
<summary><b>Navy</b>: a capital fleet, colonies and military spending (14 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>Stratocracy</td>
			<td>–</td>
			<td>Chiefdom, Monarchy, Theocracy, Republic, Council Republic, Corporate State, Social Monarchy, AI Governance</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Anti-Corruption</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Gifts and Graft, Bribery Laws, Anti-Corruption Agency</td>
			<td>Independent Inquiries</td>
			<td>–</td>
			<td>-</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>Jingoism</td>
			<td>Ideological Interventionism, Flexible Policy</td>
			<td>Ultramilitarism, Just War Doctrine, Collective Security</td>
			<td>Armed Neutrality</td>
			<td>Pacifism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Conscription Model</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Impressment, Limited Conscription, Service by Requirement</td>
			<td>Inherited Service</td>
			<td>No Conscription, Scraping the Barrel</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Officer Composition</td>
			<td>–</td>
			<td>–</td>
			<td>Professional Officers</td>
			<td>Aristocratic Officers</td>
			<td>Military Caste</td>
			<td>Purchased Commissions</td>
			<td>Politicized Officers, Elected Officers</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Navy Model</td>
			<td>–</td>
			<td>–</td>
			<td>Capital Fleet</td>
			<td>Diplomatic Fleet, Raiding Fleet</td>
			<td>Coastal Defense</td>
			<td>Merchant Fleet</td>
			<td>No Permanent Navy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Trade</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>State Controlled Trade, Mercantilism, Protectionism, Strategic Controls, Free Trade, Export Oriented</td>
			<td>–</td>
			<td>Autarky</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Colonization</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Indirect Colonization, Colonial Resettlement, Colonial Exploitation</td>
			<td>Frontier Colonization, Nation Building, Neo-Imperialism</td>
			<td>No Colonial Affairs</td>
			<td>Decolonization</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Taxation Level</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>High Taxation, Extreme Taxation</td>
			<td>Moderate Taxation</td>
			<td>Minimal Taxation, Low Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic System</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>State Guided Capitalism, Free Market Capitalism, Extraction Economy</td>
			<td>Rentier Economy</td>
			<td>Customary Economy, Market Socialism, Command Economy</td>
			<td>Agrarian Economy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Industrial Policy</td>
			<td>–</td>
			<td>–</td>
			<td>Heavy Industry Focus</td>
			<td>–</td>
			<td>No Focus, Extraction Focus, Light Industry Focus, Services Focus</td>
			<td>Agriculture Focus</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Pensions</td>
			<td>–</td>
			<td>–</td>
			<td>Military Pensions, Public Servant Pensions, Old-Age Pensions, Disability Pensions</td>
			<td>–</td>
			<td>–</td>
			<td>No Pensions</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Research System</td>
			<td>–</td>
			<td>–</td>
			<td>Mission Oriented Research</td>
			<td>State Research Institutes</td>
			<td>Uninstitutionalized, Independent Scholarship, Academic Societies, Corporate Laboratories, Research Councils</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Weapon Ownership</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Military and Security Only, Firearm Licensing</td>
			<td>Gun Control, Mandatory Ownership</td>
			<td>Unregulated Firearms, Gun Handouts</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Fiscal Management (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Steady Deficit, Expansionary</td>
			<td>Balanced Budget</td>
			<td>Debt Reduction</td>
			<td>Austerity</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic Development (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Infrastructure First, Industrial Promotion</td>
			<td>Laissez-Faire, Developmental State</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Rearmament</td>
			<td>Armed Peace</td>
			<td>Total War</td>
			<td>Peacetime</td>
			<td>Demobilised</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Distribution of Power, Role of the Legislature, Centralization, Citizenship, Religious Acceptance, Political Parties, Election Cycles, Army Model, Foreign Direct Investment, Migration, Personal Taxation, Asset Taxation, Monetary System, Financial System, Social Mobility, Property Law, Regulatory Structure, Corporate Affairs, Labor Associations, Work Hours, Worker Protections, Financial Regulations, Commodity Regulations, Environmental Protection, Land Development, Bureaucracy, Education System, Healthcare, Welfare, Policing, Internal Security, Housing, Criminal Justice, Judicial Composition, Speech, Women's Rights, Child Growth, Slavery, Insolvency Law, Drug Regulations, Sociopolitical Policy (policy).

</details>

<details>
<summary><b>Securocrats</b>: police, spies, censorship and strong central rule (21 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>AI Governance, Stratocracy</td>
			<td>Chiefdom, Monarchy, Theocracy, Republic, Council Republic, Corporate State, Social Monarchy</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>Single-Party State</td>
			<td>Autocracy, Oligarchy, Technocracy</td>
			<td>Landed Voting, Wealth Voting, Census Voting</td>
			<td>Universal Suffrage</td>
			<td>Direct Democracy, Anarchy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Role of the Legislature</td>
			<td>–</td>
			<td>–</td>
			<td>Party-State Assembly</td>
			<td>Executive Legislation, Consultative Assembly, Rationalized Parliament</td>
			<td>Crown in Council</td>
			<td>Separation of Powers, Parliamentary Government</td>
			<td>Directoral Government</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Centralization</td>
			<td>–</td>
			<td>–</td>
			<td>Centralized</td>
			<td>–</td>
			<td>Devolved</td>
			<td>Fragmented, Confederation</td>
			<td>Decentralized</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Political Parties</td>
			<td>–</td>
			<td>–</td>
			<td>Only Underground, Harassment</td>
			<td>Patronage Politics</td>
			<td>Non-Secret Ballots</td>
			<td>Secret Ballots</td>
			<td>Non-Partisan Commissions</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Election Cycles</td>
			<td>–</td>
			<td>–</td>
			<td>No Elections</td>
			<td>–</td>
			<td>Snap Elections, Term and Snap Elections</td>
			<td>Term Elections</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Anti-Corruption</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Anti-Corruption Agency</td>
			<td>Gifts and Graft, Bribery Laws</td>
			<td>Independent Inquiries</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Ultramilitarism, Jingoism, Ideological Interventionism, Flexible Policy</td>
			<td>Just War Doctrine, Armed Neutrality</td>
			<td>Collective Security</td>
			<td>Pacifism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Army Model</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Professional Army</td>
			<td>Private Military</td>
			<td>Feudal Levies, National Militia</td>
			<td>Tribal Levies, Abolished Army</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Officer Composition</td>
			<td>–</td>
			<td>–</td>
			<td>Politicized Officers</td>
			<td>Military Caste, Professional Officers</td>
			<td>Aristocratic Officers</td>
			<td>Purchased Commissions</td>
			<td>Elected Officers</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Foreign Direct Investment</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Foreign Investment Banned, Capital Controls, Regulated Foreign Investment</td>
			<td>–</td>
			<td>FDI Encouraged</td>
			<td>Foreign Concessions</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Migration</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Regulated Migration, Quota Migration, Closed Borders, Deportation</td>
			<td>Contract Labor</td>
			<td>Encouraged Immigration</td>
			<td>No Borders, No Migration Controls</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Labor Associations</td>
			<td>–</td>
			<td>–</td>
			<td>Corporatized Unions</td>
			<td>Combination Acts, Anti-Strike Laws</td>
			<td>Guild System</td>
			<td>Right To Associate, Union Protections</td>
			<td>Factory Councils</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Bureaucracy</td>
			<td>–</td>
			<td>–</td>
			<td>Appointments</td>
			<td>Managerial</td>
			<td>Patronage, Examinations</td>
			<td>Hereditary, Venal Offices</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Policing</td>
			<td>–</td>
			<td>–</td>
			<td>Paramilitary Police</td>
			<td>Dedicated Police Force</td>
			<td>Local Police Force</td>
			<td>Private Police</td>
			<td>Communal Policing</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Internal Security</td>
			<td>–</td>
			<td>–</td>
			<td>Secret Police, Police State</td>
			<td>Domestic Intelligence</td>
			<td>National Guard</td>
			<td>Regional Bailiffs</td>
			<td>No Home Affairs, Guaranteed Liberties</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Criminal Justice</td>
			<td>–</td>
			<td>–</td>
			<td>Political Incarceration</td>
			<td>Penal Labor, Severe Punishments</td>
			<td>Arbitrary Justice, Penitentiary System</td>
			<td>Penal Correction</td>
			<td>Criminal Rehabilitation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Judicial Composition</td>
			<td>–</td>
			<td>–</td>
			<td>Inquisitive</td>
			<td>–</td>
			<td>Religious Law</td>
			<td>Customary, Adversarial</td>
			<td>Restorative</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>Outlawed Dissent</td>
			<td>Censorship</td>
			<td>–</td>
			<td>Socially Regulated</td>
			<td>Right of Assembly, Protected Speech</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Drug Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Total Prohibition, Controlled Substances</td>
			<td>Alcohol Banned, Traditional Substances Only</td>
			<td>–</td>
			<td>Drug Legalization, Safe Injection Sites</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Weapon Ownership</td>
			<td>–</td>
			<td>–</td>
			<td>Military and Security Only</td>
			<td>Firearm Licensing, Gun Control</td>
			<td>–</td>
			<td>Mandatory Ownership</td>
			<td>Unregulated Firearms, Gun Handouts</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Order First</td>
			<td>Paternalist</td>
			<td>–</td>
			<td>Welfare State</td>
			<td>Night-Watchman State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Armed Peace, Rearmament</td>
			<td>Peacetime, Total War</td>
			<td>–</td>
			<td>Demobilised</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Citizenship, Religious Acceptance, Conscription Model, Navy Model, Trade, Colonization, Personal Taxation, Asset Taxation, Taxation Level, Economic System, Monetary System, Financial System, Social Mobility, Property Law, Industrial Policy, Regulatory Structure, Corporate Affairs, Work Hours, Worker Protections, Financial Regulations, Commodity Regulations, Environmental Protection, Land Development, Education System, Healthcare, Welfare, Pensions, Housing, Research System, Women's Rights, Child Growth, Slavery, Insolvency Law, Fiscal Management (policy), Economic Development (policy).

</details>

<details>
<summary><b>Capitalists</b>: free markets, private banks, sound money, weak unions and light regulation (36 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Monarchy, Republic, AI Governance</td>
			<td>Chiefdom, Theocracy, Corporate State, Social Monarchy, Stratocracy</td>
			<td>Council Republic</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>Wealth Voting</td>
			<td>Oligarchy, Landed Voting</td>
			<td>Technocracy, Census Voting</td>
			<td>Single-Party State, Autocracy, Universal Suffrage</td>
			<td>Direct Democracy, Anarchy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Role of the Legislature</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Separation of Powers, Parliamentary Government, Rationalized Parliament</td>
			<td>Consultative Assembly, Crown in Council, Directoral Government</td>
			<td>Executive Legislation</td>
			<td>Party-State Assembly</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Political Parties</td>
			<td>–</td>
			<td>–</td>
			<td>Patronage Politics</td>
			<td>Non-Secret Ballots</td>
			<td>Harassment, Secret Ballots</td>
			<td>Only Underground, Non-Partisan Commissions</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Army Model</td>
			<td>–</td>
			<td>–</td>
			<td>Private Military</td>
			<td>Professional Army</td>
			<td>National Militia</td>
			<td>Tribal Levies, Feudal Levies, Abolished Army</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Navy Model</td>
			<td>–</td>
			<td>–</td>
			<td>Merchant Fleet</td>
			<td>Diplomatic Fleet</td>
			<td>Capital Fleet, Coastal Defense</td>
			<td>Raiding Fleet, No Permanent Navy</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Trade</td>
			<td>–</td>
			<td>–</td>
			<td>Free Trade</td>
			<td>Protectionism, Export Oriented</td>
			<td>–</td>
			<td>Mercantilism, Strategic Controls</td>
			<td>Autarky, State Controlled Trade</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Foreign Direct Investment</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>FDI Encouraged</td>
			<td>Regulated Foreign Investment</td>
			<td>Foreign Investment Banned, Capital Controls, Foreign Concessions</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Migration</td>
			<td>–</td>
			<td>–</td>
			<td>Encouraged Immigration, Contract Labor</td>
			<td>No Migration Controls</td>
			<td>No Borders, Regulated Migration</td>
			<td>Quota Migration</td>
			<td>Closed Borders, Deportation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Colonization</td>
			<td>–</td>
			<td>–</td>
			<td>Colonial Exploitation, Neo-Imperialism</td>
			<td>Frontier Colonization, Indirect Colonization</td>
			<td>Colonial Resettlement, Nation Building</td>
			<td>No Colonial Affairs, Decolonization</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Personal Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>No Personal Taxation, Poll Taxation</td>
			<td>Proportional</td>
			<td>Class-Based</td>
			<td>Graduated</td>
			<td>Profit Expropriation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Asset Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>No Asset Taxation, Yield Tithe, Land Assessment</td>
			<td>Property Valuation</td>
			<td>–</td>
			<td>Wealth Tax</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Taxation Level</td>
			<td>–</td>
			<td>–</td>
			<td>Low Taxation</td>
			<td>Minimal Taxation</td>
			<td>Moderate Taxation</td>
			<td>–</td>
			<td>High Taxation, Extreme Taxation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic System</td>
			<td>–</td>
			<td>–</td>
			<td>Free Market Capitalism</td>
			<td>Extraction Economy, Rentier Economy, State Guided Capitalism</td>
			<td>–</td>
			<td>Customary Economy, Agrarian Economy, Market Socialism</td>
			<td>Command Economy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Monetary System</td>
			<td>–</td>
			<td>–</td>
			<td>Single Commodity Standard</td>
			<td>Dual Commodity Standard, Pegged Currency</td>
			<td>Mixed Standard</td>
			<td>Fiat Standard</td>
			<td>No Standard</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Financial System</td>
			<td>–</td>
			<td>–</td>
			<td>Capital Markets</td>
			<td>Commercial Banking, Independent Central Bank</td>
			<td>Free Banking</td>
			<td>Central Bank Interference</td>
			<td>No Banking System, Bank Nationalization</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Property Law</td>
			<td>–</td>
			<td>–</td>
			<td>Intellectual Property Protections</td>
			<td>Property Rights</td>
			<td>–</td>
			<td>Customary Tenure</td>
			<td>Arbitrary Enforcement, State Ownership and Leasing, Cooperative Ownership</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Industrial Policy</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>No Focus, Light Industry Focus, Heavy Industry Focus, Services Focus</td>
			<td>Extraction Focus</td>
			<td>Agriculture Focus</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Regulatory Structure</td>
			<td>–</td>
			<td>–</td>
			<td>Self-Regulation</td>
			<td>Incentive-Based</td>
			<td>Performance-Based</td>
			<td>Management-Based, Responsive and Risk Based</td>
			<td>Command and Control</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Corporate Affairs</td>
			<td>–</td>
			<td>–</td>
			<td>Industry Titans</td>
			<td>Non-Interference</td>
			<td>Anti-Trust Regulation</td>
			<td>Royal Monopolies, Consumer Protection</td>
			<td>Stakeholder Corporations, State Enterprises Only</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Labor Associations</td>
			<td>–</td>
			<td>–</td>
			<td>Combination Acts</td>
			<td>Anti-Strike Laws</td>
			<td>Right To Associate, Corporatized Unions</td>
			<td>Guild System, Union Protections</td>
			<td>Factory Councils</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Work Hours</td>
			<td>–</td>
			<td>–</td>
			<td>No Work Time Limit</td>
			<td>Weekly Rest Day</td>
			<td>Work Week Limitations</td>
			<td>Right To Rest, Parental Leave</td>
			<td>Voluntary Work</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Worker Protections</td>
			<td>–</td>
			<td>–</td>
			<td>No Worker Protections</td>
			<td>Workplace Safety Standards</td>
			<td>Workers' Compensation, Minimum Wage</td>
			<td>Employment Security</td>
			<td>Offshoring Protections, Automation Protections</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Financial Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>No Financial Regulations</td>
			<td>Usury Laws</td>
			<td>Financial Disclosure</td>
			<td>Prudential Regulations</td>
			<td>Investment Regulations</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Commodity Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>No Commodity Regulations</td>
			<td>Quality Standards</td>
			<td>–</td>
			<td>–</td>
			<td>Price Controls, Production Quotas</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Environmental Protection</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>No Environmental Laws, Forest Protection</td>
			<td>Nature Conservation</td>
			<td>Pollution Controls, Emission Controls</td>
			<td>Net Zero, Industry Bans</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Land Development</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Unregulated Development, Urban Planning</td>
			<td>Building Codes</td>
			<td>Municipal Zoning, State Directed Development</td>
			<td>Growth Controls</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Bureaucracy</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Patronage, Appointments, Managerial</td>
			<td>Venal Offices, Examinations</td>
			<td>Hereditary</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>Private Schools</td>
			<td>Elite Schools</td>
			<td>Religious Schools, Public Schools, Subsidized Tertiary</td>
			<td>Informal Schooling</td>
			<td>Universal Education</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Healthcare</td>
			<td>–</td>
			<td>–</td>
			<td>Private Healthcare</td>
			<td>Charity Clinics</td>
			<td>Mixed-System Healthcare</td>
			<td>Traditional Remedies, Universal Healthcare</td>
			<td>National Health Service</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Welfare</td>
			<td>–</td>
			<td>–</td>
			<td>Poor Laws</td>
			<td>Charity Only</td>
			<td>Income Security</td>
			<td>Safety Net</td>
			<td>Welfare State, Universal Basic Income</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Pensions</td>
			<td>–</td>
			<td>–</td>
			<td>No Pensions</td>
			<td>Military Pensions</td>
			<td>Public Servant Pensions</td>
			<td>Old-Age Pensions</td>
			<td>Disability Pensions</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Policing</td>
			<td>–</td>
			<td>–</td>
			<td>Private Police</td>
			<td>Dedicated Police Force</td>
			<td>Local Police Force, Paramilitary Police</td>
			<td>Communal Policing</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Research System</td>
			<td>–</td>
			<td>–</td>
			<td>Corporate Laboratories</td>
			<td>Independent Scholarship, Academic Societies, Mission Oriented Research</td>
			<td>Research Councils</td>
			<td>Uninstitutionalized, State Research Institutes</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Child Growth</td>
			<td>–</td>
			<td>–</td>
			<td>Child Labor Allowed</td>
			<td>Child Soldiers Allowed, Restricted Child Labor</td>
			<td>Compulsory Primary School</td>
			<td>Compulsory Secondary School</td>
			<td>Compulsory Tertiary Education</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Insolvency Law</td>
			<td>–</td>
			<td>–</td>
			<td>Debt Restructuring</td>
			<td>Bankruptcy Discharge</td>
			<td>Peonage, Debtors' Prison, Creditor Liquidation</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Fiscal Management (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Balanced Budget</td>
			<td>Austerity, Debt Reduction</td>
			<td>–</td>
			<td>Steady Deficit, Expansionary</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic Development (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Laissez-Faire</td>
			<td>Infrastructure First, Industrial Promotion</td>
			<td>Developmental State</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Night-Watchman State</td>
			<td>Order First</td>
			<td>Paternalist</td>
			<td>–</td>
			<td>Welfare State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Peacetime, Armed Peace</td>
			<td>Rearmament</td>
			<td>Demobilised</td>
			<td>Total War</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Centralization, Citizenship, Religious Acceptance, Election Cycles, Anti-Corruption, Diplomacy, Conscription Model, Officer Composition, Social Mobility, Internal Security, Housing, Criminal Justice, Judicial Composition, Speech, Women's Rights, Slavery, Drug Regulations, Weapon Ownership.

</details>

<details>
<summary><b>Entrepreneurs</b>: open markets, no big monopolies, education and low taxes (28 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>Census Voting</td>
			<td>Technocracy, Wealth Voting</td>
			<td>Landed Voting, Universal Suffrage</td>
			<td>Autocracy, Oligarchy, Direct Democracy</td>
			<td>Single-Party State, Anarchy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Role of the Legislature</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Separation of Powers, Parliamentary Government, Directoral Government</td>
			<td>Crown in Council, Rationalized Parliament</td>
			<td>Consultative Assembly</td>
			<td>Executive Legislation, Party-State Assembly</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Political Parties</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Non-Secret Ballots, Secret Ballots, Non-Partisan Commissions</td>
			<td>–</td>
			<td>Only Underground, Harassment, Patronage Politics</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Anti-Corruption</td>
			<td>–</td>
			<td>–</td>
			<td>Anti-Corruption Agency</td>
			<td>Independent Inquiries</td>
			<td>Bribery Laws</td>
			<td>–</td>
			<td>Gifts and Graft</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Trade</td>
			<td>–</td>
			<td>–</td>
			<td>Export Oriented</td>
			<td>Protectionism, Free Trade</td>
			<td>Strategic Controls</td>
			<td>Autarky, Mercantilism</td>
			<td>State Controlled Trade</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Foreign Direct Investment</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Regulated Foreign Investment, FDI Encouraged</td>
			<td>Foreign Investment Banned, Capital Controls</td>
			<td>–</td>
			<td>Foreign Concessions</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Migration</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Encouraged Immigration, No Migration Controls</td>
			<td>No Borders, Regulated Migration, Contract Labor</td>
			<td>Quota Migration</td>
			<td>Closed Borders, Deportation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Personal Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>No Personal Taxation</td>
			<td>Proportional</td>
			<td>Poll Taxation</td>
			<td>Class-Based, Graduated</td>
			<td>Profit Expropriation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Asset Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>No Asset Taxation, Land Assessment</td>
			<td>Yield Tithe, Property Valuation</td>
			<td>–</td>
			<td>Wealth Tax</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Taxation Level</td>
			<td>–</td>
			<td>–</td>
			<td>Minimal Taxation</td>
			<td>Low Taxation</td>
			<td>Moderate Taxation</td>
			<td>–</td>
			<td>High Taxation, Extreme Taxation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic System</td>
			<td>–</td>
			<td>–</td>
			<td>Free Market Capitalism</td>
			<td>State Guided Capitalism</td>
			<td>–</td>
			<td>Agrarian Economy, Extraction Economy, Market Socialism</td>
			<td>Customary Economy, Rentier Economy, Command Economy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Monetary System</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Single Commodity Standard, Dual Commodity Standard, Mixed Standard</td>
			<td>Fiat Standard, Pegged Currency</td>
			<td>No Standard</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Financial System</td>
			<td>–</td>
			<td>–</td>
			<td>Capital Markets</td>
			<td>Commercial Banking, Independent Central Bank</td>
			<td>Free Banking, Central Bank Interference</td>
			<td>Bank Nationalization</td>
			<td>No Banking System</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>Meritocracy</td>
			<td>Stratified Society</td>
			<td>Affirmative Action</td>
			<td>Estate Society</td>
			<td>Caste System, Serfdom</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Property Law</td>
			<td>–</td>
			<td>–</td>
			<td>Intellectual Property Protections</td>
			<td>Property Rights</td>
			<td>Customary Tenure</td>
			<td>Cooperative Ownership</td>
			<td>Arbitrary Enforcement, State Ownership and Leasing</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Industrial Policy</td>
			<td>–</td>
			<td>–</td>
			<td>Light Industry Focus</td>
			<td>No Focus, Services Focus</td>
			<td>Heavy Industry Focus</td>
			<td>Agriculture Focus, Extraction Focus</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Regulatory Structure</td>
			<td>–</td>
			<td>–</td>
			<td>Self-Regulation</td>
			<td>Performance-Based</td>
			<td>Incentive-Based</td>
			<td>Responsive and Risk Based</td>
			<td>Command and Control, Management-Based</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Corporate Affairs</td>
			<td>–</td>
			<td>–</td>
			<td>Anti-Trust Regulation</td>
			<td>Non-Interference</td>
			<td>Consumer Protection</td>
			<td>Stakeholder Corporations</td>
			<td>Royal Monopolies, Industry Titans, State Enterprises Only</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Labor Associations</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Combination Acts, Anti-Strike Laws</td>
			<td>Right To Associate</td>
			<td>Union Protections, Corporatized Unions</td>
			<td>Guild System, Factory Councils</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Work Hours</td>
			<td>–</td>
			<td>–</td>
			<td>No Work Time Limit</td>
			<td>Weekly Rest Day</td>
			<td>Work Week Limitations</td>
			<td>Right To Rest, Parental Leave</td>
			<td>Voluntary Work</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Worker Protections</td>
			<td>–</td>
			<td>–</td>
			<td>No Worker Protections</td>
			<td>Workplace Safety Standards</td>
			<td>Workers' Compensation, Minimum Wage</td>
			<td>Employment Security, Offshoring Protections</td>
			<td>Automation Protections</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Financial Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>No Financial Regulations, Financial Disclosure</td>
			<td>Usury Laws, Prudential Regulations</td>
			<td>Investment Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Land Development</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Unregulated Development, Building Codes</td>
			<td>Urban Planning, Municipal Zoning</td>
			<td>State Directed Development</td>
			<td>Growth Controls</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Bureaucracy</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Examinations, Managerial</td>
			<td>Appointments</td>
			<td>Patronage</td>
			<td>Hereditary, Venal Offices</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>Subsidized Tertiary</td>
			<td>Private Schools, Public Schools</td>
			<td>Informal Schooling, Religious Schools, Universal Education</td>
			<td>Elite Schools</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Welfare</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Charity Only</td>
			<td>Poor Laws, Income Security, Safety Net</td>
			<td>Universal Basic Income</td>
			<td>Welfare State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Research System</td>
			<td>–</td>
			<td>–</td>
			<td>Independent Scholarship</td>
			<td>Corporate Laboratories, Research Councils</td>
			<td>Academic Societies, Mission Oriented Research</td>
			<td>Uninstitutionalized, State Research Institutes</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Insolvency Law</td>
			<td>–</td>
			<td>–</td>
			<td>Debt Restructuring</td>
			<td>Bankruptcy Discharge</td>
			<td>Creditor Liquidation</td>
			<td>–</td>
			<td>Peonage, Debtors' Prison</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Fiscal Management (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Debt Reduction, Balanced Budget</td>
			<td>Austerity, Steady Deficit, Expansionary</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic Development (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Laissez-Faire</td>
			<td>Infrastructure First</td>
			<td>Industrial Promotion</td>
			<td>–</td>
			<td>Developmental State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Night-Watchman State</td>
			<td>–</td>
			<td>Order First</td>
			<td>Paternalist, Welfare State</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Governance Principles, Centralization, Citizenship, Religious Acceptance, Election Cycles, Diplomacy, Army Model, Conscription Model, Officer Composition, Navy Model, Colonization, Commodity Regulations, Environmental Protection, Healthcare, Pensions, Policing, Internal Security, Housing, Criminal Justice, Judicial Composition, Speech, Women's Rights, Child Growth, Slavery, Drug Regulations, Weapon Ownership, Military Readiness (policy).

</details>

<details>
<summary><b>Laborists</b>: unions, wages, work hours, welfare and the vote (30 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Republic, Council Republic</td>
			<td>Corporate State, Social Monarchy</td>
			<td>Chiefdom, Monarchy, Theocracy, AI Governance, Stratocracy</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>Universal Suffrage</td>
			<td>Census Voting, Direct Democracy</td>
			<td>Wealth Voting, Anarchy</td>
			<td>Single-Party State, Technocracy</td>
			<td>Autocracy, Oligarchy, Landed Voting</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Political Parties</td>
			<td>–</td>
			<td>–</td>
			<td>Secret Ballots</td>
			<td>Non-Partisan Commissions</td>
			<td>Non-Secret Ballots</td>
			<td>Patronage Politics</td>
			<td>Only Underground, Harassment</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Election Cycles</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Snap Elections, Term and Snap Elections, Term Elections</td>
			<td>–</td>
			<td>No Elections</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Trade</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Protectionism</td>
			<td>State Controlled Trade, Strategic Controls, Export Oriented</td>
			<td>Autarky, Mercantilism</td>
			<td>Free Trade</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Migration</td>
			<td>–</td>
			<td>–</td>
			<td>Quota Migration, Closed Borders</td>
			<td>Regulated Migration</td>
			<td>Deportation</td>
			<td>No Borders, Encouraged Immigration, No Migration Controls</td>
			<td>Contract Labor</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Personal Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>Graduated</td>
			<td>Profit Expropriation</td>
			<td>No Personal Taxation, Proportional</td>
			<td>Class-Based</td>
			<td>Poll Taxation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Asset Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>Wealth Tax</td>
			<td>Property Valuation</td>
			<td>Land Assessment</td>
			<td>No Asset Taxation, Yield Tithe</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Taxation Level</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Moderate Taxation, High Taxation</td>
			<td>Low Taxation</td>
			<td>Minimal Taxation, Extreme Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic System</td>
			<td>–</td>
			<td>–</td>
			<td>Market Socialism</td>
			<td>State Guided Capitalism, Command Economy</td>
			<td>–</td>
			<td>Customary Economy, Agrarian Economy, Free Market Capitalism</td>
			<td>Extraction Economy, Rentier Economy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Meritocracy, Affirmative Action</td>
			<td>Stratified Society</td>
			<td>Estate Society</td>
			<td>Caste System, Serfdom</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Property Law</td>
			<td>–</td>
			<td>–</td>
			<td>Cooperative Ownership</td>
			<td>State Ownership and Leasing</td>
			<td>Customary Tenure</td>
			<td>Property Rights, Intellectual Property Protections</td>
			<td>Arbitrary Enforcement</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Industrial Policy</td>
			<td>–</td>
			<td>–</td>
			<td>Heavy Industry Focus</td>
			<td>Extraction Focus, Light Industry Focus</td>
			<td>Agriculture Focus</td>
			<td>No Focus, Services Focus</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Corporate Affairs</td>
			<td>–</td>
			<td>–</td>
			<td>Stakeholder Corporations</td>
			<td>Consumer Protection, State Enterprises Only</td>
			<td>Anti-Trust Regulation</td>
			<td>Non-Interference</td>
			<td>Royal Monopolies, Industry Titans</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Labor Associations</td>
			<td>–</td>
			<td>–</td>
			<td>Union Protections</td>
			<td>Guild System, Right To Associate, Factory Councils</td>
			<td>–</td>
			<td>Anti-Strike Laws, Corporatized Unions</td>
			<td>Combination Acts</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Work Hours</td>
			<td>–</td>
			<td>–</td>
			<td>Parental Leave</td>
			<td>Right To Rest, Voluntary Work</td>
			<td>Work Week Limitations</td>
			<td>Weekly Rest Day</td>
			<td>No Work Time Limit</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Worker Protections</td>
			<td>–</td>
			<td>–</td>
			<td>Employment Security</td>
			<td>Minimum Wage</td>
			<td>Workers' Compensation, Offshoring Protections, Automation Protections</td>
			<td>Workplace Safety Standards</td>
			<td>No Worker Protections</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Financial Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Usury Laws, Prudential Regulations, Investment Regulations</td>
			<td>Financial Disclosure</td>
			<td>–</td>
			<td>No Financial Regulations</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Commodity Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>Price Controls</td>
			<td>Quality Standards</td>
			<td>Production Quotas</td>
			<td>No Commodity Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>Universal Education</td>
			<td>Public Schools, Subsidized Tertiary</td>
			<td>Informal Schooling, Religious Schools</td>
			<td>Private Schools</td>
			<td>Elite Schools</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Healthcare</td>
			<td>–</td>
			<td>–</td>
			<td>Universal Healthcare</td>
			<td>Mixed-System Healthcare, National Health Service</td>
			<td>–</td>
			<td>Charity Clinics</td>
			<td>Traditional Remedies, Private Healthcare</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Welfare</td>
			<td>–</td>
			<td>–</td>
			<td>Safety Net, Welfare State</td>
			<td>Income Security</td>
			<td>Universal Basic Income</td>
			<td>Charity Only</td>
			<td>Poor Laws</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Pensions</td>
			<td>–</td>
			<td>–</td>
			<td>Disability Pensions</td>
			<td>Old-Age Pensions</td>
			<td>Public Servant Pensions</td>
			<td>Military Pensions</td>
			<td>No Pensions</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Policing</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Communal Policing, Local Police Force</td>
			<td>Dedicated Police Force</td>
			<td>–</td>
			<td>Paramilitary Police, Private Police</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Internal Security</td>
			<td>–</td>
			<td>–</td>
			<td>Guaranteed Liberties</td>
			<td>–</td>
			<td>No Home Affairs, Regional Bailiffs</td>
			<td>National Guard, Domestic Intelligence</td>
			<td>Secret Police, Police State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Housing</td>
			<td>–</td>
			<td>–</td>
			<td>Social Housing</td>
			<td>Housing Projects, State Housing</td>
			<td>Housing Assistance</td>
			<td>No Public Housing</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>Right of Assembly</td>
			<td>Protected Speech</td>
			<td>Socially Regulated</td>
			<td>Censorship</td>
			<td>Outlawed Dissent</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Child Growth</td>
			<td>–</td>
			<td>–</td>
			<td>Compulsory Primary School</td>
			<td>Restricted Child Labor, Compulsory Secondary School</td>
			<td>Compulsory Tertiary Education</td>
			<td>Child Labor Allowed</td>
			<td>Child Soldiers Allowed</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Slavery</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Slavery Banned</td>
			<td>Gradual Emancipation</td>
			<td>Slave Trade, Colonial Slavery, Legacy Slavery</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Insolvency Law</td>
			<td>–</td>
			<td>–</td>
			<td>Bankruptcy Discharge</td>
			<td>Debt Restructuring</td>
			<td>–</td>
			<td>Debtors' Prison, Creditor Liquidation</td>
			<td>Peonage</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Fiscal Management (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Expansionary</td>
			<td>Steady Deficit</td>
			<td>Balanced Budget</td>
			<td>Debt Reduction</td>
			<td>Austerity</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic Development (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Infrastructure First, Industrial Promotion, Developmental State</td>
			<td>–</td>
			<td>–</td>
			<td>Laissez-Faire</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Welfare State</td>
			<td>–</td>
			<td>Paternalist</td>
			<td>Order First</td>
			<td>Night-Watchman State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Demobilised, Peacetime</td>
			<td>Armed Peace</td>
			<td>Rearmament</td>
			<td>Total War</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Role of the Legislature, Centralization, Citizenship, Religious Acceptance, Anti-Corruption, Diplomacy, Army Model, Conscription Model, Officer Composition, Navy Model, Foreign Direct Investment, Colonization, Monetary System, Financial System, Regulatory Structure, Environmental Protection, Land Development, Bureaucracy, Research System, Criminal Justice, Judicial Composition, Women's Rights, Drug Regulations, Weapon Ownership.

</details>

<details>
<summary><b>Urbanists</b>: city planning, public health, schools and open borders (28 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Technocracy, Census Voting, Universal Suffrage</td>
			<td>Wealth Voting, Direct Democracy</td>
			<td>Single-Party State, Autocracy, Oligarchy</td>
			<td>Landed Voting, Anarchy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Centralization</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Devolved</td>
			<td>Confederation, Centralized</td>
			<td>Decentralized, Fragmented</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Citizenship</td>
			<td>–</td>
			<td>–</td>
			<td>Cosmopolitanism</td>
			<td>Multiculturalism</td>
			<td>Cultural Exclusion</td>
			<td>Subjecthood, National Supremacy, Racial Segregation</td>
			<td>Ethnostate</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Religious Acceptance</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Freedom of Conscience, Separation of Church and State, Secularism</td>
			<td>–</td>
			<td>State Religion, State Atheism</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Political Parties</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Secret Ballots, Non-Partisan Commissions</td>
			<td>Non-Secret Ballots</td>
			<td>Only Underground, Harassment, Patronage Politics</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Migration</td>
			<td>–</td>
			<td>–</td>
			<td>Encouraged Immigration</td>
			<td>No Migration Controls, Regulated Migration</td>
			<td>No Borders</td>
			<td>Quota Migration, Contract Labor</td>
			<td>Closed Borders, Deportation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Asset Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>Property Valuation</td>
			<td>Land Assessment, Wealth Tax</td>
			<td>No Asset Taxation, Yield Tithe</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Taxation Level</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Moderate Taxation</td>
			<td>Low Taxation</td>
			<td>High Taxation</td>
			<td>Minimal Taxation, Extreme Taxation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic System</td>
			<td>–</td>
			<td>–</td>
			<td>State Guided Capitalism</td>
			<td>Free Market Capitalism, Market Socialism</td>
			<td>–</td>
			<td>Extraction Economy, Rentier Economy, Command Economy</td>
			<td>Customary Economy, Agrarian Economy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>Meritocracy</td>
			<td>Stratified Society, Affirmative Action</td>
			<td>–</td>
			<td>Estate Society</td>
			<td>Caste System, Serfdom</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Industrial Policy</td>
			<td>–</td>
			<td>–</td>
			<td>Services Focus</td>
			<td>Light Industry Focus</td>
			<td>No Focus, Heavy Industry Focus</td>
			<td>Agriculture Focus, Extraction Focus</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Regulatory Structure</td>
			<td>–</td>
			<td>–</td>
			<td>Responsive and Risk Based</td>
			<td>Performance-Based</td>
			<td>Command and Control, Incentive-Based, Management-Based</td>
			<td>–</td>
			<td>Self-Regulation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Corporate Affairs</td>
			<td>–</td>
			<td>–</td>
			<td>Consumer Protection</td>
			<td>Anti-Trust Regulation, Stakeholder Corporations</td>
			<td>–</td>
			<td>Royal Monopolies, Industry Titans, Non-Interference, State Enterprises Only</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Commodity Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>Quality Standards</td>
			<td>Price Controls</td>
			<td>–</td>
			<td>Production Quotas</td>
			<td>No Commodity Regulations</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Environmental Protection</td>
			<td>–</td>
			<td>–</td>
			<td>Pollution Controls, Emission Controls</td>
			<td>Nature Conservation, Net Zero</td>
			<td>Forest Protection</td>
			<td>Industry Bans</td>
			<td>No Environmental Laws</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Land Development</td>
			<td>–</td>
			<td>–</td>
			<td>Growth Controls</td>
			<td>Municipal Zoning, State Directed Development</td>
			<td>Building Codes</td>
			<td>Urban Planning</td>
			<td>Unregulated Development</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Bureaucracy</td>
			<td>–</td>
			<td>–</td>
			<td>Managerial</td>
			<td>Examinations</td>
			<td>Appointments</td>
			<td>Patronage</td>
			<td>Hereditary, Venal Offices</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>Subsidized Tertiary</td>
			<td>Public Schools, Universal Education</td>
			<td>Religious Schools, Elite Schools, Private Schools</td>
			<td>Informal Schooling</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Healthcare</td>
			<td>–</td>
			<td>–</td>
			<td>Universal Healthcare</td>
			<td>Mixed-System Healthcare</td>
			<td>National Health Service</td>
			<td>Traditional Remedies, Charity Clinics, Private Healthcare</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Welfare</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Income Security, Safety Net, Welfare State</td>
			<td>Poor Laws, Universal Basic Income</td>
			<td>Charity Only</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Policing</td>
			<td>–</td>
			<td>–</td>
			<td>Dedicated Police Force</td>
			<td>–</td>
			<td>Local Police Force</td>
			<td>Communal Policing, Private Police</td>
			<td>Paramilitary Police</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Housing</td>
			<td>–</td>
			<td>–</td>
			<td>Housing Projects, Social Housing</td>
			<td>Housing Assistance</td>
			<td>State Housing</td>
			<td>No Public Housing</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Criminal Justice</td>
			<td>–</td>
			<td>–</td>
			<td>Criminal Rehabilitation</td>
			<td>Penitentiary System, Penal Correction</td>
			<td>–</td>
			<td>Political Incarceration, Penal Labor, Severe Punishments</td>
			<td>Arbitrary Justice</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Right of Assembly, Protected Speech</td>
			<td>Socially Regulated</td>
			<td>Censorship</td>
			<td>Outlawed Dissent</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Women's Rights</td>
			<td>–</td>
			<td>–</td>
			<td>Women's Suffrage</td>
			<td>Women in the Workplace, Gender Equality, Gender Equity</td>
			<td>Propertied Women</td>
			<td>Enforced Patriarchy, Legal Guardianship</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Child Growth</td>
			<td>–</td>
			<td>–</td>
			<td>Compulsory Secondary School</td>
			<td>Compulsory Primary School, Compulsory Tertiary Education</td>
			<td>–</td>
			<td>Restricted Child Labor</td>
			<td>Child Soldiers Allowed, Child Labor Allowed</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Drug Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>Drug Legalization, Safe Injection Sites</td>
			<td>Controlled Substances</td>
			<td>Traditional Substances Only</td>
			<td>Alcohol Banned</td>
			<td>Total Prohibition</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Weapon Ownership</td>
			<td>–</td>
			<td>–</td>
			<td>Gun Control</td>
			<td>Firearm Licensing</td>
			<td>Military and Security Only</td>
			<td>Mandatory Ownership</td>
			<td>Unregulated Firearms, Gun Handouts</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Fiscal Management (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Steady Deficit, Expansionary</td>
			<td>Balanced Budget</td>
			<td>Debt Reduction</td>
			<td>Austerity</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic Development (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Infrastructure First</td>
			<td>Industrial Promotion</td>
			<td>Developmental State</td>
			<td>Laissez-Faire</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Welfare State</td>
			<td>–</td>
			<td>Order First, Paternalist</td>
			<td>Night-Watchman State</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Peacetime</td>
			<td>Demobilised</td>
			<td>Armed Peace</td>
			<td>Rearmament</td>
			<td>Total War</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Governance Principles, Role of the Legislature, Election Cycles, Anti-Corruption, Diplomacy, Army Model, Conscription Model, Officer Composition, Navy Model, Trade, Foreign Direct Investment, Colonization, Personal Taxation, Monetary System, Financial System, Property Law, Labor Associations, Work Hours, Worker Protections, Financial Regulations, Pensions, Internal Security, Research System, Judicial Composition, Slavery, Insolvency Law.

</details>

<details>
<summary><b>Ruralists</b>: farms, village rule, tradition, low taxes and no conscription (26 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Centralization</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Decentralized, Fragmented, Confederation</td>
			<td>Devolved</td>
			<td>–</td>
			<td>Centralized</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Citizenship</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Ethnostate, National Supremacy, Racial Segregation</td>
			<td>Subjecthood, Cultural Exclusion</td>
			<td>Cosmopolitanism</td>
			<td>Multiculturalism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Religious Acceptance</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>State Religion, Freedom of Conscience</td>
			<td>Separation of Church and State</td>
			<td>Secularism</td>
			<td>State Atheism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>Armed Neutrality</td>
			<td>Pacifism</td>
			<td>Flexible Policy, Just War Doctrine</td>
			<td>Jingoism, Ideological Interventionism, Collective Security</td>
			<td>Ultramilitarism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Army Model</td>
			<td>–</td>
			<td>–</td>
			<td>National Militia</td>
			<td>Tribal Levies</td>
			<td>Feudal Levies, Abolished Army</td>
			<td>Professional Army, Private Military</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Conscription Model</td>
			<td>–</td>
			<td>–</td>
			<td>No Conscription</td>
			<td>–</td>
			<td>Inherited Service, Limited Conscription</td>
			<td>Service by Requirement</td>
			<td>Impressment, Scraping the Barrel</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Migration</td>
			<td>–</td>
			<td>–</td>
			<td>Closed Borders</td>
			<td>Regulated Migration, Quota Migration, Deportation</td>
			<td>–</td>
			<td>Encouraged Immigration, No Migration Controls, Contract Labor</td>
			<td>No Borders</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Colonization</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>No Colonial Affairs, Frontier Colonization</td>
			<td>Indirect Colonization, Colonial Resettlement, Nation Building, Decolonization</td>
			<td>Colonial Exploitation, Neo-Imperialism</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Personal Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>No Personal Taxation, Proportional, Graduated</td>
			<td>Profit Expropriation</td>
			<td>Poll Taxation</td>
			<td>Class-Based</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Asset Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>No Asset Taxation, Wealth Tax</td>
			<td>Property Valuation</td>
			<td>Yield Tithe, Land Assessment</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Taxation Level</td>
			<td>–</td>
			<td>–</td>
			<td>Low Taxation</td>
			<td>Minimal Taxation</td>
			<td>Moderate Taxation</td>
			<td>High Taxation</td>
			<td>Extreme Taxation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic System</td>
			<td>–</td>
			<td>–</td>
			<td>Agrarian Economy</td>
			<td>Customary Economy</td>
			<td>State Guided Capitalism, Market Socialism</td>
			<td>Extraction Economy, Rentier Economy, Free Market Capitalism</td>
			<td>Command Economy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Financial System</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>No Banking System, Commercial Banking</td>
			<td>Free Banking, Central Bank Interference, Bank Nationalization</td>
			<td>Independent Central Bank</td>
			<td>Capital Markets</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Stratified Society</td>
			<td>Estate Society, Meritocracy</td>
			<td>Caste System, Affirmative Action</td>
			<td>Serfdom</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Property Law</td>
			<td>–</td>
			<td>–</td>
			<td>Property Rights</td>
			<td>Customary Tenure, Cooperative Ownership, Intellectual Property Protections</td>
			<td>–</td>
			<td>–</td>
			<td>Arbitrary Enforcement, State Ownership and Leasing</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Industrial Policy</td>
			<td>–</td>
			<td>–</td>
			<td>Agriculture Focus</td>
			<td>–</td>
			<td>No Focus, Extraction Focus, Light Industry Focus</td>
			<td>Heavy Industry Focus, Services Focus</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Corporate Affairs</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Non-Interference, Anti-Trust Regulation, Consumer Protection, Stakeholder Corporations</td>
			<td>Royal Monopolies, State Enterprises Only</td>
			<td>Industry Titans</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Financial Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>Usury Laws</td>
			<td>Financial Disclosure</td>
			<td>Prudential Regulations, Investment Regulations</td>
			<td>No Financial Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Environmental Protection</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>No Environmental Laws, Pollution Controls, Emission Controls</td>
			<td>Forest Protection, Nature Conservation, Net Zero, Industry Bans</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Informal Schooling, Religious Schools, Public Schools</td>
			<td>Subsidized Tertiary</td>
			<td>Private Schools, Universal Education</td>
			<td>Elite Schools</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Welfare</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Charity Only, Safety Net</td>
			<td>Income Security, Welfare State</td>
			<td>Poor Laws, Universal Basic Income</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Policing</td>
			<td>–</td>
			<td>–</td>
			<td>Local Police Force</td>
			<td>Communal Policing</td>
			<td>Dedicated Police Force</td>
			<td>Private Police</td>
			<td>Paramilitary Police</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Child Growth</td>
			<td>–</td>
			<td>–</td>
			<td>Child Labor Allowed</td>
			<td>Restricted Child Labor</td>
			<td>Compulsory Primary School</td>
			<td>Compulsory Secondary School</td>
			<td>Child Soldiers Allowed, Compulsory Tertiary Education</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Insolvency Law</td>
			<td>–</td>
			<td>–</td>
			<td>Bankruptcy Discharge</td>
			<td>Debt Restructuring</td>
			<td>Creditor Liquidation</td>
			<td>Debtors' Prison</td>
			<td>Peonage</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Drug Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>Traditional Substances Only</td>
			<td>–</td>
			<td>Total Prohibition, Controlled Substances</td>
			<td>Alcohol Banned, Drug Legalization, Safe Injection Sites</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Weapon Ownership</td>
			<td>–</td>
			<td>–</td>
			<td>Unregulated Firearms</td>
			<td>Mandatory Ownership</td>
			<td>Gun Handouts</td>
			<td>Gun Control</td>
			<td>Military and Security Only, Firearm Licensing</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic Development (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Infrastructure First</td>
			<td>Laissez-Faire</td>
			<td>Industrial Promotion, Developmental State</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Night-Watchman State, Paternalist</td>
			<td>Order First, Welfare State</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Demobilised, Peacetime</td>
			<td>Armed Peace</td>
			<td>Rearmament</td>
			<td>Total War</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Governance Principles, Distribution of Power, Role of the Legislature, Political Parties, Election Cycles, Anti-Corruption, Officer Composition, Navy Model, Trade, Foreign Direct Investment, Monetary System, Regulatory Structure, Labor Associations, Work Hours, Worker Protections, Commodity Regulations, Land Development, Bureaucracy, Healthcare, Pensions, Internal Security, Housing, Research System, Criminal Justice, Judicial Composition, Speech, Women's Rights, Slavery, Fiscal Management (policy).

</details>

### Views: Ideological groups

<details>
<summary><b>Moralists</b>: religion, family, temperance and strict justice (18 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>Theocracy</td>
			<td>Monarchy</td>
			<td>Chiefdom, Republic, Corporate State, Social Monarchy, Stratocracy</td>
			<td>–</td>
			<td>Council Republic, AI Governance</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Religious Acceptance</td>
			<td>–</td>
			<td>–</td>
			<td>State Religion</td>
			<td>Freedom of Conscience</td>
			<td>Separation of Church and State</td>
			<td>Secularism</td>
			<td>State Atheism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Anti-Corruption</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Independent Inquiries, Anti-Corruption Agency</td>
			<td>Bribery Laws</td>
			<td>–</td>
			<td>Gifts and Graft</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>Just War Doctrine</td>
			<td>Ideological Interventionism</td>
			<td>Jingoism, Flexible Policy, Collective Security, Armed Neutrality, Pacifism</td>
			<td>Ultramilitarism</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Colonization</td>
			<td>–</td>
			<td>–</td>
			<td>Nation Building</td>
			<td>Frontier Colonization, Indirect Colonization, Colonial Resettlement</td>
			<td>Neo-Imperialism, Decolonization</td>
			<td>No Colonial Affairs, Colonial Exploitation</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Stratified Society, Meritocracy</td>
			<td>Estate Society</td>
			<td>Caste System, Affirmative Action</td>
			<td>Serfdom</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Work Hours</td>
			<td>–</td>
			<td>–</td>
			<td>Work Week Limitations, Right To Rest, Parental Leave</td>
			<td>Weekly Rest Day</td>
			<td>–</td>
			<td>No Work Time Limit</td>
			<td>Voluntary Work</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Financial Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>Usury Laws</td>
			<td>Prudential Regulations</td>
			<td>Financial Disclosure, Investment Regulations</td>
			<td>No Financial Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>Religious Schools</td>
			<td>Private Schools</td>
			<td>Informal Schooling, Elite Schools</td>
			<td>Public Schools</td>
			<td>Subsidized Tertiary, Universal Education</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Healthcare</td>
			<td>–</td>
			<td>–</td>
			<td>Charity Clinics</td>
			<td>Mixed-System Healthcare</td>
			<td>Traditional Remedies, Universal Healthcare</td>
			<td>Private Healthcare, National Health Service</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Welfare</td>
			<td>–</td>
			<td>–</td>
			<td>Charity Only</td>
			<td>–</td>
			<td>Poor Laws, Income Security, Safety Net</td>
			<td>Welfare State</td>
			<td>Universal Basic Income</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Policing</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Dedicated Police Force</td>
			<td>Local Police Force, Communal Policing</td>
			<td>Paramilitary Police</td>
			<td>Private Police</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Criminal Justice</td>
			<td>–</td>
			<td>–</td>
			<td>Severe Punishments</td>
			<td>Penal Labor, Penitentiary System</td>
			<td>Arbitrary Justice, Political Incarceration, Penal Correction</td>
			<td>Criminal Rehabilitation</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Judicial Composition</td>
			<td>–</td>
			<td>–</td>
			<td>Religious Law</td>
			<td>Customary</td>
			<td>Inquisitive</td>
			<td>Restorative, Adversarial</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>Censorship</td>
			<td>Socially Regulated</td>
			<td>Outlawed Dissent</td>
			<td>Right of Assembly</td>
			<td>Protected Speech</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Women's Rights</td>
			<td>–</td>
			<td>–</td>
			<td>Legal Guardianship</td>
			<td>Enforced Patriarchy, Propertied Women</td>
			<td>–</td>
			<td>Women in the Workplace, Women's Suffrage</td>
			<td>Gender Equality, Gender Equity</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Child Growth</td>
			<td>–</td>
			<td>–</td>
			<td>Restricted Child Labor</td>
			<td>Compulsory Primary School</td>
			<td>Compulsory Secondary School</td>
			<td>Child Labor Allowed, Compulsory Tertiary Education</td>
			<td>Child Soldiers Allowed</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Drug Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>Total Prohibition, Alcohol Banned</td>
			<td>–</td>
			<td>Traditional Substances Only, Controlled Substances</td>
			<td>–</td>
			<td>Drug Legalization, Safe Injection Sites</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Paternalist</td>
			<td>Order First</td>
			<td>–</td>
			<td>Night-Watchman State, Welfare State</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Peacetime, Armed Peace</td>
			<td>Demobilised</td>
			<td>Rearmament</td>
			<td>Total War</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Distribution of Power, Role of the Legislature, Centralization, Citizenship, Political Parties, Election Cycles, Army Model, Conscription Model, Officer Composition, Navy Model, Trade, Foreign Direct Investment, Migration, Personal Taxation, Asset Taxation, Taxation Level, Economic System, Monetary System, Financial System, Property Law, Industrial Policy, Regulatory Structure, Corporate Affairs, Labor Associations, Worker Protections, Commodity Regulations, Environmental Protection, Land Development, Bureaucracy, Pensions, Internal Security, Housing, Research System, Slavery, Insolvency Law, Weapon Ownership, Fiscal Management (policy), Economic Development (policy).

</details>

<details>
<summary><b>Patriots</b>: nation, army, navy and protected trade (20 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Centralization</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Centralized</td>
			<td>Devolved</td>
			<td>Fragmented, Confederation</td>
			<td>Decentralized</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Citizenship</td>
			<td>–</td>
			<td>–</td>
			<td>National Supremacy</td>
			<td>Ethnostate, Racial Segregation</td>
			<td>Subjecthood, Cultural Exclusion</td>
			<td>Cosmopolitanism</td>
			<td>Multiculturalism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Religious Acceptance</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>State Religion, Freedom of Conscience</td>
			<td>Separation of Church and State, Secularism</td>
			<td>–</td>
			<td>State Atheism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Anti-Corruption</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Bribery Laws, Independent Inquiries, Anti-Corruption Agency</td>
			<td>–</td>
			<td>Gifts and Graft</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>Ultramilitarism, Jingoism</td>
			<td>Flexible Policy, Just War Doctrine, Armed Neutrality</td>
			<td>Ideological Interventionism</td>
			<td>Collective Security</td>
			<td>Pacifism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Army Model</td>
			<td>–</td>
			<td>–</td>
			<td>Professional Army</td>
			<td>National Militia</td>
			<td>–</td>
			<td>Tribal Levies, Feudal Levies</td>
			<td>Private Military, Abolished Army</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Conscription Model</td>
			<td>–</td>
			<td>–</td>
			<td>Limited Conscription</td>
			<td>Service by Requirement</td>
			<td>Inherited Service, Scraping the Barrel</td>
			<td>Impressment</td>
			<td>No Conscription</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Officer Composition</td>
			<td>–</td>
			<td>–</td>
			<td>Professional Officers</td>
			<td>–</td>
			<td>Aristocratic Officers, Politicized Officers, Elected Officers</td>
			<td>Military Caste, Purchased Commissions</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Navy Model</td>
			<td>–</td>
			<td>–</td>
			<td>Capital Fleet</td>
			<td>Raiding Fleet</td>
			<td>Diplomatic Fleet, Merchant Fleet, Coastal Defense</td>
			<td>–</td>
			<td>No Permanent Navy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Trade</td>
			<td>–</td>
			<td>–</td>
			<td>Protectionism</td>
			<td>Autarky, Mercantilism, Strategic Controls</td>
			<td>State Controlled Trade, Export Oriented</td>
			<td>Free Trade</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Foreign Direct Investment</td>
			<td>–</td>
			<td>–</td>
			<td>Foreign Investment Banned</td>
			<td>Capital Controls</td>
			<td>Regulated Foreign Investment</td>
			<td>FDI Encouraged</td>
			<td>Foreign Concessions</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Migration</td>
			<td>–</td>
			<td>–</td>
			<td>Quota Migration</td>
			<td>Regulated Migration, Closed Borders, Deportation</td>
			<td>–</td>
			<td>No Migration Controls, Contract Labor</td>
			<td>No Borders, Encouraged Immigration</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Colonization</td>
			<td>–</td>
			<td>–</td>
			<td>Frontier Colonization, Colonial Resettlement</td>
			<td>Indirect Colonization, Colonial Exploitation, Neo-Imperialism</td>
			<td>–</td>
			<td>No Colonial Affairs, Nation Building</td>
			<td>Decolonization</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Worker Protections</td>
			<td>–</td>
			<td>–</td>
			<td>Offshoring Protections</td>
			<td>–</td>
			<td>No Worker Protections, Workplace Safety Standards, Workers' Compensation, Minimum Wage, Employment Security, Automation Protections</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Welfare</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Income Security, Poor Laws</td>
			<td>Charity Only, Safety Net, Welfare State</td>
			<td>–</td>
			<td>Universal Basic Income</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Pensions</td>
			<td>–</td>
			<td>–</td>
			<td>Public Servant Pensions, Old-Age Pensions, Disability Pensions</td>
			<td>Military Pensions</td>
			<td>–</td>
			<td>No Pensions</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Policing</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Dedicated Police Force, Paramilitary Police</td>
			<td>Local Police Force</td>
			<td>Communal Policing, Private Police</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Internal Security</td>
			<td>–</td>
			<td>–</td>
			<td>National Guard</td>
			<td>Domestic Intelligence</td>
			<td>Regional Bailiffs, Secret Police, Police State</td>
			<td>Guaranteed Liberties</td>
			<td>No Home Affairs</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Socially Regulated, Censorship</td>
			<td>Outlawed Dissent, Right of Assembly</td>
			<td>Protected Speech</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Weapon Ownership</td>
			<td>–</td>
			<td>–</td>
			<td>Mandatory Ownership</td>
			<td>Unregulated Firearms, Gun Handouts</td>
			<td>Gun Control</td>
			<td>Military and Security Only, Firearm Licensing</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Order First, Paternalist</td>
			<td>Welfare State</td>
			<td>Night-Watchman State</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Rearmament</td>
			<td>Armed Peace, Total War</td>
			<td>–</td>
			<td>Peacetime</td>
			<td>Demobilised</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Governance Principles, Distribution of Power, Role of the Legislature, Political Parties, Election Cycles, Personal Taxation, Asset Taxation, Taxation Level, Economic System, Monetary System, Financial System, Social Mobility, Property Law, Industrial Policy, Regulatory Structure, Corporate Affairs, Labor Associations, Work Hours, Financial Regulations, Commodity Regulations, Environmental Protection, Land Development, Bureaucracy, Education System, Healthcare, Housing, Research System, Criminal Justice, Judicial Composition, Women's Rights, Child Growth, Slavery, Insolvency Law, Drug Regulations, Fiscal Management (policy), Economic Development (policy).

</details>

<details>
<summary><b>Agrarians</b>: land for those who work it, cheap credit, votes and local rule (28 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Republic</td>
			<td>Chiefdom, Monarchy, Theocracy, Corporate State, Social Monarchy, Stratocracy</td>
			<td>Council Republic</td>
			<td>AI Governance</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>Universal Suffrage, Direct Democracy</td>
			<td>Census Voting</td>
			<td>Wealth Voting, Anarchy</td>
			<td>Single-Party State, Autocracy, Landed Voting</td>
			<td>Oligarchy, Technocracy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Role of the Legislature</td>
			<td>–</td>
			<td>–</td>
			<td>Separation of Powers, Directoral Government</td>
			<td>Parliamentary Government, Rationalized Parliament</td>
			<td>–</td>
			<td>Consultative Assembly, Crown in Council, Party-State Assembly</td>
			<td>Executive Legislation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Centralization</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Confederation, Devolved</td>
			<td>Decentralized, Fragmented</td>
			<td>–</td>
			<td>Centralized</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Political Parties</td>
			<td>–</td>
			<td>–</td>
			<td>Secret Ballots</td>
			<td>Non-Partisan Commissions</td>
			<td>Non-Secret Ballots</td>
			<td>Harassment, Patronage Politics</td>
			<td>Only Underground</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Election Cycles</td>
			<td>–</td>
			<td>–</td>
			<td>Term Elections</td>
			<td>Term and Snap Elections</td>
			<td>–</td>
			<td>Snap Elections</td>
			<td>No Elections</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Anti-Corruption</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Independent Inquiries</td>
			<td>Bribery Laws, Anti-Corruption Agency</td>
			<td>–</td>
			<td>Gifts and Graft</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Army Model</td>
			<td>–</td>
			<td>–</td>
			<td>National Militia</td>
			<td>–</td>
			<td>Tribal Levies, Abolished Army</td>
			<td>Professional Army, Private Military</td>
			<td>Feudal Levies</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Trade</td>
			<td>–</td>
			<td>–</td>
			<td>Export Oriented</td>
			<td>Free Trade</td>
			<td>Strategic Controls</td>
			<td>Autarky, State Controlled Trade, Mercantilism, Protectionism</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Migration</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Regulated Migration, Quota Migration</td>
			<td>Encouraged Immigration, No Migration Controls, Closed Borders</td>
			<td>No Borders, Deportation</td>
			<td>Contract Labor</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Colonization</td>
			<td>–</td>
			<td>–</td>
			<td>Frontier Colonization</td>
			<td>No Colonial Affairs, Colonial Resettlement</td>
			<td>Nation Building, Decolonization</td>
			<td>Indirect Colonization, Neo-Imperialism</td>
			<td>Colonial Exploitation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Personal Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>Graduated</td>
			<td>Proportional</td>
			<td>No Personal Taxation, Profit Expropriation</td>
			<td>Class-Based</td>
			<td>Poll Taxation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Asset Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Property Valuation</td>
			<td>No Asset Taxation, Wealth Tax</td>
			<td>Land Assessment</td>
			<td>Yield Tithe</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Taxation Level</td>
			<td>–</td>
			<td>–</td>
			<td>Minimal Taxation</td>
			<td>Low Taxation</td>
			<td>Moderate Taxation</td>
			<td>High Taxation</td>
			<td>Extreme Taxation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic System</td>
			<td>–</td>
			<td>–</td>
			<td>Agrarian Economy</td>
			<td>Customary Economy</td>
			<td>State Guided Capitalism, Market Socialism</td>
			<td>Extraction Economy, Free Market Capitalism, Command Economy</td>
			<td>Rentier Economy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Monetary System</td>
			<td>–</td>
			<td>–</td>
			<td>Dual Commodity Standard</td>
			<td>Mixed Standard, Fiat Standard</td>
			<td>No Standard</td>
			<td>Pegged Currency</td>
			<td>Single Commodity Standard</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Financial System</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Central Bank Interference, Bank Nationalization</td>
			<td>No Banking System, Commercial Banking, Free Banking</td>
			<td>Capital Markets, Independent Central Bank</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Meritocracy</td>
			<td>Stratified Society, Affirmative Action</td>
			<td>Estate Society</td>
			<td>Caste System, Serfdom</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Property Law</td>
			<td>–</td>
			<td>–</td>
			<td>Cooperative Ownership</td>
			<td>Customary Tenure, Property Rights</td>
			<td>–</td>
			<td>State Ownership and Leasing, Intellectual Property Protections</td>
			<td>Arbitrary Enforcement</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Industrial Policy</td>
			<td>–</td>
			<td>–</td>
			<td>Agriculture Focus</td>
			<td>–</td>
			<td>No Focus, Light Industry Focus</td>
			<td>Extraction Focus, Services Focus</td>
			<td>Heavy Industry Focus</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Corporate Affairs</td>
			<td>–</td>
			<td>–</td>
			<td>Anti-Trust Regulation</td>
			<td>Consumer Protection, Stakeholder Corporations</td>
			<td>State Enterprises Only</td>
			<td>Non-Interference</td>
			<td>Royal Monopolies, Industry Titans</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Financial Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>Usury Laws</td>
			<td>Financial Disclosure, Prudential Regulations, Investment Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>No Financial Regulations</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Commodity Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Production Quotas</td>
			<td>Quality Standards, Price Controls</td>
			<td>No Commodity Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Bureaucracy</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Examinations</td>
			<td>Appointments</td>
			<td>Patronage, Managerial</td>
			<td>Hereditary, Venal Offices</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>Public Schools</td>
			<td>Subsidized Tertiary</td>
			<td>Informal Schooling, Religious Schools, Universal Education</td>
			<td>Private Schools</td>
			<td>Elite Schools</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Welfare</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Income Security, Safety Net, Welfare State</td>
			<td>Universal Basic Income</td>
			<td>Charity Only</td>
			<td>Poor Laws</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Slavery</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Gradual Emancipation, Slavery Banned</td>
			<td>Colonial Slavery</td>
			<td>Legacy Slavery</td>
			<td>Slave Trade</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Insolvency Law</td>
			<td>–</td>
			<td>–</td>
			<td>Bankruptcy Discharge, Debt Restructuring</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Peonage, Debtors' Prison, Creditor Liquidation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Fiscal Management (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Steady Deficit, Expansionary</td>
			<td>Balanced Budget</td>
			<td>Debt Reduction</td>
			<td>Austerity</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic Development (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Infrastructure First</td>
			<td>–</td>
			<td>Developmental State</td>
			<td>Laissez-Faire, Industrial Promotion</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Welfare State</td>
			<td>Night-Watchman State, Paternalist</td>
			<td>Order First</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Peacetime</td>
			<td>Demobilised</td>
			<td>Armed Peace</td>
			<td>Rearmament</td>
			<td>Total War</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Citizenship, Religious Acceptance, Diplomacy, Conscription Model, Officer Composition, Navy Model, Foreign Direct Investment, Regulatory Structure, Labor Associations, Work Hours, Worker Protections, Environmental Protection, Land Development, Healthcare, Pensions, Policing, Internal Security, Housing, Research System, Criminal Justice, Judicial Composition, Speech, Women's Rights, Child Growth, Drug Regulations, Weapon Ownership.

</details>

<details>
<summary><b>Anarchists</b>: no state, no police, no ranks and no bosses (32 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Council Republic</td>
			<td>–</td>
			<td>Chiefdom, Republic</td>
			<td>Monarchy, Theocracy, Corporate State, Social Monarchy, AI Governance, Stratocracy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>Direct Democracy, Anarchy</td>
			<td>–</td>
			<td>Universal Suffrage</td>
			<td>Census Voting</td>
			<td>Single-Party State, Autocracy, Oligarchy, Technocracy, Landed Voting, Wealth Voting</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Role of the Legislature</td>
			<td>–</td>
			<td>–</td>
			<td>Directoral Government</td>
			<td>–</td>
			<td>–</td>
			<td>Separation of Powers, Parliamentary Government</td>
			<td>Executive Legislation, Consultative Assembly, Crown in Council, Rationalized Parliament, Party-State Assembly</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Centralization</td>
			<td>–</td>
			<td>–</td>
			<td>Decentralized</td>
			<td>Fragmented, Confederation</td>
			<td>Devolved</td>
			<td>–</td>
			<td>Centralized</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Citizenship</td>
			<td>–</td>
			<td>–</td>
			<td>Multiculturalism</td>
			<td>Cosmopolitanism</td>
			<td>–</td>
			<td>Cultural Exclusion</td>
			<td>Subjecthood, Ethnostate, National Supremacy, Racial Segregation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Religious Acceptance</td>
			<td>–</td>
			<td>–</td>
			<td>Secularism</td>
			<td>Separation of Church and State, State Atheism</td>
			<td>Freedom of Conscience</td>
			<td>–</td>
			<td>State Religion</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Political Parties</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Secret Ballots, Non-Partisan Commissions</td>
			<td>Non-Secret Ballots</td>
			<td>Patronage Politics</td>
			<td>Only Underground, Harassment</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>Pacifism</td>
			<td>–</td>
			<td>Ideological Interventionism, Flexible Policy, Just War Doctrine, Collective Security, Armed Neutrality</td>
			<td>–</td>
			<td>Ultramilitarism, Jingoism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Army Model</td>
			<td>–</td>
			<td>–</td>
			<td>Abolished Army</td>
			<td>National Militia</td>
			<td>Tribal Levies</td>
			<td>–</td>
			<td>Feudal Levies, Professional Army, Private Military</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Conscription Model</td>
			<td>–</td>
			<td>–</td>
			<td>No Conscription</td>
			<td>–</td>
			<td>–</td>
			<td>Limited Conscription</td>
			<td>Inherited Service, Impressment, Service by Requirement, Scraping the Barrel</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Officer Composition</td>
			<td>–</td>
			<td>–</td>
			<td>Elected Officers</td>
			<td>–</td>
			<td>–</td>
			<td>Professional Officers, Politicized Officers</td>
			<td>Military Caste, Aristocratic Officers, Purchased Commissions</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Migration</td>
			<td>–</td>
			<td>–</td>
			<td>No Borders</td>
			<td>Encouraged Immigration, No Migration Controls</td>
			<td>–</td>
			<td>Regulated Migration</td>
			<td>Quota Migration, Contract Labor, Closed Borders, Deportation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Colonization</td>
			<td>–</td>
			<td>–</td>
			<td>No Colonial Affairs, Decolonization</td>
			<td>–</td>
			<td>–</td>
			<td>Frontier Colonization, Indirect Colonization</td>
			<td>Colonial Resettlement, Colonial Exploitation, Nation Building, Neo-Imperialism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Personal Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>No Personal Taxation</td>
			<td>Profit Expropriation</td>
			<td>–</td>
			<td>Proportional, Graduated</td>
			<td>Poll Taxation, Class-Based</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Taxation Level</td>
			<td>–</td>
			<td>–</td>
			<td>Minimal Taxation</td>
			<td>Low Taxation</td>
			<td>–</td>
			<td>Moderate Taxation</td>
			<td>High Taxation, Extreme Taxation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic System</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Market Socialism</td>
			<td>Customary Economy, Agrarian Economy</td>
			<td>State Guided Capitalism</td>
			<td>Extraction Economy, Rentier Economy, Free Market Capitalism, Command Economy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Affirmative Action</td>
			<td>Meritocracy</td>
			<td>Stratified Society</td>
			<td>Caste System, Serfdom, Estate Society</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Property Law</td>
			<td>–</td>
			<td>–</td>
			<td>Cooperative Ownership</td>
			<td>Customary Tenure</td>
			<td>–</td>
			<td>–</td>
			<td>Arbitrary Enforcement, State Ownership and Leasing, Property Rights, Intellectual Property Protections</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Corporate Affairs</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Stakeholder Corporations</td>
			<td>Anti-Trust Regulation, Consumer Protection</td>
			<td>–</td>
			<td>Royal Monopolies, Industry Titans, Non-Interference, State Enterprises Only</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Labor Associations</td>
			<td>–</td>
			<td>–</td>
			<td>Factory Councils</td>
			<td>Right To Associate, Union Protections</td>
			<td>–</td>
			<td>Guild System</td>
			<td>Combination Acts, Anti-Strike Laws, Corporatized Unions</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Work Hours</td>
			<td>–</td>
			<td>–</td>
			<td>Parental Leave</td>
			<td>Right To Rest</td>
			<td>Work Week Limitations, Voluntary Work</td>
			<td>Weekly Rest Day</td>
			<td>No Work Time Limit</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Informal Schooling, Universal Education</td>
			<td>Subsidized Tertiary</td>
			<td>Private Schools, Public Schools</td>
			<td>Religious Schools, Elite Schools</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Policing</td>
			<td>–</td>
			<td>–</td>
			<td>Communal Policing</td>
			<td>–</td>
			<td>Local Police Force</td>
			<td>–</td>
			<td>Dedicated Police Force, Paramilitary Police, Private Police</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Internal Security</td>
			<td>–</td>
			<td>–</td>
			<td>No Home Affairs, Guaranteed Liberties</td>
			<td>–</td>
			<td>–</td>
			<td>Regional Bailiffs, National Guard</td>
			<td>Domestic Intelligence, Secret Police, Police State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Criminal Justice</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Criminal Rehabilitation</td>
			<td>Penal Correction</td>
			<td>Penitentiary System</td>
			<td>Arbitrary Justice, Political Incarceration, Penal Labor, Severe Punishments</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Judicial Composition</td>
			<td>–</td>
			<td>–</td>
			<td>Restorative</td>
			<td>Customary</td>
			<td>Adversarial</td>
			<td>–</td>
			<td>Inquisitive, Religious Law</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>Protected Speech</td>
			<td>Right of Assembly</td>
			<td>–</td>
			<td>Socially Regulated</td>
			<td>Outlawed Dissent, Censorship</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Women's Rights</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Gender Equality</td>
			<td>Women's Suffrage, Gender Equity</td>
			<td>Women in the Workplace</td>
			<td>Enforced Patriarchy, Legal Guardianship, Propertied Women</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Slavery</td>
			<td>–</td>
			<td>–</td>
			<td>Slavery Banned</td>
			<td>–</td>
			<td>Gradual Emancipation</td>
			<td>–</td>
			<td>Slave Trade, Colonial Slavery, Legacy Slavery</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Insolvency Law</td>
			<td>–</td>
			<td>–</td>
			<td>Bankruptcy Discharge</td>
			<td>Debt Restructuring</td>
			<td>–</td>
			<td>–</td>
			<td>Peonage, Debtors' Prison, Creditor Liquidation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Drug Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>Drug Legalization</td>
			<td>Safe Injection Sites</td>
			<td>Traditional Substances Only</td>
			<td>Controlled Substances</td>
			<td>Total Prohibition, Alcohol Banned</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Weapon Ownership</td>
			<td>–</td>
			<td>–</td>
			<td>Gun Handouts</td>
			<td>Unregulated Firearms</td>
			<td>Mandatory Ownership</td>
			<td>Firearm Licensing</td>
			<td>Military and Security Only, Gun Control</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Night-Watchman State</td>
			<td>Welfare State</td>
			<td>Paternalist</td>
			<td>Order First</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Demobilised</td>
			<td>Peacetime</td>
			<td>–</td>
			<td>Armed Peace</td>
			<td>Rearmament, Total War</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Election Cycles, Anti-Corruption, Navy Model, Trade, Foreign Direct Investment, Asset Taxation, Monetary System, Financial System, Industrial Policy, Regulatory Structure, Worker Protections, Financial Regulations, Commodity Regulations, Environmental Protection, Land Development, Bureaucracy, Healthcare, Welfare, Pensions, Housing, Research System, Child Growth, Fiscal Management (policy), Economic Development (policy).

</details>

<details>
<summary><b>Environmentalists</b>: nature, clean industry, peace and local democracy (13 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>Collective Security, Pacifism</td>
			<td>Just War Doctrine</td>
			<td>Flexible Policy, Armed Neutrality</td>
			<td>Ideological Interventionism</td>
			<td>Ultramilitarism, Jingoism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Conscription Model</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>No Conscription</td>
			<td>Inherited Service, Limited Conscription</td>
			<td>Impressment, Service by Requirement</td>
			<td>Scraping the Barrel</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Colonization</td>
			<td>–</td>
			<td>–</td>
			<td>Decolonization</td>
			<td>Nation Building</td>
			<td>No Colonial Affairs, Indirect Colonization</td>
			<td>Neo-Imperialism</td>
			<td>Frontier Colonization, Colonial Resettlement, Colonial Exploitation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic System</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Agrarian Economy, State Guided Capitalism, Market Socialism</td>
			<td>Customary Economy</td>
			<td>Rentier Economy, Free Market Capitalism, Command Economy</td>
			<td>Extraction Economy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Industrial Policy</td>
			<td>–</td>
			<td>–</td>
			<td>Services Focus</td>
			<td>Light Industry Focus</td>
			<td>No Focus, Agriculture Focus</td>
			<td>–</td>
			<td>Extraction Focus, Heavy Industry Focus</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Regulatory Structure</td>
			<td>–</td>
			<td>–</td>
			<td>Command and Control</td>
			<td>Performance-Based, Responsive and Risk Based</td>
			<td>Incentive-Based, Management-Based</td>
			<td>–</td>
			<td>Self-Regulation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Corporate Affairs</td>
			<td>–</td>
			<td>–</td>
			<td>Consumer Protection, Stakeholder Corporations</td>
			<td>Anti-Trust Regulation</td>
			<td>Royal Monopolies, State Enterprises Only</td>
			<td>–</td>
			<td>Industry Titans, Non-Interference</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Commodity Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Quality Standards, Production Quotas</td>
			<td>Price Controls</td>
			<td>–</td>
			<td>No Commodity Regulations</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Environmental Protection</td>
			<td>–</td>
			<td>–</td>
			<td>Net Zero, Industry Bans</td>
			<td>Emission Controls</td>
			<td>Pollution Controls</td>
			<td>Nature Conservation</td>
			<td>No Environmental Laws, Forest Protection</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Land Development</td>
			<td>–</td>
			<td>–</td>
			<td>Growth Controls</td>
			<td>Urban Planning, Building Codes, Municipal Zoning</td>
			<td>–</td>
			<td>State Directed Development</td>
			<td>Unregulated Development</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Welfare</td>
			<td>–</td>
			<td>–</td>
			<td>Universal Basic Income</td>
			<td>Welfare State</td>
			<td>Income Security, Safety Net</td>
			<td>Charity Only, Poor Laws</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>Protected Speech</td>
			<td>Right of Assembly</td>
			<td>Socially Regulated</td>
			<td>Outlawed Dissent, Censorship</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Weapon Ownership</td>
			<td>–</td>
			<td>–</td>
			<td>Firearm Licensing</td>
			<td>Gun Control</td>
			<td>Military and Security Only</td>
			<td>–</td>
			<td>Unregulated Firearms, Mandatory Ownership, Gun Handouts</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic Development (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Infrastructure First</td>
			<td>Laissez-Faire, Developmental State</td>
			<td>Industrial Promotion</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Demobilised</td>
			<td>Peacetime</td>
			<td>–</td>
			<td>Armed Peace</td>
			<td>Rearmament, Total War</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Governance Principles, Distribution of Power, Role of the Legislature, Centralization, Citizenship, Religious Acceptance, Political Parties, Election Cycles, Anti-Corruption, Army Model, Officer Composition, Navy Model, Trade, Foreign Direct Investment, Migration, Personal Taxation, Asset Taxation, Taxation Level, Monetary System, Financial System, Social Mobility, Property Law, Labor Associations, Work Hours, Worker Protections, Financial Regulations, Bureaucracy, Education System, Healthcare, Pensions, Policing, Internal Security, Housing, Research System, Criminal Justice, Judicial Composition, Women's Rights, Child Growth, Slavery, Insolvency Law, Drug Regulations, Fiscal Management (policy), Sociopolitical Policy (policy).

</details>

<details>
<summary><b>Communists</b>: common ownership, equality, atheism and world revolution (35 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>Council Republic</td>
			<td>–</td>
			<td>AI Governance</td>
			<td>Republic, Corporate State</td>
			<td>Chiefdom, Monarchy, Theocracy, Social Monarchy, Stratocracy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>Direct Democracy, Anarchy</td>
			<td>Universal Suffrage</td>
			<td>Single-Party State</td>
			<td>Technocracy, Census Voting</td>
			<td>Autocracy, Oligarchy, Landed Voting, Wealth Voting</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Role of the Legislature</td>
			<td>–</td>
			<td>–</td>
			<td>Directoral Government</td>
			<td>Party-State Assembly</td>
			<td>Parliamentary Government</td>
			<td>Executive Legislation, Separation of Powers, Rationalized Parliament</td>
			<td>Consultative Assembly, Crown in Council</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Centralization</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Centralized</td>
			<td>Confederation, Devolved</td>
			<td>Decentralized, Fragmented</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Citizenship</td>
			<td>–</td>
			<td>–</td>
			<td>Multiculturalism</td>
			<td>Cosmopolitanism</td>
			<td>Cultural Exclusion</td>
			<td>Racial Segregation</td>
			<td>Subjecthood, Ethnostate, National Supremacy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Religious Acceptance</td>
			<td>–</td>
			<td>–</td>
			<td>State Atheism</td>
			<td>Secularism</td>
			<td>Separation of Church and State</td>
			<td>Freedom of Conscience</td>
			<td>State Religion</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Political Parties</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Secret Ballots, Non-Partisan Commissions</td>
			<td>Non-Secret Ballots</td>
			<td>Patronage Politics</td>
			<td>Only Underground, Harassment</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>Ideological Interventionism</td>
			<td>–</td>
			<td>Flexible Policy, Just War Doctrine, Collective Security, Armed Neutrality, Pacifism</td>
			<td>Ultramilitarism</td>
			<td>Jingoism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Army Model</td>
			<td>–</td>
			<td>–</td>
			<td>National Militia</td>
			<td>–</td>
			<td>Abolished Army</td>
			<td>Tribal Levies, Professional Army</td>
			<td>Feudal Levies, Private Military</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Trade</td>
			<td>–</td>
			<td>–</td>
			<td>State Controlled Trade</td>
			<td>Autarky, Strategic Controls</td>
			<td>Protectionism</td>
			<td>Mercantilism, Export Oriented</td>
			<td>Free Trade</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Foreign Direct Investment</td>
			<td>–</td>
			<td>–</td>
			<td>Foreign Investment Banned, Capital Controls</td>
			<td>–</td>
			<td>Regulated Foreign Investment</td>
			<td>FDI Encouraged</td>
			<td>Foreign Concessions</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Migration</td>
			<td>–</td>
			<td>–</td>
			<td>No Borders</td>
			<td>Encouraged Immigration, No Migration Controls</td>
			<td>Regulated Migration</td>
			<td>Quota Migration</td>
			<td>Contract Labor, Closed Borders, Deportation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Colonization</td>
			<td>–</td>
			<td>–</td>
			<td>Decolonization</td>
			<td>No Colonial Affairs, Nation Building</td>
			<td>–</td>
			<td>Frontier Colonization, Indirect Colonization</td>
			<td>Colonial Resettlement, Colonial Exploitation, Neo-Imperialism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Personal Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>Profit Expropriation</td>
			<td>Graduated</td>
			<td>No Personal Taxation</td>
			<td>Proportional</td>
			<td>Poll Taxation, Class-Based</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Asset Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>Wealth Tax</td>
			<td>–</td>
			<td>Property Valuation</td>
			<td>No Asset Taxation, Land Assessment</td>
			<td>Yield Tithe</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Taxation Level</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>High Taxation, Extreme Taxation</td>
			<td>Moderate Taxation</td>
			<td>Minimal Taxation, Low Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic System</td>
			<td>–</td>
			<td>–</td>
			<td>Command Economy</td>
			<td>Market Socialism</td>
			<td>–</td>
			<td>Customary Economy, Agrarian Economy, State Guided Capitalism</td>
			<td>Extraction Economy, Rentier Economy, Free Market Capitalism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Financial System</td>
			<td>–</td>
			<td>–</td>
			<td>Bank Nationalization</td>
			<td>–</td>
			<td>No Banking System, Central Bank Interference</td>
			<td>Commercial Banking, Independent Central Bank</td>
			<td>Free Banking, Capital Markets</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>Affirmative Action</td>
			<td>–</td>
			<td>Meritocracy</td>
			<td>–</td>
			<td>Caste System, Serfdom, Estate Society, Stratified Society</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Property Law</td>
			<td>–</td>
			<td>–</td>
			<td>Cooperative Ownership</td>
			<td>State Ownership and Leasing</td>
			<td>Customary Tenure</td>
			<td>Arbitrary Enforcement</td>
			<td>Property Rights, Intellectual Property Protections</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Corporate Affairs</td>
			<td>–</td>
			<td>–</td>
			<td>State Enterprises Only</td>
			<td>Stakeholder Corporations</td>
			<td>Consumer Protection</td>
			<td>Anti-Trust Regulation</td>
			<td>Royal Monopolies, Industry Titans, Non-Interference</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Labor Associations</td>
			<td>–</td>
			<td>–</td>
			<td>Factory Councils</td>
			<td>–</td>
			<td>–</td>
			<td>Union Protections, Corporatized Unions</td>
			<td>Guild System, Combination Acts, Anti-Strike Laws, Right To Associate</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Work Hours</td>
			<td>–</td>
			<td>–</td>
			<td>Right To Rest, Parental Leave</td>
			<td>–</td>
			<td>Work Week Limitations, Voluntary Work</td>
			<td>Weekly Rest Day</td>
			<td>No Work Time Limit</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Worker Protections</td>
			<td>–</td>
			<td>–</td>
			<td>Employment Security</td>
			<td>Minimum Wage, Offshoring Protections</td>
			<td>Workers' Compensation, Automation Protections</td>
			<td>Workplace Safety Standards</td>
			<td>No Worker Protections</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Commodity Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>Production Quotas</td>
			<td>Price Controls</td>
			<td>Quality Standards</td>
			<td>–</td>
			<td>No Commodity Regulations</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Bureaucracy</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Examinations</td>
			<td>Appointments, Managerial</td>
			<td>Patronage</td>
			<td>Hereditary, Venal Offices</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>Universal Education</td>
			<td>Subsidized Tertiary</td>
			<td>Public Schools</td>
			<td>Informal Schooling</td>
			<td>Religious Schools, Elite Schools, Private Schools</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Healthcare</td>
			<td>–</td>
			<td>–</td>
			<td>National Health Service</td>
			<td>Universal Healthcare</td>
			<td>–</td>
			<td>Traditional Remedies, Charity Clinics, Mixed-System Healthcare</td>
			<td>Private Healthcare</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Welfare</td>
			<td>–</td>
			<td>–</td>
			<td>Universal Basic Income</td>
			<td>Welfare State</td>
			<td>Safety Net</td>
			<td>Income Security</td>
			<td>Charity Only, Poor Laws</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Pensions</td>
			<td>–</td>
			<td>–</td>
			<td>Disability Pensions</td>
			<td>Old-Age Pensions</td>
			<td>–</td>
			<td>No Pensions, Military Pensions, Public Servant Pensions</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Housing</td>
			<td>–</td>
			<td>–</td>
			<td>State Housing</td>
			<td>Social Housing</td>
			<td>Housing Projects</td>
			<td>Housing Assistance</td>
			<td>No Public Housing</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Women's Rights</td>
			<td>–</td>
			<td>–</td>
			<td>Gender Equality, Gender Equity</td>
			<td>–</td>
			<td>Women in the Workplace, Women's Suffrage</td>
			<td>–</td>
			<td>Enforced Patriarchy, Legal Guardianship, Propertied Women</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Child Growth</td>
			<td>–</td>
			<td>–</td>
			<td>Compulsory Secondary School, Compulsory Tertiary Education</td>
			<td>Compulsory Primary School</td>
			<td>–</td>
			<td>Restricted Child Labor</td>
			<td>Child Soldiers Allowed, Child Labor Allowed</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Slavery</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Slavery Banned</td>
			<td>–</td>
			<td>Gradual Emancipation</td>
			<td>Slave Trade, Colonial Slavery, Legacy Slavery</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Insolvency Law</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Bankruptcy Discharge, Debt Restructuring</td>
			<td>–</td>
			<td>Peonage, Debtors' Prison, Creditor Liquidation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic Development (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Developmental State</td>
			<td>Infrastructure First, Industrial Promotion</td>
			<td>–</td>
			<td>Laissez-Faire</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Welfare State</td>
			<td>–</td>
			<td>Order First, Paternalist</td>
			<td>Night-Watchman State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Demobilised</td>
			<td>Peacetime, Armed Peace</td>
			<td>Rearmament, Total War</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Election Cycles, Anti-Corruption, Conscription Model, Officer Composition, Navy Model, Monetary System, Industrial Policy, Regulatory Structure, Financial Regulations, Environmental Protection, Land Development, Policing, Internal Security, Research System, Criminal Justice, Judicial Composition, Speech, Drug Regulations, Weapon Ownership, Fiscal Management (policy).

</details>

<details>
<summary><b>Vanguardists</b>: one party, a command economy and a strong state (39 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>Council Republic</td>
			<td>–</td>
			<td>AI Governance</td>
			<td>Republic, Corporate State</td>
			<td>Chiefdom, Monarchy, Theocracy, Social Monarchy, Stratocracy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>Single-Party State</td>
			<td>Technocracy</td>
			<td>Autocracy</td>
			<td>Universal Suffrage, Direct Democracy</td>
			<td>Oligarchy, Landed Voting, Wealth Voting, Census Voting, Anarchy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Role of the Legislature</td>
			<td>–</td>
			<td>–</td>
			<td>Party-State Assembly</td>
			<td>–</td>
			<td>Executive Legislation, Rationalized Parliament</td>
			<td>–</td>
			<td>Consultative Assembly, Crown in Council, Separation of Powers, Parliamentary Government, Directoral Government</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Citizenship</td>
			<td>–</td>
			<td>–</td>
			<td>Cosmopolitanism</td>
			<td>Multiculturalism</td>
			<td>Cultural Exclusion</td>
			<td>Subjecthood, National Supremacy</td>
			<td>Ethnostate, Racial Segregation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Religious Acceptance</td>
			<td>–</td>
			<td>–</td>
			<td>State Atheism</td>
			<td>–</td>
			<td>Secularism</td>
			<td>–</td>
			<td>State Religion, Freedom of Conscience, Separation of Church and State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Election Cycles</td>
			<td>–</td>
			<td>–</td>
			<td>No Elections</td>
			<td>–</td>
			<td>Snap Elections</td>
			<td>–</td>
			<td>Term and Snap Elections, Term Elections</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Political Parties</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Secret Ballots, Non-Partisan Commissions</td>
			<td>Non-Secret Ballots</td>
			<td>Patronage Politics</td>
			<td>Only Underground, Harassment</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>Ideological Interventionism</td>
			<td>Ultramilitarism</td>
			<td>Flexible Policy, Collective Security, Armed Neutrality</td>
			<td>Jingoism, Just War Doctrine</td>
			<td>Pacifism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Army Model</td>
			<td>–</td>
			<td>–</td>
			<td>Professional Army</td>
			<td>–</td>
			<td>–</td>
			<td>National Militia</td>
			<td>Tribal Levies, Feudal Levies, Private Military, Abolished Army</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Officer Composition</td>
			<td>–</td>
			<td>–</td>
			<td>Politicized Officers</td>
			<td>–</td>
			<td>Elected Officers</td>
			<td>Professional Officers</td>
			<td>Military Caste, Aristocratic Officers, Purchased Commissions</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Trade</td>
			<td>–</td>
			<td>–</td>
			<td>State Controlled Trade</td>
			<td>Autarky, Protectionism, Strategic Controls</td>
			<td>Mercantilism</td>
			<td>Export Oriented</td>
			<td>Free Trade</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Foreign Direct Investment</td>
			<td>–</td>
			<td>–</td>
			<td>Foreign Investment Banned, Capital Controls</td>
			<td>–</td>
			<td>-</td>
			<td>Regulated Foreign Investment , FDI Encouraged</td>
			<td>Foreign Concessions</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Colonization</td>
			<td>–</td>
			<td>–</td>
			<td>Nation Building, Neo-Imperialism, Decolonization</td>
			<td>–</td>
			<td>No Colonial Affairs, Frontier Colonization</td>
			<td>Indirect Colonization, Colonial Resettlement</td>
			<td>Colonial Exploitation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Personal Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>Profit Expropriation</td>
			<td>Graduated</td>
			<td>–</td>
			<td>–</td>
			<td>No Personal Taxation, Poll Taxation, Class-Based, Proportional</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Asset Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>Wealth Tax</td>
			<td>–</td>
			<td>Land Assessment, Property Valuation</td>
			<td>–</td>
			<td>No Asset Taxation, Yield Tithe</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic System</td>
			<td>–</td>
			<td>–</td>
			<td>Command Economy</td>
			<td>–</td>
			<td>Market Socialism</td>
			<td>Agrarian Economy, State Guided Capitalism</td>
			<td>Customary Economy, Extraction Economy, Rentier Economy, Free Market Capitalism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Financial System</td>
			<td>–</td>
			<td>–</td>
			<td>Bank Nationalization</td>
			<td>–</td>
			<td>No Banking System, Central Bank Interference</td>
			<td>–</td>
			<td>Commercial Banking, Free Banking, Capital Markets, Independent Central Bank</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Meritocracy</td>
			<td>Affirmative Action</td>
			<td>Stratified Society</td>
			<td>Caste System, Serfdom, Estate Society</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Property Law</td>
			<td>–</td>
			<td>–</td>
			<td>State Ownership and Leasing</td>
			<td>Cooperative Ownership</td>
			<td>Arbitrary Enforcement</td>
			<td>–</td>
			<td>Customary Tenure, Property Rights, Intellectual Property Protections</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Industrial Policy</td>
			<td>–</td>
			<td>–</td>
			<td>Heavy Industry Focus</td>
			<td>Extraction Focus, Light Industry Focus</td>
			<td>Agriculture Focus</td>
			<td>Services Focus</td>
			<td>No Focus</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Corporate Affairs</td>
			<td>–</td>
			<td>–</td>
			<td>State Enterprises Only</td>
			<td>–</td>
			<td>–</td>
			<td>Stakeholder Corporations</td>
			<td>Royal Monopolies, Industry Titans, Non-Interference, Anti-Trust Regulation, Consumer Protection</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Labor Associations</td>
			<td>–</td>
			<td>–</td>
			<td>Corporatized Unions</td>
			<td>Factory Councils</td>
			<td>–</td>
			<td>–</td>
			<td>Guild System, Combination Acts, Anti-Strike Laws, Right To Associate, Union Protections</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Work Hours</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Work Week Limitations</td>
			<td>Weekly Rest Day, Right To Rest, Parental Leave</td>
			<td>No Work Time Limit</td>
			<td>Voluntary Work</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Worker Protections</td>
			<td>–</td>
			<td>–</td>
			<td>Employment Security</td>
			<td>Minimum Wage, Offshoring Protections</td>
			<td>Workplace Safety Standards, Workers' Compensation</td>
			<td>Automation Protections</td>
			<td>No Worker Protections</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Commodity Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>Production Quotas</td>
			<td>Price Controls</td>
			<td>–</td>
			<td>Quality Standards</td>
			<td>No Commodity Regulations</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Bureaucracy</td>
			<td>–</td>
			<td>–</td>
			<td>Appointments</td>
			<td>Patronage, Managerial</td>
			<td>Examinations</td>
			<td>–</td>
			<td>Hereditary, Venal Offices</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>Public Schools, Universal Education</td>
			<td>Subsidized Tertiary</td>
			<td>–</td>
			<td>–</td>
			<td>Informal Schooling, Religious Schools, Elite Schools, Private Schools</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Healthcare</td>
			<td>–</td>
			<td>–</td>
			<td>National Health Service</td>
			<td>–</td>
			<td>–</td>
			<td>Universal Healthcare</td>
			<td>Traditional Remedies, Charity Clinics, Private Healthcare, Mixed-System Healthcare</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Welfare</td>
			<td>–</td>
			<td>–</td>
			<td>Welfare State</td>
			<td>Safety Net</td>
			<td>Income Security</td>
			<td>Charity Only, Universal Basic Income</td>
			<td>Poor Laws</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Policing</td>
			<td>–</td>
			<td>–</td>
			<td>Paramilitary Police</td>
			<td>Dedicated Police Force</td>
			<td>–</td>
			<td>Communal Policing, Local Police Force</td>
			<td>Private Police</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Internal Security</td>
			<td>–</td>
			<td>–</td>
			<td>Police State</td>
			<td>Secret Police</td>
			<td>Domestic Intelligence</td>
			<td>Regional Bailiffs, National Guard</td>
			<td>No Home Affairs, Guaranteed Liberties</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Housing</td>
			<td>–</td>
			<td>–</td>
			<td>State Housing</td>
			<td>–</td>
			<td>–</td>
			<td>Social Housing</td>
			<td>No Public Housing, Housing Assistance, Housing Projects</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Research System</td>
			<td>–</td>
			<td>–</td>
			<td>State Research Institutes</td>
			<td>Mission Oriented Research</td>
			<td>Research Councils</td>
			<td>Uninstitutionalized</td>
			<td>Independent Scholarship, Academic Societies, Corporate Laboratories</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>Outlawed Dissent</td>
			<td>Censorship</td>
			<td>–</td>
			<td>Socially Regulated, Right of Assembly</td>
			<td>Protected Speech</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Women's Rights</td>
			<td>–</td>
			<td>–</td>
			<td>-</td>
			<td>Women in the Workplace, Women's Suffrage</td>
			<td>Propertied Women, Gender Equality</td>
			<td>Gender Equity</td>
			<td>Enforced Patriarchy, Legal Guardianship</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Criminal Justice</td>
			<td>–</td>
			<td>–</td>
			<td>Penal Labor</td>
			<td>Penal Correction, Arbitrary Justice, Political Incarceration, Severe Punishments</td>
			<td>Penitentiary System</td>
			<td>–</td>
			<td>Criminal Rehabilitation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Slavery</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Slavery Banned</td>
			<td>–</td>
			<td>Gradual Emancipation</td>
			<td>Slave Trade, Colonial Slavery, Legacy Slavery</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Drug Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>Traditional Substances Only</td>
			<td>-</td>
			<td>Controlled Substances</td>
			<td>-</td>
			<td>Drug Legalization, Total Prohibition, Alcohol Banned, Safe Injection Sites</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Weapon Ownership</td>
			<td>–</td>
			<td>–</td>
			<td>Military and Security Only</td>
			<td>-</td>
			<td>Gun Control</td>
			<td>Firearm Licensing</td>
			<td>Unregulated Firearms, Gun Handouts, Mandatory Ownership</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Fiscal Management (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Steady Deficit, Expansionary</td>
			<td>Debt Reduction, Balanced Budget</td>
			<td>Austerity</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic Development (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Industrial Promotion</td>
			<td>Infrastructure First</td>
			<td>Developmental State</td>
			<td>–</td>
			<td>Laissez-Faire</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Order First</td>
			<td>–</td>
			<td>Paternalist</td>
			<td>Welfare State</td>
			<td>Night-Watchman State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Armed Peace</td>
			<td>Rearmament, Total War</td>
			<td>Peacetime</td>
			<td>Demobilised</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Centralization, Anti-Corruption, Conscription Model, Navy Model, Migration, Taxation Level, Monetary System, Regulatory Structure, Financial Regulations, Environmental Protection, Land Development, Pensions, Judicial Composition, Child Growth, Insolvency Law.

</details>

<details>
<summary><b>Collectivists</b>: common ownership through the ballot box, unions and welfare (34 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>Council Republic</td>
			<td>Republic</td>
			<td>Corporate State</td>
			<td>Chiefdom, Social Monarchy, Monarchy, AI Governance</td>
			<td>Theocracy, Stratocracy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>Universal Suffrage</td>
			<td>Direct Democracy</td>
			<td>Census Voting, Anarchy</td>
			<td>Technocracy</td>
			<td>Single-Party State, Autocracy, Oligarchy, Landed Voting, Wealth Voting</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Role of the Legislature</td>
			<td>–</td>
			<td>–</td>
			<td>Parliamentary Government</td>
			<td>Directoral Government</td>
			<td>Separation of Powers, Rationalized Parliament</td>
			<td>Party-State Assembly</td>
			<td>Executive Legislation, Consultative Assembly, Crown in Council</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Citizenship</td>
			<td>–</td>
			<td>–</td>
			<td>Cosmopolitanism</td>
			<td>Multiculturalism</td>
			<td>Cultural Exclusion</td>
			<td>National Supremacy</td>
			<td>Subjecthood, Ethnostate, Racial Segregation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Religious Acceptance</td>
			<td>–</td>
			<td>–</td>
			<td>Secularism</td>
			<td>Separation of Church and State</td>
			<td>Freedom of Conscience, State Atheism</td>
			<td>–</td>
			<td>State Religion</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Political Parties</td>
			<td>–</td>
			<td>–</td>
			<td>Secret Ballots</td>
			<td>Non-Partisan Commissions</td>
			<td>Non-Secret Ballots</td>
			<td>Patronage Politics</td>
			<td>Only Underground, Harassment</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Election Cycles</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Term and Snap Elections, Term Elections</td>
			<td>Snap Elections</td>
			<td>–</td>
			<td>No Elections</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>Collective Security</td>
			<td>Just War Doctrine, Pacifism</td>
			<td>Ideological Interventionism, Flexible Policy, Armed Neutrality</td>
			<td>–</td>
			<td>Ultramilitarism, Jingoism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Army Model</td>
			<td>–</td>
			<td>–</td>
			<td>National Militia</td>
			<td>Abolished Army</td>
			<td>Professional Army</td>
			<td>Tribal Levies, Feudal Levies</td>
			<td>Private Military</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Migration</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>No Migration Controls, Regulated Migration</td>
			<td>No Borders</td>
			<td>Quota Migration, Encouraged Immigration</td>
			<td>Contract Labor, Closed Borders, Deportation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Colonization</td>
			<td>–</td>
			<td>–</td>
			<td>Decolonization</td>
			<td>No Colonial Affairs</td>
			<td>Nation Building</td>
			<td>Frontier Colonization, Colonial Resettlement, Indirect Colonization</td>
			<td>Colonial Exploitation, Neo-Imperialism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Personal Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>Graduated</td>
			<td>Profit Expropriation</td>
			<td>No Personal Taxation, Proportional</td>
			<td>–</td>
			<td>Poll Taxation, Class-Based</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Asset Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>Wealth Tax</td>
			<td>Property Valuation</td>
			<td>Land Assessment</td>
			<td>–</td>
			<td>No Asset Taxation, Yield Tithe</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Taxation Level</td>
			<td>–</td>
			<td>–</td>
			<td>Extreme Taxation</td>
			<td>High Taxation</td>
			<td>Moderate Taxation</td>
			<td>Low Taxation</td>
			<td>Minimal Taxation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic System</td>
			<td>–</td>
			<td>–</td>
			<td>Market Socialism</td>
			<td>State Guided Capitalism</td>
			<td>Command Economy</td>
			<td>Customary Economy, Agrarian Economy</td>
			<td>Extraction Economy, Rentier Economy, Free Market Capitalism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Financial System</td>
			<td>–</td>
			<td>–</td>
			<td>Bank Nationalization</td>
			<td>Central Bank Interference</td>
			<td>No Banking System, Independent Central Bank</td>
			<td>Commercial Banking</td>
			<td>Free Banking, Capital Markets</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>Affirmative Action</td>
			<td>Meritocracy</td>
			<td>–</td>
			<td>Stratified Society</td>
			<td>Caste System, Serfdom, Estate Society</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Property Law</td>
			<td>–</td>
			<td>–</td>
			<td>Cooperative Ownership</td>
			<td>State Ownership and Leasing</td>
			<td>Customary Tenure</td>
			<td>Property Rights, Intellectual Property Protections</td>
			<td>Arbitrary Enforcement</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Corporate Affairs</td>
			<td>–</td>
			<td>–</td>
			<td>Stakeholder Corporations</td>
			<td>Consumer Protection, State Enterprises Only</td>
			<td>Anti-Trust Regulation</td>
			<td>–</td>
			<td>Royal Monopolies, Industry Titans, Non-Interference</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Labor Associations</td>
			<td>–</td>
			<td>–</td>
			<td>Corporatized Unions, Union Protections</td>
			<td>Right To Associate</td>
			<td>Factory Councils</td>
			<td>Guild System</td>
			<td>Combination Acts, Anti-Strike Laws</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Work Hours</td>
			<td>–</td>
			<td>–</td>
			<td>Right To Rest, Parental Leave</td>
			<td>Work Week Limitations</td>
			<td>Voluntary Work</td>
			<td>Weekly Rest Day</td>
			<td>No Work Time Limit</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Worker Protections</td>
			<td>–</td>
			<td>–</td>
			<td>Employment Security, Automation Protections</td>
			<td>Workers' Compensation, Offshoring Protections</td>
			<td>Minimum Wage</td>
			<td>–</td>
			<td>No Worker Protections, Workplace Safety Standards</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Bureaucracy</td>
			<td>–</td>
			<td>–</td>
			<td>Examinations</td>
			<td>Managerial</td>
			<td>Appointments</td>
			<td>Patronage</td>
			<td>Hereditary, Venal Offices</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>Public Schools, Universal Education</td>
			<td>Subsidized Tertiary</td>
			<td>–</td>
			<td>Informal Schooling, Private Schools</td>
			<td>Religious Schools, Elite Schools</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Healthcare</td>
			<td>–</td>
			<td>–</td>
			<td>Universal Healthcare, National Health Service</td>
			<td>–</td>
			<td>Mixed-System Healthcare</td>
			<td>Charity Clinics</td>
			<td>Traditional Remedies, Private Healthcare</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Welfare</td>
			<td>–</td>
			<td>–</td>
			<td>Welfare State</td>
			<td>Safety Net, Universal Basic Income</td>
			<td>Income Security</td>
			<td>–</td>
			<td>Charity Only, Poor Laws</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Pensions</td>
			<td>–</td>
			<td>–</td>
			<td>Old-Age Pensions, Disability Pensions</td>
			<td>–</td>
			<td>Public Servant Pensions</td>
			<td>Military Pensions</td>
			<td>No Pensions</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Internal Security</td>
			<td>–</td>
			<td>–</td>
			<td>Guaranteed Liberties</td>
			<td>–</td>
			<td>No Home Affairs, Regional Bailiffs, National Guard</td>
			<td>Domestic Intelligence</td>
			<td>Secret Police, Police State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Housing</td>
			<td>–</td>
			<td>–</td>
			<td>Social Housing</td>
			<td>Housing Projects</td>
			<td>Housing Assistance, State Housing</td>
			<td>–</td>
			<td>No Public Housing</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>Right of Assembly</td>
			<td>Protected Speech</td>
			<td>Socially Regulated</td>
			<td>–</td>
			<td>Outlawed Dissent, Censorship</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Women's Rights</td>
			<td>–</td>
			<td>–</td>
			<td>Gender Equality</td>
			<td>Women's Suffrage, Gender Equity</td>
			<td>Women in the Workplace</td>
			<td>Propertied Women</td>
			<td>Enforced Patriarchy, Legal Guardianship</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Child Growth</td>
			<td>–</td>
			<td>–</td>
			<td>Compulsory Secondary School</td>
			<td>Compulsory Primary School, Compulsory Tertiary Education</td>
			<td>Restricted Child Labor</td>
			<td>–</td>
			<td>Child Soldiers Allowed, Child Labor Allowed</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Slavery</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Slavery Banned</td>
			<td>–</td>
			<td>Gradual Emancipation</td>
			<td>Slave Trade, Colonial Slavery, Legacy Slavery</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Insolvency Law</td>
			<td>–</td>
			<td>–</td>
			<td>Debt Restructuring</td>
			<td>Bankruptcy Discharge</td>
			<td>–</td>
			<td>Creditor Liquidation</td>
			<td>Peonage, Debtors' Prison</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Fiscal Management (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Expansionary</td>
			<td>Steady Deficit</td>
			<td>Balanced Budget</td>
			<td>Debt Reduction</td>
			<td>Austerity</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic Development (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Infrastructure First, Industrial Promotion, Developmental State</td>
			<td>–</td>
			<td>–</td>
			<td>Laissez-Faire</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Welfare State</td>
			<td>–</td>
			<td>Paternalist</td>
			<td>–</td>
			<td>Night-Watchman State, Order First</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Peacetime</td>
			<td>Demobilised</td>
			<td>Armed Peace</td>
			<td>Rearmament</td>
			<td>Total War</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Centralization, Anti-Corruption, Conscription Model, Officer Composition, Navy Model, Trade, Foreign Direct Investment, Monetary System, Industrial Policy, Regulatory Structure, Financial Regulations, Commodity Regulations, Environmental Protection, Land Development, Policing, Research System, Criminal Justice, Judicial Composition, Drug Regulations, Weapon Ownership.

</details>

<details>
<summary><b>Egalitarians</b>: equal rights for everyone, whatever their class, sex or origin (32 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>Republic</td>
			<td>Council Republic</td>
			<td>AI Governance</td>
			<td>Chiefdom, Social Monarchy, Corporate State</td>
			<td>Monarchy, Theocracy, Stratocracy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>Universal Suffrage, Direct Democracy</td>
			<td>–</td>
			<td>Anarchy</td>
			<td>Technocracy, Census Voting</td>
			<td>Single-Party State, Autocracy, Oligarchy, Landed Voting, Wealth Voting</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Role of the Legislature</td>
			<td>–</td>
			<td>–</td>
			<td>Parliamentary Government, Directoral Government</td>
			<td>Separation of Powers, Rationalized Parliament</td>
			<td>-</td>
			<td>–</td>
			<td>Executive Legislation, Consultative Assembly, Crown in Council, Party-State Assembly</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Citizenship</td>
			<td>–</td>
			<td>–</td>
			<td>Cosmopolitanism</td>
			<td>-</td>
			<td>Multiculturalism, Cultural Exclusion</td>
			<td>Subjecthood</td>
			<td> Ethnostate, National Supremacy, Racial Segregation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Religious Acceptance</td>
			<td>–</td>
			<td>–</td>
			<td>Separation of Church and State</td>
			<td>Freedom of Conscience, Secularism</td>
			<td>–</td>
			<td>State Atheism</td>
			<td>State Religion</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Political Parties</td>
			<td>–</td>
			<td>–</td>
			<td>Secret Ballots, Non-Partisan Commissions</td>
			<td>–</td>
			<td>Non-Secret Ballots</td>
			<td>Patronage Politics</td>
			<td>Only Underground, Harassment</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Election Cycles</td>
			<td>–</td>
			<td>–</td>
			<td>Term Elections</td>
			<td>Term and Snap Elections</td>
			<td>–</td>
			<td>Snap Elections</td>
			<td>No Elections</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Anti-Corruption</td>
			<td>–</td>
			<td>–</td>
			<td>Anti-Corruption Agency</td>
			<td>Independent Inquiries</td>
			<td>–</td>
			<td>Bribery Laws</td>
			<td>Gifts and Graft</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>Collective Security</td>
			<td>Ideological Interventionism, Just War Doctrine, Pacifism</td>
			<td>Flexible Policy, Armed Neutrality</td>
			<td>–</td>
			<td>Ultramilitarism, Jingoism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Migration</td>
			<td>–</td>
			<td>–</td>
			<td>No Migration Controls</td>
			<td>Encouraged Immigration</td>
			<td>Regulated Migration</td>
			<td>No Borders, Quota Migration</td>
			<td>Contract Labor, Closed Borders, Deportation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Colonization</td>
			<td>–</td>
			<td>–</td>
			<td>Nation Building, Decolonization</td>
			<td>No Colonial Affairs</td>
			<td>Frontier Colonization</td>
			<td>Indirect Colonization</td>
			<td>Colonial Resettlement, Colonial Exploitation, Neo-Imperialism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Personal Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>Graduated</td>
			<td>Profit Expropriation</td>
			<td>Proportional</td>
			<td>No Personal Taxation</td>
			<td>Poll Taxation, Class-Based</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic System</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>State Guided Capitalism, Market Socialism</td>
			<td>Agrarian Economy, Free Market Capitalism</td>
			<td>Customary Economy,  Extraction Economy</td>
			<td>Rentier Economy, Command Economy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>Affirmative Action</td>
			<td>Meritocracy</td>
			<td>–</td>
			<td>Stratified Society</td>
			<td>Caste System, Serfdom, Estate Society</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Corporate Affairs</td>
			<td>–</td>
			<td>–</td>
			<td>Stakeholder Corporations</td>
			<td>Consumer Protection</td>
			<td>Anti-Trust Regulation</td>
			<td>Industry Titans, Non-Interference, State Enterprises Only</td>
			<td>Royal Monopolies</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Labor Associations</td>
			<td>–</td>
			<td>–</td>
			<td>Union Protections</td>
			<td>Right To Associate</td>
			<td>Factory Councils</td>
			<td>Guild System, Corporatized Unions</td>
			<td>Combination Acts, Anti-Strike Laws</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Work Hours</td>
			<td>–</td>
			<td>–</td>
			<td>Parental Leave</td>
			<td>Right To Rest, Voluntary Work</td>
			<td>Work Week Limitations</td>
			<td>Weekly Rest Day</td>
			<td>No Work Time Limit</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Worker Protections</td>
			<td>–</td>
			<td>–</td>
			<td>Employment Security</td>
			<td>Minimum Wage, Automation Protections</td>
			<td>Workers' Compensation, Offshoring Protections</td>
			<td>Workplace Safety Standards</td>
			<td>No Worker Protections</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Bureaucracy</td>
			<td>–</td>
			<td>–</td>
			<td>Managerial</td>
			<td>Examinations</td>
			<td>Appointments</td>
			<td>Patronage</td>
			<td>Hereditary, Venal Offices</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>Universal Education</td>
			<td>Subsidized Tertiary</td>
			<td>Public Schools</td>
			<td>Religious Schools, Private Schools</td>
			<td>Informal Schooling, Elite Schools</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Healthcare</td>
			<td>–</td>
			<td>–</td>
			<td>Universal Healthcare</td>
			<td>National Health Service</td>
			<td>Mixed-System Healthcare</td>
			<td>Charity Clinics</td>
			<td>Traditional Remedies, Private Healthcare</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Welfare</td>
			<td>–</td>
			<td>–</td>
			<td>Welfare State, Universal Basic Income</td>
			<td>Safety Net</td>
			<td>Income Security</td>
			<td>–</td>
			<td>Charity Only, Poor Laws</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Pensions</td>
			<td>–</td>
			<td>–</td>
			<td>Disability Pensions</td>
			<td>Old-Age Pensions</td>
			<td>–</td>
			<td>Military Pensions, Public Servant Pensions</td>
			<td>No Pensions</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Internal Security</td>
			<td>–</td>
			<td>–</td>
			<td>Guaranteed Liberties</td>
			<td>–</td>
			<td>No Home Affairs, Regional Bailiffs</td>
			<td>National Guard, Domestic Intelligence</td>
			<td>Secret Police, Police State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Housing</td>
			<td>–</td>
			<td>–</td>
			<td>Social Housing</td>
			<td>Housing Projects</td>
			<td>Housing Assistance</td>
			<td>State Housing</td>
			<td>No Public Housing</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Criminal Justice</td>
			<td>–</td>
			<td>–</td>
			<td>Criminal Rehabilitation</td>
			<td>Penal Correction</td>
			<td>Penitentiary System</td>
			<td>–</td>
			<td>Arbitrary Justice, Political Incarceration, Penal Labor, Severe Punishments</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Judicial Composition</td>
			<td>–</td>
			<td>–</td>
			<td>Restorative</td>
			<td>Adversarial</td>
			<td>–</td>
			<td>Customary</td>
			<td>Inquisitive, Religious Law</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>Protected Speech</td>
			<td>Right of Assembly</td>
			<td>–</td>
			<td>Socially Regulated</td>
			<td>Outlawed Dissent, Censorship</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Women's Rights</td>
			<td>–</td>
			<td>–</td>
			<td>Gender Equality, Gender Equity</td>
			<td>Women's Suffrage</td>
			<td>Women in the Workplace</td>
			<td>Propertied Women</td>
			<td>Enforced Patriarchy, Legal Guardianship</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Child Growth</td>
			<td>–</td>
			<td>–</td>
			<td>Compulsory Secondary School, Compulsory Tertiary Education</td>
			<td>Compulsory Primary School</td>
			<td>–</td>
			<td>Restricted Child Labor</td>
			<td>Child Soldiers Allowed, Child Labor Allowed</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Slavery</td>
			<td>–</td>
			<td>–</td>
			<td>Slavery Banned</td>
			<td>–</td>
			<td>Gradual Emancipation</td>
			<td>–</td>
			<td>Slave Trade, Colonial Slavery, Legacy Slavery</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Insolvency Law</td>
			<td>–</td>
			<td>–</td>
			<td>Debt Restructuring</td>
			<td>Bankruptcy Discharge</td>
			<td>–</td>
			<td>Creditor Liquidation</td>
			<td>Peonage, Debtors' Prison</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Fiscal Management (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Steady Deficit, Expansionary</td>
			<td>Balanced Budget</td>
			<td>Debt Reduction</td>
			<td>Austerity</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Welfare State</td>
			<td>–</td>
			<td>–</td>
			<td>Night-Watchman State, Paternalist</td>
			<td>Order First</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Demobilised, Peacetime</td>
			<td>Armed Peace</td>
			<td>Rearmament</td>
			<td>Total War</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Centralization, Army Model, Conscription Model, Officer Composition, Navy Model, Trade, Foreign Direct Investment, Asset Taxation, Taxation Level, Monetary System, Financial System, Property Law, Industrial Policy, Regulatory Structure, Financial Regulations, Commodity Regulations, Environmental Protection, Land Development, Policing, Research System, Drug Regulations, Weapon Ownership, Economic Development (policy).

</details>

<details>
<summary><b>Solidarists</b>: Christian social policy: family, unions, welfare and property together (35 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>Social Monarchy, Corporate State</td>
			<td>Monarchy, Theocracy</td>
			<td>Chiefdom, Republic</td>
			<td>Stratocracy</td>
			<td>AI Governance, Council Republic</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Census Voting, Universal Suffrage</td>
			<td>Technocracy, Wealth Voting, Direct Democracy</td>
			<td>Autocracy, Oligarchy, Landed Voting</td>
			<td>Single-Party State, Anarchy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Role of the Legislature</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Parliamentary Government, Rationalized Parliament</td>
			<td>Consultative Assembly, Crown in Council, Separation of Powers, Directoral Government</td>
			<td>Executive Legislation</td>
			<td>Party-State Assembly</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Centralization</td>
			<td>–</td>
			<td>–</td>
			<td>Devolved</td>
			<td>Confederation</td>
			<td>Decentralized, Fragmented</td>
			<td>Centralized</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Citizenship</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Cultural Exclusion</td>
			<td>Multiculturalism, Cosmopolitanism</td>
			<td>Subjecthood, National Supremacy, Racial Segregation</td>
			<td>Ethnostate</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Religious Acceptance</td>
			<td>–</td>
			<td>–</td>
			<td>Freedom of Conscience</td>
			<td>State Religion</td>
			<td>Separation of Church and State</td>
			<td>Secularism</td>
			<td>State Atheism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Political Parties</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Secret Ballots, Non-Partisan Commissions</td>
			<td>Patronage Politics, Non-Secret Ballots</td>
			<td>Only Underground, Harassment</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>Just War Doctrine</td>
			<td>Ideological Interventionism, Collective Security</td>
			<td>Flexible Policy, Armed Neutrality, Pacifism</td>
			<td>Jingoism</td>
			<td>Ultramilitarism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Army Model</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Professional Army, National Militia</td>
			<td>Tribal Levies, Feudal Levies</td>
			<td>Abolished Army</td>
			<td>Private Military</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Trade</td>
			<td>–</td>
			<td>–</td>
			<td>Protectionism</td>
			<td>–</td>
			<td>Strategic Controls, State Controlled Trade, Export Oriented, Mercantilism, Autarky</td>
			<td>Free Trade</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Migration</td>
			<td>–</td>
			<td>–</td>
			<td>Regulated Migration</td>
			<td>Quota Migration</td>
			<td>No Migration Controls, Encouraged Immigration</td>
			<td>No Borders, Closed Borders</td>
			<td>Contract Labor, Deportation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Colonization</td>
			<td>–</td>
			<td>–</td>
			<td>Nation Building</td>
			<td>–</td>
			<td>No Colonial Affairs, Frontier Colonization, Indirect Colonization, Colonial Resettlement, Decolonization</td>
			<td>Neo-Imperialism</td>
			<td>Colonial Exploitation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Personal Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>Graduated</td>
			<td>Proportional</td>
			<td>–</td>
			<td>No Personal Taxation, Poll Taxation, Class-Based</td>
			<td>Profit Expropriation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Taxation Level</td>
			<td>–</td>
			<td>–</td>
			<td>Moderate Taxation</td>
			<td>–</td>
			<td>Low Taxation, High Taxation</td>
			<td>Minimal Taxation</td>
			<td>Extreme Taxation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic System</td>
			<td>–</td>
			<td>–</td>
			<td>State Guided Capitalism</td>
			<td>Agrarian Economy</td>
			<td>Customary Economy, Market Socialism</td>
			<td>Extraction Economy, Rentier Economy, Free Market Capitalism</td>
			<td>Command Economy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Meritocracy, Affirmative Action</td>
			<td>Estate Society, Stratified Society</td>
			<td>–</td>
			<td>Caste System, Serfdom</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Property Law</td>
			<td>–</td>
			<td>–</td>
			<td>Cooperative Ownership, Property Rights</td>
			<td>Customary Tenure</td>
			<td>Intellectual Property Protections</td>
			<td>–</td>
			<td>Arbitrary Enforcement, State Ownership and Leasing</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Corporate Affairs</td>
			<td>–</td>
			<td>–</td>
			<td>Stakeholder Corporations</td>
			<td>Consumer Protection</td>
			<td>Anti-Trust Regulation</td>
			<td>Royal Monopolies, Non-Interference, State Enterprises Only</td>
			<td>Industry Titans</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Labor Associations</td>
			<td>–</td>
			<td>–</td>
			<td>Guild System</td>
			<td>Right To Associate, Union Protections, Corporatized Unions</td>
			<td>–</td>
			<td>Factory Councils, Anti-Strike Laws</td>
			<td>Combination Acts</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Work Hours</td>
			<td>–</td>
			<td>–</td>
			<td>Parental Leave</td>
			<td>Weekly Rest Day, Work Week Limitations, Right To Rest</td>
			<td>–</td>
			<td>Voluntary Work</td>
			<td>No Work Time Limit</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Worker Protections</td>
			<td>–</td>
			<td>–</td>
			<td>Workers' Compensation, Minimum Wage, Employment Security</td>
			<td>Workplace Safety Standards, Offshoring Protections</td>
			<td>Automation Protections</td>
			<td>–</td>
			<td>No Worker Protections</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Financial Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>Usury Laws</td>
			<td>Financial Disclosure, Prudential Regulations</td>
			<td>Investment Regulations</td>
			<td>No Financial Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Environmental Protection</td>
			<td>–</td>
			<td>–</td>
			<td>Pollution Controls</td>
			<td>Nature Conservation, Emission Controls</td>
			<td>Forest Protection, Net Zero</td>
			<td>No Environmental Laws, Industry Bans</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>Religious Schools</td>
			<td>Public Schools, Subsidized Tertiary</td>
			<td>Private Schools, Universal Education</td>
			<td>Informal Schooling, Elite Schools</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Healthcare</td>
			<td>–</td>
			<td>–</td>
			<td>Mixed-System Healthcare</td>
			<td>Charity Clinics, Universal Healthcare</td>
			<td>National Health Service</td>
			<td>Traditional Remedies, Private Healthcare</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Welfare</td>
			<td>–</td>
			<td>–</td>
			<td>Safety Net</td>
			<td>Income Security, Welfare State</td>
			<td>Charity Only</td>
			<td>Poor Laws, Universal Basic Income</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Pensions</td>
			<td>–</td>
			<td>–</td>
			<td>Old-Age Pensions, Disability Pensions</td>
			<td>Public Servant Pensions</td>
			<td>Military Pensions</td>
			<td>–</td>
			<td>No Pensions</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Internal Security</td>
			<td>–</td>
			<td>–</td>
			<td>National Guard</td>
			<td>Domestic Intelligence</td>
			<td>Regional Bailiffs, Secret Police, Guaranteed Liberties</td>
			<td>Police State</td>
			<td>No Home Affairs</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Housing</td>
			<td>–</td>
			<td>–</td>
			<td>Housing Assistance</td>
			<td>Housing Projects, Social Housing</td>
			<td>–</td>
			<td>No Public Housing, State Housing</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Criminal Justice</td>
			<td>–</td>
			<td>–</td>
			<td>Penal Correction</td>
			<td>Penitentiary System, Criminal Rehabilitation</td>
			<td>Severe Punishments</td>
			<td>Penal Labor</td>
			<td>Arbitrary Justice, Political Incarceration</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>Socially Regulated</td>
			<td>–</td>
			<td>Censorship, Right of Assembly, Outlawed Dissent</td>
			<td>Protected Speech</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Women's Rights</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Propertied Women, Women in the Workplace, Women's Suffrage, Legal Guardianship</td>
			<td>Gender Equality</td>
			<td>Gender Equity</td>
			<td>Enforced Patriarchy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Child Growth</td>
			<td>–</td>
			<td>–</td>
			<td>Compulsory Secondary School</td>
			<td>Compulsory Primary School</td>
			<td>Restricted Child Labor, Compulsory Tertiary Education</td>
			<td>–</td>
			<td>Child Soldiers Allowed, Child Labor Allowed</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Slavery</td>
			<td>–</td>
			<td>–</td>
			<td>Slavery Banned</td>
			<td>Gradual Emancipation</td>
			<td>–</td>
			<td>Legacy Slavery</td>
			<td>Slave Trade, Colonial Slavery</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Insolvency Law</td>
			<td>–</td>
			<td>–</td>
			<td>-</td>
			<td>Debt Restructuring, Bankruptcy Discharge</td>
			<td>Creditor Liquidation</td>
			<td>–</td>
			<td>Peonage, Debtors' Prison</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Fiscal Management (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Balanced Budget</td>
			<td>–</td>
			<td>Debt Reduction, Steady Deficit</td>
			<td>Austerity, Expansionary</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic Development (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Infrastructure First, Industrial Promotion</td>
			<td>Developmental State</td>
			<td>Laissez-Faire</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Paternalist</td>
			<td>Welfare State</td>
			<td>Order First</td>
			<td>Night-Watchman State</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Peacetime</td>
			<td>Armed Peace, Demobilised</td>
			<td>Rearmament</td>
			<td>Total War</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Election Cycles, Anti-Corruption, Conscription Model, Officer Composition, Navy Model, Foreign Direct Investment, Asset Taxation, Monetary System, Financial System, Industrial Policy, Regulatory Structure, Commodity Regulations, Land Development, Bureaucracy, Policing, Research System, Judicial Composition, Drug Regulations, Weapon Ownership.

</details>

<details>
<summary><b>Liberals</b>: civil rights, elections, free trade and free markets (34 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Republic</td>
			<td>Monarchy</td>
			<td>Chiefdom, AI Governance</td>
			<td>Theocracy, Council Republic, Corporate State, Social Monarchy, Stratocracy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>Census Voting, Wealth Voting</td>
			<td>Universal Suffrage</td>
			<td>Technocracy</td>
			<td>Oligarchy, Landed Voting, Direct Democracy</td>
			<td>Single-Party State, Autocracy, Anarchy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Role of the Legislature</td>
			<td>–</td>
			<td>–</td>
			<td>Separation of Powers, Parliamentary Government</td>
			<td>Directoral Government, Rationalized Parliament</td>
			<td>Crown in Council</td>
			<td>Consultative Assembly</td>
			<td>Executive Legislation, Party-State Assembly</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Citizenship</td>
			<td>–</td>
			<td>–</td>
			<td>Cultural Exclusion</td>
			<td>-</td>
			<td>Racial Segregation, Cosmopolitanism</td>
			<td>Subjecthood, National Supremacy, Multiculturalism</td>
			<td>Ethnostate</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Religious Acceptance</td>
			<td>–</td>
			<td>–</td>
			<td>Separation of Church and State</td>
			<td>Freedom of Conscience, Secularism</td>
			<td>–</td>
			<td>State Atheism</td>
			<td>State Religion</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Political Parties</td>
			<td>–</td>
			<td>–</td>
			<td>Secret Ballots</td>
			<td>Non-Secret Ballots, Non-Partisan Commissions</td>
			<td>Patronage Politics</td>
			<td>Harassment</td>
			<td>Only Underground</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Election Cycles</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>-</td>
			<td>Term and Snap Elections, Term Elections, Snap Elections</td>
			<td>–</td>
			<td>No Elections</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Anti-Corruption</td>
			<td>–</td>
			<td>–</td>
			<td>Independent Inquiries</td>
			<td>Anti-Corruption Agency</td>
			<td>Bribery Laws</td>
			<td>Gifts and Graft</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>Flexible Policy</td>
			<td>Ideological Interventionism, Just War Doctrine, Collective Security</td>
			<td>Armed Neutrality, Jingoism</td>
			<td>Pacifism</td>
			<td>Ultramilitarism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Conscription Model</td>
			<td>–</td>
			<td>–</td>
			<td>No Conscription</td>
			<td>Limited Conscription</td>
			<td>–</td>
			<td>Service by Requirement</td>
			<td>Inherited Service, Impressment, Scraping the Barrel</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Trade</td>
			<td>–</td>
			<td>–</td>
			<td>Free Trade</td>
			<td>Strategic Controls</td>
			<td>Export Oriented</td>
			<td>Protectionism</td>
			<td>Autarky, State Controlled Trade, Mercantilism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Foreign Direct Investment</td>
			<td>–</td>
			<td>–</td>
			<td>FDI Encouraged</td>
			<td>Regulated Foreign Investment</td>
			<td>–</td>
			<td>Capital Controls, Foreign Concessions</td>
			<td>Foreign Investment Banned</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Migration</td>
			<td>–</td>
			<td>–</td>
			<td>No Migration Controls</td>
			<td>Encouraged Immigration, Regulated Migration</td>
			<td>Quota Migration</td>
			<td>No Borders</td>
			<td>Contract Labor, Closed Borders, Deportation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Personal Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>Proportional</td>
			<td>No Personal Taxation</td>
			<td>Graduated</td>
			<td>Class-Based, Poll Taxation</td>
			<td>Profit Expropriation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Taxation Level</td>
			<td>–</td>
			<td>–</td>
			<td>Low Taxation</td>
			<td>Minimal Taxation</td>
			<td>Moderate Taxation</td>
			<td>High Taxation</td>
			<td>Extreme Taxation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic System</td>
			<td>–</td>
			<td>–</td>
			<td>Free Market Capitalism</td>
			<td>–</td>
			<td>State Guided Capitalism</td>
			<td>Customary Economy, Agrarian Economy, Extraction Economy, Rentier Economy, Market Socialism</td>
			<td>Command Economy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Monetary System</td>
			<td>–</td>
			<td>–</td>
			<td>Single Commodity Standard</td>
			<td>Dual Commodity Standard, Pegged Currency</td>
			<td>Mixed Standard</td>
			<td>Fiat Standard</td>
			<td>No Standard</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Financial System</td>
			<td>–</td>
			<td>–</td>
			<td>Independent Central Bank</td>
			<td>Free Banking, Capital Markets</td>
			<td>Commercial Banking</td>
			<td>Central Bank Interference</td>
			<td>No Banking System, Bank Nationalization</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>Meritocracy</td>
			<td>Stratified Society</td>
			<td>Affirmative Action</td>
			<td>Estate Society</td>
			<td>Caste System, Serfdom</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Property Law</td>
			<td>–</td>
			<td>–</td>
			<td>Property Rights</td>
			<td>Intellectual Property Protections</td>
			<td>–</td>
			<td>Customary Tenure, Cooperative Ownership</td>
			<td>Arbitrary Enforcement, State Ownership and Leasing</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Corporate Affairs</td>
			<td>–</td>
			<td>–</td>
			<td>Anti-Trust Regulation</td>
			<td>Non-Interference</td>
			<td>Consumer Protection</td>
			<td>Industry Titans, Stakeholder Corporations</td>
			<td>Royal Monopolies, State Enterprises Only</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Labor Associations</td>
			<td>–</td>
			<td>–</td>
			<td>Right To Associate</td>
			<td>–</td>
			<td>Anti-Strike Laws, Union Protections</td>
			<td>Combination Acts</td>
			<td>Guild System, Corporatized Unions, Factory Councils</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Worker Protections</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Workplace Safety Standards, Workers' Compensation</td>
			<td>No Worker Protections</td>
			<td>Minimum Wage, Offshoring Protections</td>
			<td>Employment Security, Automation Protections</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Bureaucracy</td>
			<td>–</td>
			<td>–</td>
			<td>Examinations</td>
			<td>Managerial</td>
			<td>Patronage</td>
			<td>Appointments</td>
			<td>Hereditary, Venal Offices</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>Public Schools</td>
			<td>Private Schools, Subsidized Tertiary</td>
			<td>Elite Schools, Universal Education</td>
			<td>Religious Schools</td>
			<td>Informal Schooling</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Welfare</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Income Security</td>
			<td>Charity Only, Poor Laws</td>
			<td>Safety Net</td>
			<td>Welfare State, Universal Basic Income</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Internal Security</td>
			<td>–</td>
			<td>–</td>
			<td>Guaranteed Liberties</td>
			<td>National Guard</td>
			<td>No Home Affairs, Regional Bailiffs</td>
			<td>Domestic Intelligence</td>
			<td>Secret Police, Police State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Criminal Justice</td>
			<td>–</td>
			<td>–</td>
			<td>Penal Correction</td>
			<td>Penitentiary System, Criminal Rehabilitation</td>
			<td>–</td>
			<td>Penal Labor, Severe Punishments</td>
			<td>Arbitrary Justice, Political Incarceration</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Judicial Composition</td>
			<td>–</td>
			<td>–</td>
			<td>Adversarial</td>
			<td>–</td>
			<td>Restorative</td>
			<td>Customary</td>
			<td>Inquisitive, Religious Law</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>Protected Speech</td>
			<td>Right of Assembly</td>
			<td>Socially Regulated</td>
			<td>Censorship</td>
			<td>Outlawed Dissent</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Women's Rights</td>
			<td>–</td>
			<td>–</td>
			<td>Propertied Women</td>
			<td>Women in the Workplace, Women's Suffrage</td>
			<td>Gender Equality</td>
			<td>Legal Guardianship, Gender Equity</td>
			<td>Enforced Patriarchy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Child Growth</td>
			<td>–</td>
			<td>–</td>
			<td>Compulsory Primary School</td>
			<td>Restricted Child Labor, Compulsory Secondary School</td>
			<td>Compulsory Tertiary Education</td>
			<td>Child Labor Allowed</td>
			<td>Child Soldiers Allowed</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Slavery</td>
			<td>–</td>
			<td>–</td>
			<td>-</td>
			<td>-</td>
			<td>Slavery Banned, Gradual Emancipation</td>
			<td>Legacy Slavery, Slave Trade, Colonial Slavery</td>
			<td>-</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Insolvency Law</td>
			<td>–</td>
			<td>–</td>
			<td>-</td>
			<td>Debt Restructuring, Bankruptcy Discharge</td>
			<td>Creditor Liquidation</td>
			<td>Debtors' Prison</td>
			<td>Peonage</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Fiscal Management (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Balanced Budget</td>
			<td>Austerity, Debt Reduction</td>
			<td>–</td>
			<td>Steady Deficit</td>
			<td>Expansionary</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic Development (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Laissez-Faire</td>
			<td>Infrastructure First</td>
			<td>–</td>
			<td>Industrial Promotion</td>
			<td>Developmental State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Night-Watchman State</td>
			<td>–</td>
			<td>Paternalist, Welfare State</td>
			<td>Order First</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Peacetime</td>
			<td>Armed Peace</td>
			<td>Demobilised</td>
			<td>Rearmament</td>
			<td>Total War</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Centralization, Army Model, Officer Composition, Navy Model, Colonization, Asset Taxation, Industrial Policy, Regulatory Structure, Work Hours, Financial Regulations, Commodity Regulations, Environmental Protection, Land Development, Healthcare, Pensions, Policing, Housing, Research System, Drug Regulations, Weapon Ownership.

</details>

<details>
<summary><b>Conservatives</b>: order, property, church and slow change (30 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Republic, Monarchy</td>
			<td>Chiefdom, Corporate State, Social Monarchy, Stratocracy</td>
			<td>Theocracy</td>
			<td>Council Republic, AI Governance</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>Wealth Voting</td>
			<td>Oligarchy, Landed Voting, Census Voting</td>
			<td>Autocracy, Technocracy</td>
			<td>Single-Party State, Universal Suffrage</td>
			<td>Direct Democracy, Anarchy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Role of the Legislature</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Crown in Council, Separation of Powers, Parliamentary Government, Rationalized Parliament</td>
			<td>Consultative Assembly</td>
			<td>Directoral Government, Executive Legislation</td>
			<td>Party-State Assembly</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Citizenship</td>
			<td>–</td>
			<td>–</td>
			<td>National Supremacy</td>
			<td>Cultural Exclusion, Racial Segregation</td>
			<td>Subjecthood, Ethnostate</td>
			<td>Cosmopolitanism</td>
			<td>Multiculturalism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Religious Acceptance</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>State Religion, Freedom of Conscience</td>
			<td>Separation of Church and State</td>
			<td>Secularism</td>
			<td>State Atheism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Political Parties</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Harassment, Patronage Politics, Non-Secret Ballots</td>
			<td>Secret Ballots</td>
			<td>Non-Partisan Commissions, Only Underground</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Election Cycles</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Snap Elections, Term and Snap Elections</td>
			<td>Term Elections</td>
			<td>No Elections</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>Jingoism, Flexible Policy</td>
			<td>Just War Doctrine, Armed Neutrality</td>
			<td>Ideological Interventionism, Collective Security</td>
			<td>Ultramilitarism</td>
			<td>Pacifism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Army Model</td>
			<td>–</td>
			<td>–</td>
			<td>Professional Army</td>
			<td>–</td>
			<td>Feudal Levies, National Militia, Private Military</td>
			<td>Tribal Levies</td>
			<td>Abolished Army</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Conscription Model</td>
			<td>–</td>
			<td>–</td>
			<td>Limited Conscription</td>
			<td>Service by Requirement</td>
			<td>Inherited Service, No Conscription</td>
			<td>Scraping the Barrel, Impressment</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Trade</td>
			<td>–</td>
			<td>–</td>
			<td>Mercantilism</td>
			<td>Protectionism, Export Oriented</td>
			<td>Strategic Controls, Free Trade</td>
			<td>Autarky</td>
			<td>State Controlled Trade</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Colonization</td>
			<td>–</td>
			<td>–</td>
			<td>Indirect Colonization</td>
			<td>Frontier Colonization, Colonial Resettlement, Neo-Imperialism</td>
			<td>Colonial Exploitation</td>
			<td>No Colonial Affairs, Nation Building</td>
			<td>Decolonization</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Personal Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>No Personal Taxation, Poll Taxation, Proportional</td>
			<td>Class-Based</td>
			<td>Graduated</td>
			<td>Profit Expropriation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Asset Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>No Asset Taxation, Land Assessment</td>
			<td>Yield Tithe, Property Valuation</td>
			<td>–</td>
			<td>Wealth Tax</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Taxation Level</td>
			<td>–</td>
			<td>–</td>
			<td>-</td>
			<td>Low Taxation, Moderate Taxation</td>
			<td>Minimal Taxation, High Taxation</td>
			<td>Extreme Taxation</td>
			<td>-</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic System</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Customary Economy, Agrarian Economy, Free Market Capitalism, State Guided Capitalism</td>
			<td>Extraction Economy, Rentier Economy</td>
			<td>–</td>
			<td>Market Socialism, Command Economy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Monetary System</td>
			<td>–</td>
			<td>–</td>
			<td>Single Commodity Standard</td>
			<td>Dual Commodity Standard, Pegged Currency</td>
			<td>Mixed Standard</td>
			<td>No Standard, Fiat Standard</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Financial System</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Commercial Banking, Capital Markets, Independent Central Bank</td>
			<td>Central Bank Interference, Free Banking</td>
			<td>No Banking System</td>
			<td>Bank Nationalization</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Stratified Society, Estate Society</td>
			<td>Meritocracy</td>
			<td>Caste System, Serfdom</td>
			<td>Affirmative Action</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Property Law</td>
			<td>–</td>
			<td>–</td>
			<td>-</td>
			<td>Property Rights, Customary Tenure</td>
			<td>Intellectual Property Protections</td>
			<td>Arbitrary Enforcement, Cooperative Ownership</td>
			<td>State Ownership and Leasing</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Corporate Affairs</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Royal Monopolies, Industry Titans, Non-Interference</td>
			<td>Anti-Trust Regulation, Consumer Protection</td>
			<td>Stakeholder Corporations</td>
			<td>State Enterprises Only</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Labor Associations</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Guild System, Combination Acts, Anti-Strike Laws</td>
			<td>Right To Associate</td>
			<td>Union Protections, Corporatized Unions</td>
			<td>Factory Councils</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Bureaucracy</td>
			<td>–</td>
			<td>–</td>
			<td>Patronage</td>
			<td>Venal Offices, Appointments</td>
			<td>Hereditary, Examinations</td>
			<td>Managerial</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>Private Schools</td>
			<td>Religious Schools, Elite Schools</td>
			<td>Informal Schooling, Public Schools</td>
			<td>Universal Education, Subsidized Tertiary</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Welfare</td>
			<td>–</td>
			<td>–</td>
			<td>Poor Laws</td>
			<td>Charity Only</td>
			<td>Income Security</td>
			<td>Safety Net</td>
			<td>Welfare State, Universal Basic Income</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Policing</td>
			<td>–</td>
			<td>–</td>
			<td>Dedicated Police Force</td>
			<td>Local Police Force</td>
			<td>Paramilitary Police, Private Police</td>
			<td>Communal Policing</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Internal Security</td>
			<td>–</td>
			<td>–</td>
			<td>-</td>
			<td>National Guard, Regional Bailiffs, Domestic Intelligence</td>
			<td>Guaranteed Liberties, Secret Police</td>
			<td>No Home Affairs</td>
			<td>Police State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Criminal Justice</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Severe Punishments, Penal Labor</td>
			<td>Penitentiary System, Political Incarceration, Penal Correction</td>
			<td>Criminal Rehabilitation, Arbitrary Justice</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>Socially Regulated</td>
			<td>Censorship</td>
			<td>Right of Assembly</td>
			<td>Protected Speech, Outlawed Dissent</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Women's Rights</td>
			<td>–</td>
			<td>–</td>
			<td>Legal Guardianship</td>
			<td>Propertied Women</td>
			<td>Enforced Patriarchy, Women in the Workplace</td>
			<td>Women's Suffrage, Gender Equality</td>
			<td>Gender Equity</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Fiscal Management (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Debt Reduction</td>
			<td>Austerity, Balanced Budget</td>
			<td>–</td>
			<td>Steady Deficit</td>
			<td>Expansionary</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic Development (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Infrastructure First, Industrial Promotion</td>
			<td>Laissez-Faire</td>
			<td>Developmental State</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Night-Watchman State, Order First, Paternalist</td>
			<td>–</td>
			<td>Welfare State</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Armed Peace</td>
			<td>Peacetime</td>
			<td>Rearmament</td>
			<td>Demobilised, Total War</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Centralization, Anti-Corruption, Officer Composition, Navy Model, Foreign Direct Investment, Migration, Industrial Policy, Regulatory Structure, Work Hours, Worker Protections, Financial Regulations, Commodity Regulations, Environmental Protection, Land Development, Healthcare, Pensions, Housing, Research System, Judicial Composition, Child Growth, Slavery, Insolvency Law, Drug Regulations, Weapon Ownership.

</details>

<details>
<summary><b>Reactionaries</b>: throne, altar and the old ranks (26 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>Monarchy</td>
			<td>Theocracy, Stratocracy</td>
			<td>Chiefdom</td>
			<td>Social Monarchy, Corporate State</td>
			<td>Republic, Council Republic, AI Governance</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>Autocracy</td>
			<td>Oligarchy, Landed Voting</td>
			<td>Single-Party State, Wealth Voting</td>
			<td>Technocracy</td>
			<td>Census Voting, Universal Suffrage, Direct Democracy, Anarchy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Role of the Legislature</td>
			<td>–</td>
			<td>–</td>
			<td>Executive Legislation, Consultative Assembly</td>
			<td>Crown in Council</td>
			<td>Rationalized Parliament</td>
			<td>Separation of Powers, Party-State Assembly</td>
			<td>Parliamentary Government, Directoral Government</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Citizenship</td>
			<td>–</td>
			<td>–</td>
			<td>Subjecthood, National Supremacy</td>
			<td>Ethnostate</td>
			<td>Racial Segregation</td>
			<td>Cultural Exclusion</td>
			<td>Cosmopolitanism, Multiculturalism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Religious Acceptance</td>
			<td>–</td>
			<td>–</td>
			<td>State Religion</td>
			<td>–</td>
			<td>Freedom of Conscience</td>
			<td>Separation of Church and State</td>
			<td>Secularism, State Atheism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Political Parties</td>
			<td>–</td>
			<td>–</td>
			<td>Only Underground</td>
			<td>Harassment</td>
			<td>Patronage Politics</td>
			<td>Secret Ballots, Non-Secret Ballots</td>
			<td>Non-Partisan Commissions</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Election Cycles</td>
			<td>–</td>
			<td>–</td>
			<td>No Elections</td>
			<td>–</td>
			<td>Snap Elections</td>
			<td>Term and Snap Elections</td>
			<td>Term Elections</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>Jingoism</td>
			<td>Ultramilitarism, Flexible Policy, Armed Neutrality</td>
			<td>Ideological Interventionism, Just War Doctrine</td>
			<td>Collective Security</td>
			<td>Pacifism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Army Model</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Feudal Levies, Professional Army</td>
			<td>National Militia, Private Military</td>
			<td>Tribal Levies</td>
			<td>Abolished Army</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Officer Composition</td>
			<td>–</td>
			<td>–</td>
			<td>Aristocratic Officers</td>
			<td>Purchased Commissions</td>
			<td>Military Caste</td>
			<td>Professional Officers, Politicized Officers</td>
			<td>Elected Officers</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Personal Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>Poll Taxation</td>
			<td>Class-Based</td>
			<td>No Personal Taxation</td>
			<td>Proportional</td>
			<td>Graduated, Profit Expropriation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Asset Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>Yield Tithe</td>
			<td>No Asset Taxation</td>
			<td>Land Assessment</td>
			<td>Property Valuation</td>
			<td>Wealth Tax</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic System</td>
			<td>–</td>
			<td>–</td>
			<td>Customary Economy</td>
			<td>Rentier Economy, Agrarian Economy</td>
			<td>Extraction Economy, State Guided Capitalism</td>
			<td>Free Market Capitalism</td>
			<td>Market Socialism, Command Economy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>Serfdom</td>
			<td>Estate Society</td>
			<td>Caste System, Stratified Society</td>
			<td>–</td>
			<td>Meritocracy, Affirmative Action</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Property Law</td>
			<td>–</td>
			<td>–</td>
			<td>Customary Tenure</td>
			<td>Arbitrary Enforcement</td>
			<td>Intellectual Property Protections, Property Rights</td>
			<td>State Ownership and Leasing</td>
			<td>Cooperative Ownership</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Labor Associations</td>
			<td>–</td>
			<td>–</td>
			<td>Guild System, Combination Acts</td>
			<td>Anti-Strike Laws</td>
			<td>–</td>
			<td>Corporatized Unions</td>
			<td>Right To Associate, Union Protections, Factory Councils</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Bureaucracy</td>
			<td>–</td>
			<td>–</td>
			<td>-</td>
			<td>Hereditary, Venal Offices, Patronage</td>
			<td>Appointments</td>
			<td>–</td>
			<td>Examinations, Managerial</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>Informal Schooling</td>
			<td>Elite Schools</td>
			<td>Religious Schools</td>
			<td>Private Schools</td>
			<td>Public Schools, Subsidized Tertiary, Universal Education</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Welfare</td>
			<td>–</td>
			<td>–</td>
			<td>Charity Only</td>
			<td>–</td>
			<td>Poor Laws</td>
			<td>-</td>
			<td>Income Security, Safety Net, Welfare State, Universal Basic Income</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Internal Security</td>
			<td>–</td>
			<td>–</td>
			<td>Regional Bailiffs, Secret Police</td>
			<td>National Guard, Domestic Intelligence</td>
			<td>Police State</td>
			<td>No Home Affairs</td>
			<td>Guaranteed Liberties</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Criminal Justice</td>
			<td>–</td>
			<td>–</td>
			<td>Arbitrary Justice, Severe Punishments</td>
			<td>Political Incarceration, Penal Labor</td>
			<td>Penitentiary System</td>
			<td>Penal Correction</td>
			<td>Criminal Rehabilitation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Judicial Composition</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Customary, Religious Law</td>
			<td>Inquisitive</td>
			<td>Adversarial</td>
			<td>Restorative</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>Censorship</td>
			<td>Socially Regulated, Outlawed Dissent</td>
			<td>–</td>
			<td>–</td>
			<td>Right of Assembly, Protected Speech</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Women's Rights</td>
			<td>–</td>
			<td>–</td>
			<td>Enforced Patriarchy, Legal Guardianship</td>
			<td>–</td>
			<td>Propertied Women</td>
			<td>Women in the Workplace</td>
			<td>Women's Suffrage, Gender Equality, Gender Equity</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Child Growth</td>
			<td>–</td>
			<td>–</td>
			<td>Child Soldiers Allowed</td>
			<td>Child Labor Allowed</td>
			<td>Restricted Child Labor</td>
			<td>Compulsory Primary School</td>
			<td>Compulsory Secondary School, Compulsory Tertiary Education</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Drug Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>Traditional Substances Only, Alcohol Banned, Total Prohibition</td>
			<td></td>
			<td></td>
			<td>Controlled Substances</td>
			<td>Drug Legalization, Safe Injection Sites</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Order First</td>
			<td>Paternalist</td>
			<td>Night-Watchman State</td>
			<td>–</td>
			<td>Welfare State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Armed Peace, Rearmament</td>
			<td>Peacetime, Total War</td>
			<td>Demobilised</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Centralization, Anti-Corruption, Conscription Model, Navy Model, Trade, Foreign Direct Investment, Migration, Colonization, Taxation Level, Monetary System, Financial System, Industrial Policy, Regulatory Structure, Corporate Affairs, Work Hours, Worker Protections, Financial Regulations, Commodity Regulations, Environmental Protection, Land Development, Healthcare, Pensions, Policing, Housing, Research System, Slavery, Insolvency Law, Weapon Ownership, Fiscal Management (policy), Economic Development (policy).

</details>

<details>
<summary><b>Chauvinists</b>: nation first, colonies, conscription and protected trade (22 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>Stratocracy</td>
			<td>Corporate State, Social Monarchy, AI Governance</td>
			<td>Monarchy, Republic</td>
			<td>Chiefdom, Theocracy</td>
			<td>Council Republic</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Role of the Legislature</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Executive Legislation, Rationalized Parliament</td>
			<td>Consultative Assembly, Crown in Council, Party-State Assembly</td>
			<td>Separation of Powers, Parliamentary Government</td>
			<td>Directoral Government</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Centralization</td>
			<td>–</td>
			<td>–</td>
			<td>Centralized</td>
			<td>–</td>
			<td>Devolved</td>
			<td>Fragmented, Confederation</td>
			<td>Decentralized</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Citizenship</td>
			<td>–</td>
			<td>–</td>
			<td>Ethnostate, National Supremacy</td>
			<td>Racial Segregation</td>
			<td>Subjecthood, Cultural Exclusion</td>
			<td>–</td>
			<td>Cosmopolitanism, Multiculturalism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Religious Acceptance</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>State Religion</td>
			<td>Freedom of Conscience, Separation of Church and State, Secularism</td>
			<td>–</td>
			<td>State Atheism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Anti-Corruption</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Bribery Laws, Anti-Corruption Agency</td>
			<td>–</td>
			<td>Independent Inquiries, Gifts and Graft</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>Jingoism</td>
			<td>Ultramilitarism</td>
			<td>Ideological Interventionism, Flexible Policy, Armed Neutrality</td>
			<td>Just War Doctrine</td>
			<td>Collective Security, Pacifism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Army Model</td>
			<td>–</td>
			<td>–</td>
			<td>Professional Army</td>
			<td>–</td>
			<td>National Militia, Private Military</td>
			<td>Feudal Levies</td>
			<td>Tribal Levies, Abolished Army</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Conscription Model</td>
			<td>–</td>
			<td>–</td>
			<td>Service by Requirement, Scraping the Barrel</td>
			<td>-</td>
			<td>Inherited Service, Impressment, Limited Conscription</td>
			<td>–</td>
			<td>No Conscription</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Officer Composition</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Professional Officers, Politicized Officers</td>
			<td>Military Caste, Aristocratic Officers</td>
			<td>Purchased Commissions</td>
			<td>Elected Officers</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Navy Model</td>
			<td>–</td>
			<td>–</td>
			<td>Capital Fleet</td>
			<td>Diplomatic Fleet</td>
			<td>Raiding Fleet</td>
			<td>Merchant Fleet, Coastal Defense</td>
			<td>No Permanent Navy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Trade</td>
			<td>–</td>
			<td>–</td>
			<td>Autarky, Protectionism</td>
			<td>Mercantilism, State Controlled Trade</td>
			<td>Strategic Controls, Export Oriented</td>
			<td>–</td>
			<td>Free Trade</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Foreign Direct Investment</td>
			<td>–</td>
			<td>–</td>
			<td>Foreign Investment Banned</td>
			<td>Capital Controls</td>
			<td>–</td>
			<td>Regulated Foreign Investment</td>
			<td>FDI Encouraged, Foreign Concessions</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Migration</td>
			<td>–</td>
			<td>–</td>
			<td>Closed Borders, Deportation</td>
			<td>Quota Migration</td>
			<td>Regulated Migration</td>
			<td>Contract Labor</td>
			<td>No Borders, Encouraged Immigration, No Migration Controls</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Colonization</td>
			<td>–</td>
			<td>–</td>
			<td>Colonial Resettlement, Colonial Exploitation, Neo-Imperialism</td>
			<td>Frontier Colonization, Indirect Colonization</td>
			<td>–</td>
			<td>Nation Building</td>
			<td>No Colonial Affairs, Decolonization</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Taxation Level</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>High Taxation, Moderate Taxation</td>
			<td>Low Taxation, Extreme Taxation</td>
			<td>Minimal Taxation</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Stratified Society</td>
			<td>Estate Society, Meritocracy</td>
			<td>Serfdom, Caste System</td>
			<td>–</td>
			<td>–</td>
			<td>Affirmative Action</td>
		</tr>
		<tr class="example-row">
			<td>Internal Security</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>National Guard, Domestic Intelligence, Secret Police</td>
			<td>Regional Bailiffs, Police State</td>
			<td>Guaranteed Liberties</td>
			<td>No Home Affairs</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Housing</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Housing Assistance, Housing Projects</td>
			<td>No Public Housing, Social Housing</td>
			<td>State Housing</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>Censorship</td>
			<td>Outlawed Dissent</td>
			<td>Socially Regulated</td>
			<td>Right of Assembly, Protected Speech</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Women's Rights</td>
			<td>–</td>
			<td>–</td>
			<td>Legal Guardianship</td>
			<td>Enforced Patriarchy</td>
			<td>Propertied Women</td>
			<td>Women in the Workplace, Women's Suffrage</td>
			<td>Gender Equality, Gender Equity</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Weapon Ownership</td>
			<td>–</td>
			<td>–</td>
			<td>Mandatory Ownership</td>
			<td>Gun Handouts</td>
			<td>Unregulated Firearms</td>
			<td>Military and Security Only, Firearm Licensing, Gun Control</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Order First, Paternalist</td>
			<td>Welfare State</td>
			<td>Night-Watchman State</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Rearmament</td>
			<td>Total War</td>
			<td>Armed Peace</td>
			<td>Peacetime</td>
			<td>Demobilised</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Distribution of Power, Political Parties, Election Cycles, Personal Taxation, Asset Taxation, Economic System, Monetary System, Financial System, Property Law, Industrial Policy, Regulatory Structure, Corporate Affairs, Labor Associations, Work Hours, Worker Protections, Financial Regulations, Commodity Regulations, Environmental Protection, Land Development, Bureaucracy, Education System, Healthcare, Welfare, Pensions, Policing, Research System, Criminal Justice, Judicial Composition, Child Growth, Slavery, Insolvency Law, Drug Regulations, Fiscal Management (policy), Economic Development (policy).

</details>

<details>
<summary><b>Fascists</b>: one leader, one nation, a militarised state and no unions (31 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>Corporate State, Social Monarchy, AI Governance</td>
			<td>Stratocracy</td>
			<td>-</td>
			<td>Monarchy, Chiefdom, Theocracy</td>
			<td>Republic, Council Republic</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>Single-Party State</td>
			<td>-</td>
			<td>Autocracy, Technocracy</td>
			<td>Oligarchy, </td>
			<td>Landed Voting, Wealth Voting, Census Voting, Universal Suffrage, Direct Democracy, Anarchy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Role of the Legislature</td>
			<td>–</td>
			<td>–</td>
			<td>Executive Legislation, Party-State Assembly</td>
			<td>–</td>
			<td>Consultative Assembly</td>
			<td>Crown in Council, Rationalized Parliament</td>
			<td>Separation of Powers, Parliamentary Government, Directoral Government</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Centralization</td>
			<td>–</td>
			<td>–</td>
			<td>Centralized</td>
			<td>–</td>
			<td>–</td>
			<td>Devolved</td>
			<td>Decentralized, Fragmented, Confederation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Citizenship</td>
			<td>–</td>
			<td>–</td>
			<td>Ethnostate</td>
			<td>National Supremacy, </td>
			<td>Subjecthood, Racial Segregation</td>
			<td>Cultural Exclusion</td>
			<td>Cosmopolitanism, Multiculturalism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Religious Acceptance</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>State Religion, Secularism, State Atheism</td>
			<td>-</td>
			<td>–</td>
			<td>Freedom of Conscience, Separation of Church and State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Political Parties</td>
			<td>–</td>
			<td>–</td>
			<td>Harassment</td>
			<td>Only Underground</td>
			<td>-</td>
			<td>Patronage Politics, Non-Secret Ballots, Secret Ballots</td>
			<td>Non-Partisan Commissions</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Election Cycles</td>
			<td>–</td>
			<td>–</td>
			<td>No Elections</td>
			<td>Snap Elections</td>
			<td>–</td>
			<td>Term and Snap Elections</td>
			<td>Term Elections</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>Ultramilitarism</td>
			<td>Ideological Interventionism, Jingoism</td>
			<td>Flexible Policy</td>
			<td>Armed Neutrality</td>
			<td>Just War Doctrine, Collective Security, Pacifism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Army Model</td>
			<td>–</td>
			<td>–</td>
			<td>Professional Army</td>
			<td>–</td>
			<td>Private Military, National Militia</td>
			<td>-</td>
			<td>Tribal Levies, Feudal Levies, Abolished Army</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Conscription Model</td>
			<td>–</td>
			<td>–</td>
			<td>Service by Requirement, Scraping the Barrel</td>
			<td>–</td>
			<td>Impressment, Limited Conscription</td>
			<td>Inherited Service</td>
			<td>No Conscription</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Officer Composition</td>
			<td>–</td>
			<td>–</td>
			<td>Politicized Officers</td>
			<td>Military Caste</td>
			<td>Professional Officers</td>
			<td>Aristocratic Officers</td>
			<td>Purchased Commissions, Elected Officers</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Navy Model</td>
			<td>–</td>
			<td>–</td>
			<td>Raiding Fleet, Capital Fleet</td>
			<td>-</td>
			<td>Diplomatic Fleet</td>
			<td>Merchant Fleet, Coastal Defense</td>
			<td>No Permanent Navy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Trade</td>
			<td>–</td>
			<td>–</td>
			<td>Autarky, State Controlled Trade</td>
			<td>Mercantilism, Protectionism, Strategic Controls</td>
			<td>–</td>
			<td>Export Oriented</td>
			<td>Free Trade</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Foreign Direct Investment</td>
			<td>–</td>
			<td>–</td>
			<td>Foreign Investment Banned, Capital Controls</td>
			<td>–</td>
			<td>Regulated Foreign Investment</td>
			<td>–</td>
			<td>FDI Encouraged, Foreign Concessions</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Migration</td>
			<td>–</td>
			<td>–</td>
			<td>Deportation</td>
			<td>Quota Migration, Closed Borders</td>
			<td>Contract Labor</td>
			<td>Regulated Migration</td>
			<td>No Borders, Encouraged Immigration, No Migration Controls</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Colonization</td>
			<td>–</td>
			<td>–</td>
			<td>Colonial Resettlement, Colonial Exploitation</td>
			<td>Frontier Colonization, Neo-Imperialism</td>
			<td>–</td>
			<td>Indirect Colonization</td>
			<td>No Colonial Affairs, Nation Building, Decolonization</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic System</td>
			<td>–</td>
			<td>–</td>
			<td>State Guided Capitalism, Market Socialism</td>
			<td>Agrarian Economy, Command Economy</td>
			<td>Extraction Economy</td>
			<td>Customary Economy, Rentier Economy, Free Market Capitalism</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Financial System</td>
			<td>–</td>
			<td>–</td>
			<td>Bank Nationalization, Central Bank Interference</td>
			<td>-</td>
			<td>Commercial Banking</td>
			<td>Capital Markets</td>
			<td>No Banking System, Independent Central Bank, Free Banking</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Caste System, Stratified Society</td>
			<td>Estate Society, Meritocracy</td>
			<td>Serfdom</td>
			<td>Affirmative Action</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Industrial Policy</td>
			<td>–</td>
			<td>–</td>
			<td>Heavy Industry Focus</td>
			<td>Agriculture Focus, Extraction Focus</td>
			<td>Light Industry Focus</td>
			<td>No Focus, Services Focus</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Corporate Affairs</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Industry Titans, State Enterprises Only</td>
			<td>Royal Monopolies, Consumer Protection, Stakeholder Corporations</td>
			<td>Anti-Trust Regulation</td>
			<td>Non-Interference</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Labor Associations</td>
			<td>–</td>
			<td>–</td>
			<td>Corporatized Unions</td>
			<td>Combination Acts, Anti-Strike Laws</td>
			<td>Guild System</td>
			<td>–</td>
			<td>Right To Associate, Union Protections, Factory Councils</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Bureaucracy</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Patronage, Appointments</td>
			<td>Managerial</td>
			<td>Venal Offices, Examinations</td>
			<td>Hereditary</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>Public Schools</td>
			<td>Subsidized Tertiary, Universal Education</td>
			<td>Elite Schools</td>
			<td>Informal Schooling, Religious Schools, Private Schools</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Policing</td>
			<td>–</td>
			<td>–</td>
			<td>Paramilitary Police</td>
			<td>–</td>
			<td>Dedicated Police Force</td>
			<td>Local Police Force, Private Police</td>
			<td>Communal Policing</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Internal Security</td>
			<td>–</td>
			<td>–</td>
			<td>Police State</td>
			<td>Secret Police</td>
			<td>Domestic Intelligence</td>
			<td>National Guard, Regional Bailiffs</td>
			<td>No Home Affairs, Guaranteed Liberties</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Criminal Justice</td>
			<td>–</td>
			<td>–</td>
			<td>Political Incarceration</td>
			<td>Arbitrary Justice, Penal Labor</td>
			<td>Severe Punishments</td>
			<td>Penitentiary System</td>
			<td>Penal Correction, Criminal Rehabilitation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>Outlawed Dissent</td>
			<td>–</td>
			<td>Censorship</td>
			<td>Socially Regulated</td>
			<td>Right of Assembly, Protected Speech</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Women's Rights</td>
			<td>–</td>
			<td>–</td>
			<td>Legal Guardianship</td>
			<td>Women in the Workplace, Propertied Women, Enforced Patriarchy</td>
			<td>-</td>
			<td>Women's Suffrage</td>
			<td>Gender Equality, Gender Equity</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Weapon Ownership</td>
			<td>–</td>
			<td>–</td>
			<td>-</td>
			<td>Mandatory Ownership, Military and Security Only</td>
			<td>Firearm Licensing, Gun Control, Gun Handouts</td>
			<td>Unregulated Firearms</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Fiscal Management (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Expansionary</td>
			<td>Steady Deficit</td>
			<td>Balanced Budget</td>
			<td>Austerity</td>
			<td>Debt Reduction</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic Development (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Developmental State</td>
			<td>Industrial Promotion</td>
			<td>Infrastructure First</td>
			<td>–</td>
			<td>Laissez-Faire</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Order First</td>
			<td>–</td>
			<td>Paternalist, Welfare State</td>
			<td>–</td>
			<td>Night-Watchman State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Rearmament</td>
			<td>Total War</td>
			<td>Armed Peace</td>
			<td>–</td>
			<td>Demobilised, Peacetime</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Anti-Corruption, Personal Taxation, Asset Taxation, Taxation Level, Monetary System, Property Law, Regulatory Structure, Work Hours, Worker Protections, Financial Regulations, Commodity Regulations, Environmental Protection, Land Development, Healthcare, Welfare, Pensions, Housing, Research System, Judicial Composition, Child Growth, Slavery, Insolvency Law, Drug Regulations.

</details>

### Views: Contextual groups

<details>
<summary><b>Independence Supporters</b>: their own state, free speech and no secret police (7 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Census Voting, Universal Suffrage, Direct Democracy</td>
			<td>Landed Voting, Wealth Voting, Anarchy</td>
			<td>Single-Party State, Autocracy, Oligarchy, Technocracy</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Political Parties</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Secret Ballots, Non-Partisan Commissions</td>
			<td>Patronage Politics, Non-Secret Ballots</td>
			<td>–</td>
			<td>Only Underground, Harassment</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Colonization</td>
			<td>–</td>
			<td>–</td>
			<td>Decolonization</td>
			<td>No Colonial Affairs, Nation Building</td>
			<td>Indirect Colonization</td>
			<td>Frontier Colonization, Neo-Imperialism</td>
			<td>Colonial Resettlement, Colonial Exploitation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Policing</td>
			<td>–</td>
			<td>–</td>
			<td>Local Police Force, Communal Policing</td>
			<td>–</td>
			<td>Private Police, Dedicated Police Force</td>
			<td>-</td>
			<td>Paramilitary Police</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Internal Security</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>No Home Affairs, Guaranteed Liberties</td>
			<td>Regional Bailiffs</td>
			<td>National Guard</td>
			<td>Domestic Intelligence, Secret Police, Police State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>Right of Assembly</td>
			<td>Protected Speech</td>
			<td>Socially Regulated</td>
			<td>–</td>
			<td>Outlawed Dissent, Censorship</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Weapon Ownership</td>
			<td>–</td>
			<td>–</td>
			<td>Gun Handouts</td>
			<td>Unregulated Firearms</td>
			<td>Mandatory Ownership</td>
			<td>Firearm Licensing, Gun Control</td>
			<td>Military and Security Only</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Governance Principles, Role of the Legislature, Centralization, Citizenship, Religious Acceptance, Election Cycles, Anti-Corruption, Diplomacy, Army Model, Conscription Model, Officer Composition, Navy Model, Trade, Foreign Direct Investment, Migration, Personal Taxation, Asset Taxation, Taxation Level, Economic System, Monetary System, Financial System, Social Mobility, Property Law, Industrial Policy, Regulatory Structure, Corporate Affairs, Labor Associations, Work Hours, Worker Protections, Financial Regulations, Commodity Regulations, Environmental Protection, Land Development, Bureaucracy, Education System, Healthcare, Welfare, Pensions, Housing, Research System, Criminal Justice, Judicial Composition, Women's Rights, Child Growth, Slavery, Insolvency Law, Drug Regulations, Fiscal Management (policy), Economic Development (policy), Sociopolitical Policy (policy), Military Readiness (policy).

</details>

<details>
<summary><b>Cultural Minorities</b>: equal citizenship, devolution and free speech (13 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Universal Suffrage, Direct Democracy</td>
			<td>Technocracy, Census Voting, Anarchy</td>
			<td>Autocracy, Oligarchy, Landed Voting, Wealth Voting</td>
			<td>Single-Party State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Centralization</td>
			<td>–</td>
			<td>–</td>
			<td>Decentralized, Devolved</td>
			<td>Fragmented, Confederation</td>
			<td>–</td>
			<td>–</td>
			<td>Centralized</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Citizenship</td>
			<td>–</td>
			<td>–</td>
			<td>Multiculturalism</td>
			<td>Cosmopolitanism</td>
			<td>–</td>
			<td>Cultural Exclusion</td>
			<td>Subjecthood, Ethnostate, National Supremacy, Racial Segregation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Political Parties</td>
			<td>–</td>
			<td>–</td>
			<td>Non-Partisan Commissions, Secret Ballots</td>
			<td>-</td>
			<td>Patronage Politics, Non-Secret Ballots</td>
			<td>–</td>
			<td>Only Underground, Harassment</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Conscription Model</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>No Conscription</td>
			<td>Inherited Service, Limited Conscription</td>
			<td>Impressment, Service by Requirement</td>
			<td>Scraping the Barrel</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Migration</td>
			<td>–</td>
			<td>–</td>
			<td>Encouraged Immigration</td>
			<td>No Borders, No Migration Controls, Regulated Migration</td>
			<td>–</td>
			<td>Quota Migration, Contract Labor</td>
			<td>Closed Borders, Deportation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Colonization</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Nation Building, Decolonization</td>
			<td>No Colonial Affairs, Indirect Colonization, Neo-Imperialism</td>
			<td>Frontier Colonization</td>
			<td>Colonial Resettlement, Colonial Exploitation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Social Mobility</td>
			<td>–</td>
			<td>–</td>
			<td>Affirmative Action</td>
			<td>Meritocracy</td>
			<td>Stratified Society</td>
			<td>Serfdom, Estate Society</td>
			<td>Caste System</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Policing</td>
			<td>–</td>
			<td>–</td>
			<td>Communal Policing</td>
			<td>Local Police Force</td>
			<td>Dedicated Police Force</td>
			<td>Private Police</td>
			<td>Paramilitary Police</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Internal Security</td>
			<td>–</td>
			<td>–</td>
			<td>Guaranteed Liberties</td>
			<td>No Home Affairs</td>
			<td>Regional Bailiffs</td>
			<td>National Guard, Domestic Intelligence</td>
			<td>Secret Police, Police State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Judicial Composition</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Customary, Restorative, Adversarial</td>
			<td>–</td>
			<td>Inquisitive, Religious Law</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>Protected Speech</td>
			<td>Right of Assembly</td>
			<td>–</td>
			<td>Socially Regulated, Censorship</td>
			<td>Outlawed Dissent</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Slavery</td>
			<td>–</td>
			<td>–</td>
			<td>Slavery Banned</td>
			<td>Gradual Emancipation</td>
			<td>–</td>
			<td>–</td>
			<td>Slave Trade, Colonial Slavery, Legacy Slavery</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Night-Watchman State, Welfare State</td>
			<td>Paternalist</td>
			<td>–</td>
			<td>Order First</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Governance Principles, Role of the Legislature, Religious Acceptance, Election Cycles, Anti-Corruption, Diplomacy, Army Model, Officer Composition, Navy Model, Trade, Foreign Direct Investment, Personal Taxation, Asset Taxation, Taxation Level, Economic System, Monetary System, Financial System, Property Law, Industrial Policy, Regulatory Structure, Corporate Affairs, Labor Associations, Work Hours, Worker Protections, Financial Regulations, Commodity Regulations, Environmental Protection, Land Development, Bureaucracy, Education System, Healthcare, Welfare, Pensions, Housing, Research System, Criminal Justice, Women's Rights, Child Growth, Insolvency Law, Drug Regulations, Weapon Ownership, Fiscal Management (policy), Economic Development (policy), Military Readiness (policy).

</details>

<details>
<summary><b>Religious Minorities</b>: freedom of conscience and free speech (9 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Republic</td>
			<td>Chiefdom, Monarchy, Council Republic, Corporate State, Social Monarchy, AI Governance, Stratocracy</td>
			<td>–</td>
			<td>Theocracy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Citizenship</td>
			<td>–</td>
			<td>–</td>
			<td>Multiculturalism</td>
			<td>Cosmopolitanism</td>
			<td>Cultural Exclusion</td>
			<td>Subjecthood, National Supremacy, Racial Segregation</td>
			<td>Ethnostate</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Religious Acceptance</td>
			<td>–</td>
			<td>–</td>
			<td>Separation of Church and State, Freedom of Conscience</td>
			<td>Secularism</td>
			<td>-</td>
			<td>–</td>
			<td>State Religion, State Atheism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Political Parties</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Secret Ballots</td>
			<td>Patronage Politics, Non-Secret Ballots, Non-Partisan Commissions</td>
			<td>Only Underground, Harassment</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Migration</td>
			<td>–</td>
			<td>–</td>
			<td>Encouraged Immigration</td>
			<td>No Migration Controls, Regulated Migration</td>
			<td>No Borders, Contract Labor</td>
			<td>Quota Migration, Closed Borders</td>
			<td>Deportation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Education System</td>
			<td>–</td>
			<td>–</td>
			<td>Private Schools</td>
			<td>Informal Schooling, Religious Schools</td>
			<td>Elite Schools, Subsidized Tertiary, Universal Education</td>
			<td>Public Schools</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Internal Security</td>
			<td>–</td>
			<td>–</td>
			<td>Guaranteed Liberties</td>
			<td>–</td>
			<td>No Home Affairs, Regional Bailiffs, National Guard</td>
			<td>Domestic Intelligence</td>
			<td>Secret Police, Police State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Judicial Composition</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Restorative, Adversarial</td>
			<td>Customary</td>
			<td>Inquisitive</td>
			<td>Religious Law</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>Protected Speech</td>
			<td>Right of Assembly</td>
			<td>–</td>
			<td>Socially Regulated, Censorship</td>
			<td>Outlawed Dissent</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Distribution of Power, Role of the Legislature, Centralization, Election Cycles, Anti-Corruption, Diplomacy, Army Model, Conscription Model, Officer Composition, Navy Model, Trade, Foreign Direct Investment, Colonization, Personal Taxation, Asset Taxation, Taxation Level, Economic System, Monetary System, Financial System, Social Mobility, Property Law, Industrial Policy, Regulatory Structure, Corporate Affairs, Labor Associations, Work Hours, Worker Protections, Financial Regulations, Commodity Regulations, Environmental Protection, Land Development, Bureaucracy, Healthcare, Welfare, Pensions, Policing, Housing, Research System, Criminal Justice, Women's Rights, Child Growth, Slavery, Insolvency Law, Drug Regulations, Weapon Ownership, Fiscal Management (policy), Economic Development (policy), Sociopolitical Policy (policy), Military Readiness (policy).

</details>

<details>
<summary><b>Separatists</b>: decentralization, local police and no conscription (9 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Centralization</td>
			<td>–</td>
			<td>–</td>
			<td>Decentralized, Fragmented</td>
			<td>Confederation</td>
			<td>Devolved</td>
			<td>–</td>
			<td>Centralized</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Citizenship</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Multiculturalism</td>
			<td>Subjecthood, Cosmopolitanism</td>
			<td>-</td>
			<td>Cultural Exclusion, Ethnostate, National Supremacy, Racial Segregation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Political Parties</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Secret Ballots, Non-Partisan Commissions</td>
			<td>Patronage Politics, Non-Secret Ballots</td>
			<td>–</td>
			<td>Only Underground, Harassment</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Conscription Model</td>
			<td>–</td>
			<td>–</td>
			<td>No Conscription</td>
			<td>–</td>
			<td>-</td>
			<td>Inherited Service, Limited Conscription, Service by Requirement</td>
			<td>Impressment, Scraping the Barrel</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Colonization</td>
			<td>–</td>
			<td>–</td>
			<td>Decolonization</td>
			<td>-</td>
			<td>No Colonial Affairs, Nation Building</td>
			<td>Indirect Colonization</td>
			<td>Frontier Colonization, Colonial Exploitation, Neo-Imperialism, Colonial Resettlement</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Policing</td>
			<td>–</td>
			<td>–</td>
			<td>Communal Policing</td>
			<td>Local Police Force</td>
			<td>Private Police</td>
			<td>Dedicated Police Force</td>
			<td>Paramilitary Police</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Internal Security</td>
			<td>–</td>
			<td>–</td>
			<td>No Home Affairs</td>
			<td>Guaranteed Liberties</td>
			<td>Regional Bailiffs</td>
			<td>National Guard</td>
			<td>Domestic Intelligence, Secret Police, Police State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Speech</td>
			<td>–</td>
			<td>–</td>
			<td>Right of Assembly</td>
			<td>Protected Speech</td>
			<td>Socially Regulated</td>
			<td>–</td>
			<td>Outlawed Dissent, Censorship</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Weapon Ownership</td>
			<td>–</td>
			<td>–</td>
			<td>Gun Handouts</td>
			<td>Unregulated Firearms</td>
			<td>Mandatory Ownership</td>
			<td>Firearm Licensing</td>
			<td>Military and Security Only, Gun Control</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Sociopolitical Policy (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Night-Watchman State</td>
			<td>Paternalist, Welfare State</td>
			<td>–</td>
			<td>Order First</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Governance Principles, Distribution of Power, Role of the Legislature, Religious Acceptance, Election Cycles, Anti-Corruption, Diplomacy, Army Model, Officer Composition, Navy Model, Trade, Foreign Direct Investment, Migration, Personal Taxation, Asset Taxation, Taxation Level, Economic System, Monetary System, Financial System, Social Mobility, Property Law, Industrial Policy, Regulatory Structure, Corporate Affairs, Labor Associations, Work Hours, Worker Protections, Financial Regulations, Commodity Regulations, Environmental Protection, Land Development, Bureaucracy, Education System, Healthcare, Welfare, Pensions, Housing, Research System, Criminal Justice, Judicial Composition, Women's Rights, Child Growth, Slavery, Insolvency Law, Drug Regulations, Fiscal Management (policy), Economic Development (policy), Military Readiness (policy).

</details>

<details>
<summary><b>Supernationalists</b>: one strong state for the whole nation (4 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Centralization</td>
			<td>–</td>
			<td>–</td>
			<td>Centralized</td>
			<td>–</td>
			<td>Confederation, Devolved</td>
			<td>–</td>
			<td>Decentralized, Fragmented</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Citizenship</td>
			<td>–</td>
			<td>–</td>
			<td>National Supremacy</td>
			<td>Ethnostate, Cultural Exclusion</td>
			<td>Subjecthood, Racial Segregation</td>
			<td>Cosmopolitanism, Multiculturalism</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Diplomacy</td>
			<td>–</td>
			<td>–</td>
			<td>Jingoism</td>
			<td>Ultramilitarism, Flexible Policy</td>
			<td>Ideological Interventionism, Just War Doctrine</td>
			<td>Collective Security, Armed Neutrality</td>
			<td>Pacifism</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Army Model</td>
			<td>–</td>
			<td>–</td>
			<td>Professional Army</td>
			<td>National Militia</td>
			<td>Private Military</td>
			<td>Feudal Levies</td>
			<td>Tribal Levies, Abolished Army</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Rearmament</td>
			<td>Armed Peace, Total War</td>
			<td>–</td>
			<td>Peacetime</td>
			<td>Demobilised</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Governance Principles, Distribution of Power, Role of the Legislature, Religious Acceptance, Political Parties, Election Cycles, Anti-Corruption, Conscription Model, Officer Composition, Navy Model, Trade, Foreign Direct Investment, Migration, Colonization, Personal Taxation, Asset Taxation, Taxation Level, Economic System, Monetary System, Financial System, Social Mobility, Property Law, Industrial Policy, Regulatory Structure, Corporate Affairs, Labor Associations, Work Hours, Worker Protections, Financial Regulations, Commodity Regulations, Environmental Protection, Land Development, Bureaucracy, Education System, Healthcare, Welfare, Pensions, Policing, Internal Security, Housing, Research System, Criminal Justice, Judicial Composition, Speech, Women's Rights, Child Growth, Slavery, Insolvency Law, Drug Regulations, Weapon Ownership, Fiscal Management (policy), Economic Development (policy), Sociopolitical Policy (policy).

</details>

<details>
<summary><b>Foreign Interests</b>: concessions, free trade, hard money and no regulation (22 of 54 law categories)</summary>

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Category</th>
			<th>+4</th>
			<th>+3</th>
			<th>+2</th>
			<th>+1</th>
			<th>0</th>
			<th>−1</th>
			<th>−2</th>
			<th>−3</th>
			<th>−4</th>
		</tr>
		<tr class="example-row">
			<td>Governance Principles</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>AI Governance</td>
			<td>Chiefdom, Monarchy, Theocracy, Republic, Stratocracy</td>
			<td>Social Monarchy, Corporate State</td>
			<td>Council Republic</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Distribution of Power</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Autocracy, Oligarchy, Landed Voting, Wealth Voting</td>
			<td>Single-Party State, Technocracy, Census Voting, Universal Suffrage</td>
			<td>Direct Democracy</td>
			<td>Anarchy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Citizenship</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Cosmopolitanism, Multiculturalism</td>
			<td>Subjecthood, Racial Segregation, Cultural Exclusion</td>
			<td>National Supremacy</td>
			<td>Ethnostate</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Anti-Corruption</td>
			<td>–</td>
			<td>–</td>
			<td>Gifts and Graft</td>
			<td>Bribery Laws</td>
			<td>–</td>
			<td>-</td>
			<td>Independent Inquiries, Anti-Corruption Agency</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Navy Model</td>
			<td>–</td>
			<td>–</td>
			<td>Merchant Fleet</td>
			<td>Coastal Defense</td>
			<td>Diplomatic Fleet</td>
			<td>Capital Fleet, No Permanent Navy</td>
			<td>Raiding Fleet</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Trade</td>
			<td>–</td>
			<td>–</td>
			<td>Free Trade, Export Oriented</td>
			<td>–</td>
			<td>–</td>
			<td>Mercantilism, Protectionism, Strategic Controls</td>
			<td>Autarky, State Controlled Trade</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Foreign Direct Investment</td>
			<td>–</td>
			<td>–</td>
			<td>Foreign Concessions</td>
			<td>FDI Encouraged</td>
			<td>–</td>
			<td>Regulated Foreign Investment</td>
			<td>Foreign Investment Banned, Capital Controls</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Migration</td>
			<td>–</td>
			<td>–</td>
			<td>Contract Labor</td>
			<td>Encouraged Immigration, No Migration Controls</td>
			<td>No Borders, Regulated Migration</td>
			<td>Quota Migration</td>
			<td>Closed Borders, Deportation</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Taxation Level</td>
			<td>–</td>
			<td>–</td>
			<td>Minimal Taxation</td>
			<td>Low Taxation</td>
			<td>Moderate Taxation</td>
			<td>High Taxation, Extreme Taxation</td>
			<td>-</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic System</td>
			<td>–</td>
			<td>–</td>
			<td>Extraction Economy, Free Market Capitalism</td>
			<td>Rentier Economy</td>
			<td>Customary Economy, Agrarian Economy</td>
			<td>State Guided Capitalism</td>
			<td>Market Socialism, Command Economy</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Monetary System</td>
			<td>–</td>
			<td>–</td>
			<td>Pegged Currency</td>
			<td>Single Commodity Standard</td>
			<td>Dual Commodity Standard</td>
			<td>Mixed Standard</td>
			<td>No Standard, Fiat Standard</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Financial System</td>
			<td>–</td>
			<td>–</td>
			<td>Capital Markets</td>
			<td>Commercial Banking, Free Banking, Independent Central Bank</td>
			<td>–</td>
			<td>–</td>
			<td>No Banking System, Central Bank Interference, Bank Nationalization</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Property Law</td>
			<td>–</td>
			<td>–</td>
			<td>Property Rights, Intellectual Property Protections</td>
			<td>–</td>
			<td>–</td>
			<td>Customary Tenure</td>
			<td>Arbitrary Enforcement, State Ownership and Leasing, Cooperative Ownership</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Industrial Policy</td>
			<td>–</td>
			<td>–</td>
			<td>Extraction Focus</td>
			<td>No Focus</td>
			<td>Agriculture Focus, Light Industry Focus, Heavy Industry Focus, Services Focus</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Regulatory Structure</td>
			<td>–</td>
			<td>–</td>
			<td>Self-Regulation</td>
			<td>Performance-Based, Incentive-Based</td>
			<td>–</td>
			<td>Management-Based, Responsive and Risk Based</td>
			<td>Command and Control</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Corporate Affairs</td>
			<td>–</td>
			<td>–</td>
			<td>Industry Titans, Non-Interference</td>
			<td>–</td>
			<td>Royal Monopolies</td>
			<td>Consumer Protection</td>
			<td>Anti-Trust Regulation, Stakeholder Corporations, State Enterprises Only</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Labor Associations</td>
			<td>–</td>
			<td>–</td>
			<td>Combination Acts</td>
			<td>Anti-Strike Laws</td>
			<td>Right To Associate</td>
			<td>Guild System, Corporatized Unions</td>
			<td>Union Protections, Factory Councils</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Worker Protections</td>
			<td>–</td>
			<td>–</td>
			<td>No Worker Protections</td>
			<td>–</td>
			<td>Workplace Safety Standards</td>
			<td>Workers' Compensation</td>
			<td>Minimum Wage, Employment Security, Offshoring Protections, Automation Protections</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Financial Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>No Financial Regulations</td>
			<td>–</td>
			<td>-</td>
			<td>Usury Laws, Financial Disclosure, Prudential Regulations</td>
			<td>Investment Regulations</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Commodity Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>No Commodity Regulations</td>
			<td>–</td>
			<td>–</td>
			<td>Quality Standards</td>
			<td>Price Controls, Production Quotas</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Environmental Protection</td>
			<td>–</td>
			<td>–</td>
			<td>No Environmental Laws</td>
			<td>–</td>
			<td>Forest Protection</td>
			<td>Nature Conservation, Pollution Controls</td>
			<td>Emission Controls, Net Zero, Industry Bans</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Policing</td>
			<td>–</td>
			<td>–</td>
			<td>Private Police</td>
			<td>Dedicated Police Force, Paramilitary Police</td>
			<td>Local Police Force</td>
			<td>Communal Policing</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Fiscal Management (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Austerity, Debt Reduction</td>
			<td>Balanced Budget</td>
			<td>–</td>
			<td>Steady Deficit</td>
			<td>Expansionary</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Economic Development (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>Laissez-Faire</td>
			<td>Infrastructure First</td>
			<td>–</td>
			<td>Industrial Promotion</td>
			<td>Developmental State</td>
			<td>–</td>
			<td>–</td>
		</tr>
		<tr class="example-row">
			<td>Military Readiness (policy)</td>
			<td>–</td>
			<td>–</td>
			<td>–</td>
			<td>Demobilised, Peacetime</td>
			<td>Armed Peace</td>
			<td>Rearmament</td>
			<td>Total War</td>
			<td>–</td>
			<td>–</td>
		</tr>
	</table>
</div>

**Indifferent to everything in:** Role of the Legislature, Centralization, Religious Acceptance, Political Parties, Election Cycles, Diplomacy, Army Model, Conscription Model, Officer Composition, Colonization, Personal Taxation, Asset Taxation, Social Mobility, Work Hours, Land Development, Bureaucracy, Education System, Healthcare, Welfare, Pensions, Internal Security, Housing, Research System, Criminal Justice, Judicial Composition, Speech, Women's Rights, Child Growth, Slavery, Insolvency Law, Drug Regulations, Weapon Ownership, Sociopolitical Policy (policy).

</details>

### How the views were tested

Every possible change from one law to another in the same category was checked against the 29 institutional and ideological groups, without traits or amenability.

- On an average change, 22% of groups support, 22% reject and 56% abstain. Only 4% of positions reach the limit of 100.
- Of 1,786 possible changes, 41 have no supporter. Most are steps to an extreme or back to a worse deal, such as Net Zero to Industry Bans or Bankruptcy Discharge to Creditor Liquidation. Traits can fill 15 of them.
- Eight laws are liked by none of these groups: Coastal Defense, No Permanent Navy, Foreign Concessions, No Public Housing, Creditor Liquidation, Slave Trade, Colonial Slavery and Legacy Slavery. A group only supports one of them if it dislikes the current law even more, or has a trait for it.
- Nobody wants slavery back without the Slaver trait.

## Appendix B: Trait list

How traits work is explained under [Traits](#traits). "From" is when groups can first gain the trait. A tech there is a suggestion.

### Traits: Every view

These two change every view the group has:

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Trait</th>
			<th>Effect</th>
			<th width=140px>Opposite</th>
			<th>Groups that often have it</th>
			<th>From</th>
		</tr>
		<tr class="example-row">
			<td>Moderate</td>
			<td>The group's own views count half</td>
			<td>Radical</td>
			<td>Socialists who accept the system</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Radical</td>
			<td>The group's own views count one and a half times</td>
			<td>Moderate</td>
			<td>Groups shut out of power</td>
			<td>Start</td>
		</tr>
	</table>
</div>

### Traits: Society

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Trait</th>
			<th>Views it adds</th>
			<th width=140px>Opposite</th>
			<th>Groups that often have it</th>
			<th>From</th>
		</tr>
		<tr class="example-row">
			<td>Slaver</td>
			<td><p><b>Slavery:</b> +4 Colonial Slavery, Legacy Slavery; +3 Slave Trade; −2 Gradual Emancipation; −4 Slavery Banned</p></td>
			<td>Abolitionist</td>
			<td>Landowners in slave-owning countries</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Abolitionist</td>
			<td><p><b>Slavery:</b> +4 Slavery Banned; +2 Gradual Emancipation; −3 Legacy Slavery; −4 Slave Trade, Colonial Slavery</p></td>
			<td>Slaver</td>
			<td>Clergy, Liberals, Intelligentsia</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Segregationist</td>
			<td><p><b>Citizenship:</b> +4 Racial Segregation; +2 Ethnostate, Cultural Exclusion; +1 National Supremacy; −3 Cosmopolitanism; −4 Multiculturalism</p></td>
			<td>Civil Rights</td>
			<td>Landowners, Laborists, Reactionaries</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Civil Rights</td>
			<td><p><b>Citizenship:</b> +4 Multiculturalism; +3 Cosmopolitanism; −2 National Supremacy, Cultural Exclusion; −4 Subjecthood, Ethnostate, Racial Segregation</p></td>
			<td>Segregationist</td>
			<td>Liberals, Clergy, Laborists</td>
			<td>Civil Rights (1960)</td>
		</tr>
		<tr class="example-row">
			<td>Nativist</td>
			<td><p><b>Migration:</b> +4 Closed Borders; +3 Quota Migration; +2 Deportation; −2 No Migration Controls, Contract Labor; −3 Encouraged Immigration; −4 No Borders<br><b>Citizenship:</b> +2 National Supremacy, Cultural Exclusion; +1 Ethnostate; −1 Cosmopolitanism; −2 Multiculturalism</p></td>
			<td>Open Door</td>
			<td>Laborists, Patriots</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Open Door</td>
			<td><p><b>Migration:</b> +4 Encouraged Immigration, No Migration Controls; +2 No Borders; +1 Regulated Migration; −2 Quota Migration; −3 Deportation; −4 Closed Borders</p></td>
			<td>Nativist</td>
			<td>Capitalists, Entrepreneurs</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Suffragist</td>
			<td><p><b>Women's Rights:</b> +4 Women's Suffrage; +3 Gender Equality; +2 Gender Equity; −2 Propertied Women; −3 Legal Guardianship; −4 Enforced Patriarchy</p></td>
			<td></td>
			<td>Liberals, Laborists, then others</td>
			<td>Women's Movement (1865)</td>
		</tr>
		<tr class="example-row">
			<td>Temperance</td>
			<td><p><b>Drug Regulations:</b> +4 Alcohol Banned; +2 Total Prohibition; +1 Controlled Substances; −1 Traditional Substances Only; −3 Drug Legalization, Safe Injection Sites</p></td>
			<td></td>
			<td>Clergy, Moralists</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Free Church</td>
			<td><p><b>Religious Acceptance:</b> +4 Separation of Church and State; +2 Freedom of Conscience; +1 Secularism; −3 State Atheism; −4 State Religion</p></td>
			<td>Devout</td>
			<td>Clergy without a state church</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Devout</td>
			<td><p><b>Religious Acceptance:</b> +4 State Religion; +2 Freedom of Conscience; −2 Separation of Church and State; −3 Secularism; −4 State Atheism<br><b>Education System:</b> +2 Religious Schools; −1 Public Schools, Subsidized Tertiary; −2 Universal Education</p></td>
			<td>Free Church, Anti-Clerical</td>
			<td>Landowners, Ruralists, Monarchists</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Anti-Clerical</td>
			<td><p><b>Religious Acceptance:</b> +4 Secularism; +3 Separation of Church and State; −4 State Religion<br><b>Education System:</b> +2 Public Schools; +1 Subsidized Tertiary, Universal Education; −3 Religious Schools<br><b>Judicial Composition:</b> +1 Adversarial; −2 Religious Law</p></td>
			<td>Devout, Revivalist</td>
			<td>Liberals in Catholic countries</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Public Schooling</td>
			<td><p><b>Education System:</b> +4 Public Schools; +3 Universal Education; +2 Subsidized Tertiary; −1 Religious Schools; −2 Elite Schools; −4 Informal Schooling<br><b>Child Growth:</b> +2 Compulsory Primary School, Compulsory Secondary School; +1 Compulsory Tertiary Education; −2 Child Labor Allowed; −3 Child Soldiers Allowed</p></td>
			<td></td>
			<td>Liberals, Laborists, Intelligentsia</td>
			<td>Public Education (1700)</td>
		</tr>
		<tr class="example-row">
			<td>Sanitarian</td>
			<td><p><b>Healthcare:</b> +4 Universal Healthcare; +3 National Health Service; +2 Mixed-System Healthcare; −1 Charity Clinics; −2 Private Healthcare; −4 Traditional Remedies<br><b>Housing:</b> +2 Housing Projects, Social Housing; +1 Housing Assistance, State Housing; −2 No Public Housing<br><b>Land Development:</b> +2 Urban Planning; +1 Building Codes, Municipal Zoning; −2 Unregulated Development</p></td>
			<td></td>
			<td>Urbanists, Intelligentsia</td>
			<td>Sewage System (1860)</td>
		</tr>
	</table>
</div>

### Traits: Religion

The Clergy and Moralists of different faiths want different things, so both get the trait of their country's main religion:

- It is set automatically from the first entry in `pops_primary_religion_array`, and changes if that does. A group has only one at a time, on top of its other traits.
- In most religions both groups get the same trait. They still differ, because it is added to each group's own views.
- Catholic, Protestant, Sunni, Hindu and Confucian have one version for the Clergy and another for the Moralists, because there the people who ran the religion and the people who campaigned on morals were different groups. Their fit drops from about 94 to between 77 and 87, so they can still share a party.
- The views describe what each faith's leading institutions stood for around 1857, not what every believer thinks. Religious Reformer and Revivalist below cover change over time and differences inside a faith.
- All 338 countries in the 1857 setup get one. Druze, Bahai, Iranian and new religions have no trait yet, and neither do secular countries, but none of them is a main religion in 1857.

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Trait</th>
			<th>Views it adds</th>
			<th width=140px>Main religions</th>
			<th width=140px>Countries in 1857</th>
			<th>Idea behind it</th>
		</tr>
		<tr class="example-row">
			<td>Catholic (Clergy)</td>
			<td><p><b>Religious Acceptance:</b> +3 State Religion; −3 Separation of Church and State; −4 Secularism<br><b>Education System:</b> +4 Religious Schools; +1 Private Schools; −4 Public Schools<br><b>Property Law:</b> +2 Customary Tenure, Property Rights; −3 State Ownership and Leasing<br><b>Drug Regulations:</b> −3 Alcohol Banned</p></td>
			<td>Catholic, Cruzoob</td>
			<td>48</td>
			<td>The Church as an institution: its schools and land against the state, and wine is no sin</td>
		</tr>
		<tr class="example-row">
			<td>Catholic (Moralists)</td>
			<td><p><b>Education System:</b> +2 Religious Schools; −1 Public Schools<br><b>Worker Protections:</b> +3 Workplace Safety Standards; +2 Workers' Compensation; −3 No Worker Protections<br><b>Labor Associations:</b> +4 Guild System; +1 Right To Associate; −2 Factory Councils<br><b>Work Hours:</b> +3 Weekly Rest Day<br><b>Slavery:</b> +2 Gradual Emancipation; +1 Slavery Banned; −1 Colonial Slavery; −3 Slave Trade<br><b>Drug Regulations:</b> −2 Alcohol Banned</p></td>
			<td>Catholic, Cruzoob</td>
			<td>48</td>
			<td>Lay Catholic social movements: guilds, safer work and a day of rest. Rome condemned the slave trade in 1839</td>
		</tr>
		<tr class="example-row">
			<td>Orthodox</td>
			<td><p><b>Governance Principles:</b> +3 Monarchy; −1 Theocracy; −2 Republic<br><b>Distribution of Power:</b> +2 Autocracy<br><b>Religious Acceptance:</b> +4 State Religion; −1 Freedom of Conscience; −3 Separation of Church and State<br><b>Citizenship:</b> +2 National Supremacy; −1 Cosmopolitanism<br><b>Diplomacy:</b> +3 Ideological Interventionism</p></td>
			<td>Orthodox, Copt</td>
			<td>10</td>
			<td>A national church tied to its crown, which protects fellow believers abroad</td>
		</tr>
		<tr class="example-row">
			<td>Protestant (Clergy)</td>
			<td><p><b>Religious Acceptance:</b> +3 State Religion; −2 Separation of Church and State<br><b>Governance Principles:</b> +2 Monarchy; −2 Theocracy<br><b>Education System:</b> +2 Religious Schools; +1 Public Schools<br><b>Child Growth:</b> +3 Compulsory Primary School<br><b>Work Hours:</b> +2 Weekly Rest Day</p></td>
			<td>Protestant, Anglican and every other Christian religion</td>
			<td>55</td>
			<td>Established churches, tied to the crown. Everyone should read scripture</td>
		</tr>
		<tr class="example-row">
			<td>Protestant (Moralists)</td>
			<td><p><b>Religious Acceptance:</b> +4 Freedom of Conscience; +1 Separation of Church and State; −3 State Religion<br><b>Drug Regulations:</b> +4 Alcohol Banned<br><b>Slavery:</b> +4 Slavery Banned; +1 Gradual Emancipation; −2 Legacy Slavery; −3 Slave Trade<br><b>Child Growth:</b> +3 Compulsory Primary School; −2 Child Labor Allowed<br><b>Work Hours:</b> +4 Weekly Rest Day</p></td>
			<td>Protestant, Anglican and every other Christian religion</td>
			<td>55</td>
			<td>Evangelicals and dissenters: free conscience, temperance and abolition</td>
		</tr>
		<tr class="example-row">
			<td>Sunni (Clergy)</td>
			<td><p><b>Judicial Composition:</b> +4 Religious Law; +2 Customary; −2 Adversarial<br><b>Education System:</b> +3 Religious Schools; −2 Public Schools<br><b>Property Law:</b> +3 Customary Tenure; −2 State Ownership and Leasing<br><b>Distribution of Power:</b> +2 Autocracy<br><b>Drug Regulations:</b> +2 Alcohol Banned</p></td>
			<td>Sunni, Ibadi, Ahmadiyya</td>
			<td>81</td>
			<td>Court scholars and Sufi orders: religious courts beside local custom, endowed land, and schools of their own</td>
		</tr>
		<tr class="example-row">
			<td>Sunni (Moralists)</td>
			<td><p><b>Judicial Composition:</b> +4 Religious Law; −2 Adversarial; −3 Customary<br><b>Financial Regulations:</b> +4 Usury Laws; −2 No Financial Regulations<br><b>Asset Taxation:</b> +3 Yield Tithe; +1 Wealth Tax<br><b>Drug Regulations:</b> +4 Alcohol Banned; +2 Total Prohibition; −3 Drug Legalization<br><b>Foreign Direct Investment:</b> +1 Foreign Investment Banned; −3 Foreign Concessions</p></td>
			<td>Sunni, Ibadi, Ahmadiyya</td>
			<td>81</td>
			<td>Purist reformers: scripture over custom, no interest, no alcohol, and no foreign concessions</td>
		</tr>
		<tr class="example-row">
			<td>Shia</td>
			<td><p><b>Governance Principles:</b> +2 Theocracy; −1 Monarchy<br><b>Distribution of Power:</b> +2 Oligarchy; −2 Autocracy<br><b>Judicial Composition:</b> +4 Religious Law; −2 Adversarial<br><b>Financial Regulations:</b> +3 Usury Laws; −1 No Financial Regulations<br><b>Drug Regulations:</b> +4 Alcohol Banned; +1 Total Prohibition; −3 Drug Legalization<br><b>Foreign Direct Investment:</b> +2 Foreign Investment Banned; −1 FDI Encouraged; −4 Foreign Concessions</p></td>
			<td>Shiite</td>
			<td>2</td>
			<td>As Sunni, but with senior clergy who are independent of the crown and oppose foreign concessions</td>
		</tr>
		<tr class="example-row">
			<td>Hindu (Clergy)</td>
			<td><p><b>Religious Acceptance:</b> +2 Freedom of Conscience<br><b>Social Mobility:</b> +4 Caste System; −2 Meritocracy; −3 Affirmative Action<br><b>Judicial Composition:</b> +4 Customary; −1 Adversarial<br><b>Education System:</b> +3 Informal Schooling; −2 Public Schools<br><b>Healthcare:</b> +3 Traditional Remedies</p></td>
			<td>Hindu, Bhakti, Ayyavazhi, Jain</td>
			<td>13</td>
			<td>Brahmin priests: caste, community law and traditional teaching</td>
		</tr>
		<tr class="example-row">
			<td>Hindu (Moralists)</td>
			<td><p><b>Religious Acceptance:</b> +3 Freedom of Conscience; −1 State Religion<br><b>Social Mobility:</b> +2 Meritocracy; −2 Caste System<br><b>Judicial Composition:</b> +2 Customary<br><b>Education System:</b> +2 Public Schools; +1 Private Schools<br><b>Women's Rights:</b> +2 Propertied Women; +1 Women in the Workplace; −3 Enforced Patriarchy<br><b>Drug Regulations:</b> +2 Alcohol Banned<br><b>Healthcare:</b> +2 Traditional Remedies</p></td>
			<td>Hindu, Bhakti, Ayyavazhi, Jain</td>
			<td>13</td>
			<td>Reform societies such as the Brahmo and Arya Samaj: against caste, for schooling, women and temperance</td>
		</tr>
		<tr class="example-row">
			<td>Buddhist</td>
			<td><p><b>Governance Principles:</b> +2 Monarchy<br><b>Diplomacy:</b> +4 Pacifism; +1 Armed Neutrality; −2 Jingoism; −3 Ultramilitarism<br><b>Criminal Justice:</b> +4 Criminal Rehabilitation; +2 Penal Correction; −4 Severe Punishments<br><b>Education System:</b> +3 Informal Schooling<br><b>Environmental Protection:</b> +2 Nature Conservation; +1 Forest Protection</p></td>
			<td>All six Buddhist religions</td>
			<td>10</td>
			<td>Temple schools, nonviolence, and a king who protects the monks</td>
		</tr>
		<tr class="example-row">
			<td>Confucian (Clergy)</td>
			<td><p><b>Religious Acceptance:</b> +3 Freedom of Conscience; −2 Secularism<br><b>Education System:</b> +3 Informal Schooling<br><b>Healthcare:</b> +4 Traditional Remedies<br><b>Property Law:</b> +2 Customary Tenure; −2 State Ownership and Leasing<br><b>Governance Principles:</b> +2 Monarchy; −1 Theocracy</p></td>
			<td>Confucian, Taoist, Shen</td>
			<td>7</td>
			<td>Temple priests and Taoist masters: healing, village teaching, and room for every rite</td>
		</tr>
		<tr class="example-row">
			<td>Confucian (Moralists)</td>
			<td><p><b>Governance Principles:</b> +3 Monarchy; −4 Theocracy<br><b>Bureaucracy:</b> +4 Examinations; −1 Hereditary; −3 Venal Offices<br><b>Education System:</b> +3 Elite Schools; −3 Religious Schools<br><b>Social Mobility:</b> +3 Meritocracy; −2 Caste System<br><b>Judicial Composition:</b> +2 Inquisitive; −4 Religious Law<br><b>Drug Regulations:</b> +3 Total Prohibition; −3 Drug Legalization</p></td>
			<td>Confucian, Taoist, Shen</td>
			<td>7</td>
			<td>The scholar-gentry: examinations, merit, a moral ruler, and a ban on opium</td>
		</tr>
		<tr class="example-row">
			<td>Shinto</td>
			<td><p><b>Governance Principles:</b> +4 Monarchy; −2 Theocracy; −4 Republic<br><b>Religious Acceptance:</b> +3 State Religion; −2 Separation of Church and State<br><b>Citizenship:</b> +3 National Supremacy; −2 Multiculturalism<br><b>Judicial Composition:</b> +2 Customary; −3 Religious Law</p></td>
			<td>Shinto</td>
			<td>10</td>
			<td>Rites centred on the emperor and the nation</td>
		</tr>
		<tr class="example-row">
			<td>Ancestral</td>
			<td><p><b>Governance Principles:</b> +4 Chiefdom; −3 Theocracy<br><b>Judicial Composition:</b> +4 Customary; +2 Restorative; −3 Religious Law<br><b>Education System:</b> +4 Informal Schooling; −3 Religious Schools<br><b>Property Law:</b> +3 Customary Tenure; −2 Property Rights, State Ownership and Leasing<br><b>Healthcare:</b> +4 Traditional Remedies</p></td>
			<td>Animist, Shamanist, Tengri, Ukonusko and other pagan religions</td>
			<td>101</td>
			<td>Custom, elders, healers and shared land</td>
		</tr>
		<tr class="example-row">
			<td>Sikh</td>
			<td><p><b>Religious Acceptance:</b> +3 Freedom of Conscience; −1 State Religion<br><b>Social Mobility:</b> +2 Meritocracy; −4 Caste System<br><b>Diplomacy:</b> +3 Just War Doctrine; −2 Pacifism<br><b>Weapon Ownership:</b> +4 Mandatory Ownership; +1 Unregulated Firearms; −2 Gun Control; −3 Military and Security Only<br><b>Welfare:</b> +2 Charity Only<br><b>Drug Regulations:</b> +3 Total Prohibition; +1 Alcohol Banned</p></td>
			<td>Sikh</td>
			<td>1</td>
			<td>All are equal before God, so no caste. A just war is a duty, believers go armed, and temples feed everyone</td>
		</tr>
		<tr class="example-row">
			<td>Jewish</td>
			<td><p><b>Religious Acceptance:</b> +3 Freedom of Conscience; −1 State Religion<br><b>Work Hours:</b> +4 Weekly Rest Day<br><b>Education System:</b> +2 Religious Schools<br><b>Child Growth:</b> +3 Compulsory Primary School<br><b>Welfare:</b> +2 Safety Net</p></td>
			<td>Jewish</td>
			<td>0</td>
			<td>The Sabbath, schooling for all children, and community welfare. For countries that appear later</td>
		</tr>
	</table>
</div>

These two can be gained by the Clergy or Moralists of any faith, through events, techs and leaders:

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Trait</th>
			<th>Views it adds</th>
			<th width=140px>Opposite</th>
			<th>Examples</th>
			<th>From</th>
		</tr>
		<tr class="example-row">
			<td>Religious Reformer</td>
			<td><p><b>Social Mobility:</b> +3 Meritocracy; −3 Caste System, Serfdom<br><b>Worker Protections:</b> +3 Workplace Safety Standards; +1 Minimum Wage; −3 No Worker Protections<br><b>Education System:</b> +2 Public Schools<br><b>Welfare:</b> +4 Safety Net; +1 Income Security; −2 Charity Only<br><b>Judicial Composition:</b> −3 Religious Law<br><b>Women's Rights:</b> +3 Women in the Workplace, Women's Suffrage; −2 Legal Guardianship; −4 Enforced Patriarchy</p></td>
			<td>Revivalist</td>
			<td>Social Gospel, Catholic social teaching, Islamic modernism, the Brahmo and Arya Samaj</td>
			<td>Mass Politics (1870)</td>
		</tr>
		<tr class="example-row">
			<td>Revivalist</td>
			<td><p><b>Religious Acceptance:</b> +4 State Religion; −2 Freedom of Conscience; −3 Secularism<br><b>Education System:</b> +2 Religious Schools; −2 Public Schools<br><b>Judicial Composition:</b> +3 Religious Law; −2 Adversarial<br><b>Speech:</b> +3 Censorship; −3 Protected Speech<br><b>Women's Rights:</b> +4 Enforced Patriarchy; −2 Women's Suffrage; −3 Gender Equality, Gender Equity<br><b>Drug Regulations:</b> +2 Total Prohibition, Alcohol Banned</p></td>
			<td>Religious Reformer, Anti-Clerical</td>
			<td>Wahhabism, ultramontane Catholicism, Christian fundamentalism, Hindu nationalism</td>
			<td>Start</td>
		</tr>
	</table>
</div>

- The Protestant Clergy favours a state church, so it needs Free Church in countries without one, as in the United States.
- Protestant Moralists oppose slavery, but many Southern churches defended it. The Confederacy's Moralists therefore start with Slaver, which outweighs it.

### Traits: Government

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Trait</th>
			<th>Views it adds</th>
			<th width=140px>Opposite</th>
			<th>Groups that often have it</th>
			<th>From</th>
		</tr>
		<tr class="example-row">
			<td>Royalist</td>
			<td><p><b>Governance Principles:</b> +4 Monarchy; +2 Social Monarchy; −2 Chiefdom, Theocracy, Corporate State, Stratocracy; −3 AI Governance; −4 Republic, Council Republic</p></td>
			<td>Republican</td>
			<td>Groups loyal to a popular crown</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Republican</td>
			<td><p><b>Governance Principles:</b> +4 Republic; −1 AI Governance; −2 Chiefdom, Corporate State; −3 Social Monarchy, Stratocracy; −4 Monarchy, Theocracy</p></td>
			<td>Royalist</td>
			<td>Groups loyal to a republic</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Constitutionalist</td>
			<td><p><b>Role of the Legislature:</b> +4 Separation of Powers, Parliamentary Government; +2 Rationalized Parliament, Directoral Government; −2 Consultative Assembly; −4 Executive Legislation, Party-State Assembly<br><b>Election Cycles:</b> +2 Term and Snap Elections, Term Elections; −2 No Elections</p></td>
			<td>Absolutist</td>
			<td>Landowners and Conservatives in parliamentary countries</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Absolutist</td>
			<td><p><b>Role of the Legislature:</b> +4 Executive Legislation; +2 Consultative Assembly; +1 Crown in Council; −1 Rationalized Parliament; −2 Party-State Assembly; −3 Separation of Powers; −4 Parliamentary Government, Directoral Government<br><b>Election Cycles:</b> +2 No Elections; +1 Snap Elections; −1 Term and Snap Elections; −2 Term Elections</p></td>
			<td>Constitutionalist</td>
			<td>Groups loyal to a strong ruler</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Democratic</td>
			<td><p><b>Distribution of Power:</b> +4 Universal Suffrage; +3 Direct Democracy; −2 Technocracy, Wealth Voting; −3 Oligarchy, Landed Voting; −4 Single-Party State, Autocracy<br><b>Political Parties:</b> +2 Secret Ballots, Non-Partisan Commissions; −1 Patronage Politics; −2 Only Underground, Harassment</p></td>
			<td></td>
			<td>Liberals, later Conservatives</td>
			<td>Mass Politics (1870)</td>
		</tr>
		<tr class="example-row">
			<td>Federalist</td>
			<td><p><b>Centralization:</b> +4 Confederation; +3 Fragmented; +2 Decentralized; −4 Centralized<br><b>Policing:</b> +2 Local Police Force; +1 Communal Policing; −1 Dedicated Police Force; −2 Paramilitary Police</p></td>
			<td>Centralist</td>
			<td>Landowners with regional power</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Centralist</td>
			<td><p><b>Centralization:</b> +4 Centralized; +2 Devolved; −2 Confederation; −4 Decentralized, Fragmented<br><b>Policing:</b> +2 Dedicated Police Force; +1 Paramilitary Police; −1 Communal Policing, Local Police Force, Private Police</p></td>
			<td>Federalist</td>
			<td>Liberals and Patriots building a nation</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Good Government</td>
			<td><p><b>Bureaucracy:</b> +4 Examinations; +3 Managerial; +2 Appointments; −2 Patronage; −3 Venal Offices; −4 Hereditary<br><b>Anti-Corruption:</b> +3 Anti-Corruption Agency; +2 Independent Inquiries; −4 Gifts and Graft</p></td>
			<td>Machine Politics</td>
			<td>Bureaucrats, Intelligentsia</td>
			<td>Modern Meritocracy (1875)</td>
		</tr>
		<tr class="example-row">
			<td>Machine Politics</td>
			<td><p><b>Bureaucracy:</b> +4 Patronage; +3 Venal Offices; −1 Hereditary; −3 Managerial; −4 Examinations<br><b>Anti-Corruption:</b> +4 Gifts and Graft; +1 Bribery Laws; −2 Independent Inquiries; −4 Anti-Corruption Agency<br><b>Political Parties:</b> +2 Patronage Politics; +1 Non-Secret Ballots; −1 Secret Ballots; −2 Non-Partisan Commissions</p></td>
			<td>Good Government</td>
			<td>Groups living off patronage</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Law and Order</td>
			<td><p><b>Policing:</b> +4 Dedicated Police Force; +2 Paramilitary Police; −3 Communal Policing<br><b>Internal Security:</b> +3 National Guard; +2 Domestic Intelligence; −1 Police State; −2 Guaranteed Liberties; −3 No Home Affairs<br><b>Criminal Justice:</b> +4 Severe Punishments; +2 Penal Labor; +1 Penitentiary System; −2 Penal Correction; −4 Criminal Rehabilitation</p></td>
			<td>Civil Libertarian</td>
			<td>Conservatives, Entrepreneurs</td>
			<td>Professional Law Enforcement (1820)</td>
		</tr>
		<tr class="example-row">
			<td>Civil Libertarian</td>
			<td><p><b>Internal Security:</b> +4 Guaranteed Liberties; −2 Domestic Intelligence; −4 Secret Police, Police State<br><b>Speech:</b> +4 Protected Speech; +2 Right of Assembly; −2 Censorship; −4 Outlawed Dissent<br><b>Criminal Justice:</b> +2 Penal Correction, Criminal Rehabilitation; +1 Penitentiary System; −1 Penal Labor, Severe Punishments; −3 Arbitrary Justice; −4 Political Incarceration</p></td>
			<td>Law and Order</td>
			<td>Liberals, Landowners who fear the state</td>
			<td>Liberalism (1750)</td>
		</tr>
	</table>
</div>

### Traits: Economy

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Trait</th>
			<th>Views it adds</th>
			<th width=140px>Opposite</th>
			<th>Groups that often have it</th>
			<th>From</th>
		</tr>
		<tr class="example-row">
			<td>Free Trade</td>
			<td><p><b>Trade:</b> +4 Free Trade; +2 Export Oriented; −2 Mercantilism; −3 Protectionism; −4 Autarky, State Controlled Trade</p></td>
			<td>Protectionist</td>
			<td>Exporting Landowners, Laborists</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Protectionist</td>
			<td><p><b>Trade:</b> +4 Protectionism; +2 Mercantilism; +1 State Controlled Trade, Strategic Controls; −1 Export Oriented; −4 Free Trade</p></td>
			<td>Free Trade</td>
			<td>Capitalists in young industries</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Laissez-Faire</td>
			<td><p><b>Economic System:</b> +4 Free Market Capitalism; −2 Customary Economy, State Guided Capitalism; −4 Market Socialism, Command Economy<br><b>Corporate Affairs:</b> +3 Non-Interference; −1 Royal Monopolies, Consumer Protection; −2 Stakeholder Corporations; −3 State Enterprises Only<br><b>Taxation Level:</b> +2 Low Taxation; +1 Minimal Taxation; −1 High Taxation; −2 Extreme Taxation<br><b>Economic Development:</b> +4 Laissez-Faire; −2 Industrial Promotion; −4 Developmental State</p></td>
			<td>Interventionist</td>
			<td>Conservatives</td>
			<td>Classical Economics (1750), again with Neoliberalism (1980)</td>
		</tr>
		<tr class="example-row">
			<td>Interventionist</td>
			<td><p><b>Economic System:</b> +4 State Guided Capitalism; +2 Market Socialism; −1 Customary Economy, Extraction Economy; −2 Rentier Economy; −3 Free Market Capitalism<br><b>Corporate Affairs:</b> +2 Anti-Trust Regulation, Consumer Protection; −2 Industry Titans, Non-Interference<br><b>Fiscal Management:</b> +3 Expansionary; +2 Steady Deficit; −1 Debt Reduction; −3 Austerity<br><b>Economic Development:</b> +3 Developmental State; +2 Infrastructure First, Industrial Promotion; −4 Laissez-Faire</p></td>
			<td>Laissez-Faire</td>
			<td>Liberals, Conservatives</td>
			<td>Keynesian Economics (1940)</td>
		</tr>
		<tr class="example-row">
			<td>Hard Money</td>
			<td><p><b>Monetary System:</b> +4 Single Commodity Standard; +2 Dual Commodity Standard; +1 Pegged Currency; −2 Mixed Standard; −3 No Standard; −4 Fiat Standard</p></td>
			<td>Easy Money</td>
			<td>Capitalists</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Easy Money</td>
			<td><p><b>Monetary System:</b> +4 Dual Commodity Standard; +2 Mixed Standard, Fiat Standard; −2 Pegged Currency; −4 Single Commodity Standard</p></td>
			<td>Hard Money</td>
			<td>Agrarians, Ruralists</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Land Reformer</td>
			<td><p><b>Social Mobility:</b> +2 Stratified Society; −2 Caste System, Estate Society; −4 Serfdom<br><b>Property Law:</b> +3 Property Rights; +2 Cooperative Ownership; −1 Customary Tenure; −3 Arbitrary Enforcement<br><b>Asset Taxation:</b> +3 Wealth Tax; +2 Property Valuation; +1 Land Assessment; −2 Yield Tithe; −3 No Asset Taxation</p></td>
			<td></td>
			<td>Agrarians, Ruralists, Liberals in landlord countries</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Factory Reformer</td>
			<td><p><b>Work Hours:</b> +4 Work Week Limitations; +2 Weekly Rest Day, Right To Rest; +1 Parental Leave; −1 Voluntary Work; −4 No Work Time Limit<br><b>Child Growth:</b> +3 Restricted Child Labor; +2 Compulsory Primary School; +1 Compulsory Secondary School; −3 Child Labor Allowed; −4 Child Soldiers Allowed<br><b>Worker Protections:</b> +3 Workplace Safety Standards; +2 Workers' Compensation; +1 Minimum Wage; −4 No Worker Protections</p></td>
			<td></td>
			<td>Clergy, Conservatives, Moralists</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Paternalist</td>
			<td><p><b>Welfare:</b> +4 Safety Net; +3 Income Security; −2 Charity Only, Universal Basic Income<br><b>Pensions:</b> +3 Old-Age Pensions; +2 Public Servant Pensions, Disability Pensions; +1 Military Pensions; −3 No Pensions<br><b>Worker Protections:</b> +2 Workplace Safety Standards, Workers' Compensation; −2 No Worker Protections<br><b>Sociopolitical Policy:</b> +4 Paternalist; −2 Night-Watchman State</p></td>
			<td></td>
			<td>Conservatives, Monarchists</td>
			<td>Social Insurance (1880)</td>
		</tr>
		<tr class="example-row">
			<td>Syndicalist</td>
			<td><p><b>Labor Associations:</b> +4 Factory Councils; +3 Union Protections; +2 Right To Associate; −1 Guild System; −3 Corporatized Unions; −4 Combination Acts, Anti-Strike Laws<br><b>Property Law:</b> +3 Cooperative Ownership; −1 Arbitrary Enforcement, Intellectual Property Protections; −2 State Ownership and Leasing; −3 Property Rights</p></td>
			<td></td>
			<td>Laborists, Anarchists</td>
			<td>Syndicalism (1890)</td>
		</tr>
		<tr class="example-row">
			<td>Green</td>
			<td><p><b>Environmental Protection:</b> +4 Net Zero; +3 Emission Controls; +2 Nature Conservation, Pollution Controls; −4 No Environmental Laws</p></td>
			<td>Extraction Lobby</td>
			<td>Urbanists, Liberals</td>
			<td>Environmentalism (1970)</td>
		</tr>
	</table>
</div>

### Traits: War and empire

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Trait</th>
			<th>Views it adds</th>
			<th width=140px>Opposite</th>
			<th>Groups that often have it</th>
			<th>From</th>
		</tr>
		<tr class="example-row">
			<td>Nationalist</td>
			<td><p><b>Citizenship:</b> +4 National Supremacy; +2 Ethnostate, Cultural Exclusion; −1 Subjecthood; −2 Cosmopolitanism; −4 Multiculturalism<br><b>Centralization:</b> +2 Centralized; +1 Devolved; −1 Confederation; −2 Decentralized, Fragmented<br><b>Diplomacy:</b> +2 Jingoism; +1 Flexible Policy; −1 Collective Security; −2 Pacifism</p></td>
			<td>Internationalist</td>
			<td>Liberals in divided nations</td>
			<td>National Sovereignty (1840)</td>
		</tr>
		<tr class="example-row">
			<td>Internationalist</td>
			<td><p><b>Citizenship:</b> +4 Cosmopolitanism; +3 Multiculturalism; −1 Cultural Exclusion; −2 Subjecthood, Racial Segregation; −3 National Supremacy; −4 Ethnostate<br><b>Diplomacy:</b> +4 Collective Security; +1 Just War Doctrine, Pacifism; −2 Armed Neutrality; −3 Ultramilitarism; −4 Jingoism<br><b>Migration:</b> +2 Encouraged Immigration; +1 No Borders, No Migration Controls, Regulated Migration; −1 Quota Migration, Deportation; −2 Closed Borders</p></td>
			<td>Nationalist</td>
			<td>Laborists, socialists, later Liberals</td>
			<td>The Labor Movement (1850)</td>
		</tr>
		<tr class="example-row">
			<td>Militarist</td>
			<td><p><b>Diplomacy:</b> +4 Jingoism; +2 Ultramilitarism, Ideological Interventionism; −1 Just War Doctrine; −2 Collective Security; −4 Pacifism<br><b>Conscription Model:</b> +2 Service by Requirement; +1 Scraping the Barrel; −2 No Conscription<br><b>Military Readiness:</b> +4 Rearmament; +3 Total War; +1 Armed Peace; −2 Peacetime; −4 Demobilised</p></td>
			<td>Pacifist</td>
			<td>Conservatives, Monarchists</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Pacifist</td>
			<td><p><b>Diplomacy:</b> +4 Pacifism; +2 Collective Security, Armed Neutrality; +1 Just War Doctrine; −2 Ideological Interventionism; −4 Ultramilitarism, Jingoism<br><b>Conscription Model:</b> +2 No Conscription; −1 Inherited Service, Service by Requirement; −2 Impressment, Scraping the Barrel<br><b>Military Readiness:</b> +4 Demobilised; +2 Peacetime; −1 Armed Peace; −3 Rearmament; −4 Total War</p></td>
			<td>Militarist</td>
			<td>Laborists, Clergy</td>
			<td>Geneva Convention (1865)</td>
		</tr>
		<tr class="example-row">
			<td>Colonialist</td>
			<td><p><b>Colonization:</b> +4 Colonial Resettlement; +3 Indirect Colonization, Colonial Exploitation; +2 Frontier Colonization, Neo-Imperialism; −4 No Colonial Affairs, Decolonization</p></td>
			<td>Anti-Colonialist</td>
			<td>Capitalists, Navy, Clergy</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Anti-Colonialist</td>
			<td><p><b>Colonization:</b> +4 Decolonization; +3 No Colonial Affairs; +2 Nation Building; −2 Indirect Colonization; −3 Neo-Imperialism; −4 Colonial Resettlement, Colonial Exploitation</p></td>
			<td>Colonialist</td>
			<td>Liberals, socialists</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Blue Water</td>
			<td><p><b>Navy Model:</b> +4 Capital Fleet; +2 Raiding Fleet; +1 Diplomatic Fleet; −1 Merchant Fleet; −3 Coastal Defense; −4 No Permanent Navy</p></td>
			<td>Land Power</td>
			<td>Navy</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Land Power</td>
			<td><p><b>Navy Model:</b> +4 Coastal Defense; +1 Merchant Fleet, No Permanent Navy; −2 Raiding Fleet; −4 Capital Fleet<br><b>Army Model:</b> +3 Professional Army; −1 National Militia; −2 Tribal Levies, Feudal Levies; −3 Abolished Army</p></td>
			<td>Blue Water</td>
			<td>Army</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Citizen Militia</td>
			<td><p><b>Army Model:</b> +4 National Militia; −3 Professional Army; −4 Private Military<br><b>Weapon Ownership:</b> +4 Mandatory Ownership; +2 Unregulated Firearms; +1 Gun Handouts; −3 Gun Control; −4 Military and Security Only</p></td>
			<td></td>
			<td>Ruralists, Patriots</td>
			<td>Start</td>
		</tr>
	</table>
</div>

### Traits: Industry lobbies

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Trait</th>
			<th>Views it adds</th>
			<th width=140px>Opposite</th>
			<th width=140px>Groups that often have it</th>
			<th>From</th>
		</tr>
		<tr class="example-row">
			<td>Farm Lobby</td>
			<td><p><b>Industrial Policy:</b> +4 Agriculture Focus</p></td>
			<td></td>
			<td>Landowners, Ruralists</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Extraction Lobby</td>
			<td><p><b>Industrial Policy:</b> +4 Extraction Focus<br><b>Environmental Protection:</b> +3 No Environmental Laws; +1 Forest Protection; −1 Nature Conservation; −2 Pollution Controls; −3 Emission Controls; −4 Net Zero, Industry Bans</p></td>
			<td>Green</td>
			<td>Owners and workers of mines</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Light Industry Lobby</td>
			<td><p><b>Industrial Policy:</b> +4 Light Industry Focus</p></td>
			<td></td>
			<td>Entrepreneurs</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Heavy Industry Lobby</td>
			<td><p><b>Industrial Policy:</b> +4 Heavy Industry Focus</p></td>
			<td></td>
			<td>Capitalists, Laborists</td>
			<td>Start</td>
		</tr>
		<tr class="example-row">
			<td>Services Lobby</td>
			<td><p><b>Industrial Policy:</b> +4 Services Focus</p></td>
			<td></td>
			<td>Urbanists</td>
			<td>Corporate Services (1950)</td>
		</tr>
	</table>
</div>

### Notes on the list

The seven categories still without a trait are Officer Composition, Personal Taxation, Financial System, Regulatory Structure, Research System, Insolvency Law and Commodity Regulations.

The old view traits acted on the axes. Nationalist, Internationalist, Federalist, Centralist, Interventionist, Laissez-Faire, Militarist and Pacifist are now normal traits that cover several categories.

## Appendix C: Decision log

<div>
	<table >
		<tr class="example-header">
			<th width=140px>Date</th>
			<th>Decision</th>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>The new system stays separate from the old one, with its country setup in <code>_eoanbr_history_1857.txt</code></p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Institutional and ideological groups share one pool of people</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Political Rigidity decides whether people and power gather in institutional or ideological groups</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Seats and strength are separate. Seats are set at elections, strength changes monthly</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Government type comes from three laws, with no separate value</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Laws are scored on axes, and interest traits cover the exceptions (replaced: groups have views on specific laws)</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Interest groups also have a willingness to work with the player beyond their views</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Executive orders cost legitimacy, approval and amenability</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Policies are the four budget doctrines</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>The player is the soul of the state, needs a sponsor in the coalition, and carries on after losing an election</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Tribes and very small countries have two to four groups and no debates (replaced: they use all three stages)</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>A law takes 18 months by default (replaced: 12 months)</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Approval is of the government, amenability is to the player, and they stay separate</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Consciousness is kept per pop class. Attraction is worked out monthly and not saved</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Particularist groups join the two normal types and appear only in the right context</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Laws pass through three stages of 12, 3 and 3 months (replaced: 4 months each), each decided by seats or by the head of state's strength</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>In an autocracy the head of state is the sponsor, and laws take as long as anywhere else</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Deals can offer a promised law, a cabinet post, money or a policy change. Breaking one costs amenability and approval</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>The deciders for all eight legislature laws are set. No veto override in the first version</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Negotiation Power (was Debate Leverage) moves a group one level. Its cost depends on strength and distance, scaled by Negotiation Efficiency</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>The conditions for the six contextual groups are set</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Tribes use all three stages</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Each stage takes 4 months, 12 in all. This replaces the 18 months above. No second law slot (replaced: 2 months each, and two slots)</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Negotiating always costs something: pay Negotiation Power, then choose money, a promised law, a policy or post, or never mind for half back</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>The head of state belongs to one interest group and can be negotiated with</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>A law survives one setback. The player chooses to cancel or continue</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Legitimacy, rigidity and cohesion each have one job in passing laws</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>A group is in one party at a time. It joins at 60 fit and leaves below 45, adjusted by party type</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>The player is alerted three months before groups change parties</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>A group without a party founds one with 15% of all strength, or together with another group without a party</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Parties pull their groups 25%, 50% or 75% toward the party line</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>The player chooses the government. Its share of the seats above or below 55% gives (10 at most) or costs legitimacy</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Governments have no time limit. Below 20 cohesion the worst-fitting partner leaves, which can trigger a snap election</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>The eight axes are the baseline, and Equality means rank, not money (replaced: no axes)</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Groups have the same base values in every country. Traits, leaders and events change them, and techs and events add traits over time</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Traits either act on specific laws or shift views on an axis (replaced: all act on laws). No limit per group, but used sparingly</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Traits come from the 1857 setup, techs, events and leaders. A leader's trait leaves with them</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>The first list has 31 issue traits and 10 view traits. An issue trait always beats a group's general views on its own subject (replaced: one kind of trait, worth 30 a point)</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Political Legitimacy protects the form of government: positions on a new Governance Principles law drop by 1.2 × legitimacy</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>In a monarchy with Separation of Powers, the monarch's party leads</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Militant groups outside the government form a movement with one demand. The player can concede, negotiate, repress or ignore it, or back it at a heavy cost</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>At full pressure a movement ends in unrest, a civil war or a coup, depending on its strength and the Army. Civil wars should be rare</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>If a revolution wins, the player carries on as the new government. In a civil war the player chooses a side</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Revolutions count popularity as well as strength. Losing a civil war is a normal HOI4 defeat</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>All remaining proposals are signed off, including the law scores as a baseline (replaced: no axes) and the changes to the default parties</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Every interest group is unlocked by a Socio-Economics or Humanities tech, except Tribalists. Urbanists and Ruralists are unlocked together</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>HOI4's own ideologies are ignored until build step 2</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Every election term is 4 years for playtesting, which fits four laws (replaced: seven, plus two from the government)</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>A snap election is held three months after it is called and restarts the term</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>At most three coalitions are offered, and none under 20 cohesion unless it is the only one</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Minority governments are allowed. Countries without elections use the same coalition rules</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>The coalition can start a law without the player if at least 60% of seats (replaced: 67%), and the head of state where they have a say, support it</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Government laws start at most every 2 years, with 3 months' warning, and the one with the most seats behind it goes first</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>The player can't cancel a government law, but can negotiate groups down, and can cancel it after a setback</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Laws take 6 months, 2 per stage, and up to 25% longer at full rigidity</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>The player and the government have separate law slots. They can't both work on the same law category</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>No more political axes. Interest groups have views from −2 to +2 (replaced: −4 to +4) on specific laws, as in Victoria 3, and don't care about every category</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Traits add views from −2 to +2 (replaced: −4 to +4), worth 30 a point, and can cover laws a group had no view on</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Approval starts lower and follows what each group thinks of the current laws</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>The first version of the group views and the new traits is accepted for now, with another pass later</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Full rigidity makes a law take 25% longer: 7½ months instead of 6</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>The three-month warning of a government law reserves its category</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>Traits run from −4 to +4, so they have the last word on their main subject</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>A law the government starts needs 67% of all seats instead of 60%</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>A law the government starts is never dropped automatically during the three-month warning</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-27</td>
			<td><p>The approval and fit formulas based on views are agreed</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-28</td>
			<td><p>Two parties need a fit of 60 to share a government, instead of 55</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-28</td>
			<td><p>Only Underground still bans parties with a fit under 55, not 60, which leaves a small legal opposition</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>Groups' own views use the same scale as traits, −4 to +4, instead of −2 to +2. The new columns start empty</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>Every group in a party needs a fit of 60 with every other group in it</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>Parties are compared by their groups' views averaged by strength, and partners are measured against the whole leading party, not its root group</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>Independent groups can join a government with less leverage, set by the Political Parties and Distribution of Power laws</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>Marginalized depends on the country's politics and is set by setup or events (replaced: under 5% of the seats). Marginalized groups only form parties with each other and can't join the ruling coalition</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>If a root group has under 15% of its party's strength, the strongest group leads the party from the next election. Never without elections</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>Past dealings don't affect who forms a government in the first version</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>A partner needs a fit of 55 with the leading party by default (replaced: 60). Groups in the same party still need 60 with each other</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>Groups in a Big Tent party only need 45 with each other</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>The player is offered the three coalitions with the highest base cohesion</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>The Political Parties law decides who can be marginalized and what it costs them, such as treasury growth and strength</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>Marginalized parties' seats count in votes, except under Only Underground</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>The leverage numbers of independent groups are accepted as a starting point</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>The table of who can be marginalized under each Political Parties law, and its penalties, is accepted as a starting point</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>Base cohesion is (average fit − 45) × 2 (replaced: − 50), so two partners at a fit of 55 start at 20</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>A group leaves its party below a fit of 45. One pair falling below 60 doesn't split a party</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>A root group leads its party again from the next election after it is back at 15%</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>A group that is marked as marginalized leaves a normal party at once. The head of state's own group is never marginalized</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>Coalitions with partners they don't need are never offered. The AI takes the one with the highest base cohesion</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>The Clergy and Moralists get a trait from their country's main religion, set automatically</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>Catholic, Protestant, Sunni, Hindu and Confucian have separate versions for the Clergy and the Moralists. The other seven religions share one</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>Any faith's Clergy or Moralists can gain Religious Reformer or Revivalist, which are opposites</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>Every country that starts as a monarchy or theocracy has Divine Right. 24 were missing it, and Sulawesi becomes a monarchy</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>The views of every group are final for build step 1, and all examples were recalculated with them</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>The plan for build step 1 is accepted</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>Reactionaries have no view on slavery. Only the Slaver trait asks for it</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>Corrected: the examples for Prussia had used Peru's laws</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>Starting traits for the United States: the Clergy and Landowners are Republican, Landowners and Reactionaries are Slavers, Ruralists and Urbanists are Abolitionists</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>Governance Principles and Distribution of Power change the strength of groups directly</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>Peru starts as a republic</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>The numbers behind the formulas and the starting traits of the United States, Britain, Prussia and Russia are accepted</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>Natalia starts as a republic</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-29</td>
			<td><p>A script writes the views, traits and tables of this document into the game</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-30</td>
			<td><p>Tribal Levies is a new Army Model law. Tribalists want it most (+4). The views of the other 18 groups are Claude's suggestions. Monarchists don't mind it, and Land Power dislikes it as much as Feudal Levies</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-30</td>
			<td><p>Every country that starts without Divine Right has Tribal Levies. That is 63 Chiefdoms, which had National Militia before. So do 15 tribal Chiefdoms that know Divine Right, such as the Sioux and Trarza</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-30</td>
			<td><p>The game calculates the groups each month, for display only. For now, nothing else in the game reads them</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-30</td>
			<td><p>Supernationalists are only added by hand. All German and Italian countries start with them, Switzerland and Luxembourg included. Other peoples wait</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-30</td>
			<td><p>Russia's starting laws changed, and 27 countries went from Command and Control to Self-Regulation. All examples were recalculated</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-31</td>
			<td><p>The Overview screen starts with a view of the interest groups, with one undivided bar. Parties and the three coalition sections are added in build step 2</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-31</td>
			<td><p>A country's setup can mark two parties as rivals, which never share a government. The Democrats and Republicans are the first</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-31</td>
			<td><p>The Tribal Council only takes Tribalists, except in countries where tribal people are the majority</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-31</td>
			<td><p>The Vanguard Socialists are now called Vanguardists, and the Collectivist Socialists Collectivists. In the files they are <i>ig_vanguardists</i> and <i>ig_collectivists</i></p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-31</td>
			<td><p>Hovering over a trait shows every law it changes the view of. Hovering over a group shows its numbers and strongest stances. Parties and coalitions got tooltips like these in build step 2</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-31</td>
			<td><p>Whether Britain looks right is checked after the economy is rebalanced</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-31</td>
			<td><p>Stratocracy is a new Governance Principles law, unlocked by Divine Right. The Army and Navy are at +2. The other views and the +5 to rigidity are Claude's suggestions</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-31</td>
			<td><p>The Tokugawa Shogunate starts as a Stratocracy. Royalist groups have −2 on that law and Republican ones −3</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-31</td>
			<td><p>The Army has +1 on Monarchy and −1 on Council Republic, so that it can share a party with the Clergy and the Solidarists</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-31</td>
			<td><p>Strength and popularity have additive (<i>_modifier</i>) and percentage (<i>_factor</i>) modifiers, for single groups and for all institutional or ideological ones</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-31</td>
			<td><p>In the early game few people vote. Turnout only gets high with high consciousness</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-31</td>
			<td><p>The first elections of countries without a date of their own come after two, three or four years</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-31</td>
			<td><p>The link to HOI4's own ideologies waits</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-31</td>
			<td><p>The list of the Overview screen shows Strength before Popularity. The bar shows an icon for each group instead of its name, and the cards follow the switch between Strength and Popularity</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-31</td>
			<td><p>Britain has hand-made parties: Whigs, Conservatives, the Independent Irish Party, Chartists and the Tribal Council. Its Monarchists and Landowners are Conservatives, and its Patriots are Whigs. Whigs and Conservatives are rivals, the Irish party is marginalized, and the first election is the one of 1859</p></td>
		</tr>
		<tr class="example-row">
			<td>2026-12-31</td>
			<td><p>The ruling coalition, the opposition and marginalized groups have strength and popularity modifiers too. What Political Parties costs marginalized groups is one of them, shown in the law, and adds to their other modifiers (replaced: a hidden cut on top of them)</p></td>
		</tr>
	</table>
</div>
