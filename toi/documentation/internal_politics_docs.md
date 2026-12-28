<style>
	p {
		line-height: 1.4;
	}
	table, th, td {
		border: 1px solid;
		text-align: center;
		padding: 8px;
		
		line-height: 1;
	}
	.example-header {
		background-color: #f6e985;
		color: black;
	}
	.example-row:nth-child(even) {
		background-color: #fffff1;
		color: black;
	}
	.example-row:nth-child(odd) {
		background-color: #e5e8e8;
		color: black;
	}
	.example-row:hover {
		font-weight: bold;
		background-color: #eeee30dd;
		color: black;
	}
	.define-header {
		background-color: #85dff6;
		color: black;
	}
	.define-row:nth-child(even) {
		background-color: #f1ffff;
		color: black;
	}
	.define-row:nth-child(odd) {
		background-color: #e5e8e8;
		color: black;
	}
	.define-row:hover {
		font-weight: bold;
		background-color: #30eededd;
		color: black;
	}


	div.tablecontainer {
		overflow-x: auto;
	}
</style>

# EoaNBR Internal Politics Documentation
#### Written by Vanadium 
This page contains the documentation for the various effects, triggers and modifiers for the internal politics system.

Attempting to use a scripted effect in the wrong scope may result in weird and unintended effects that can break the system. Please don't do that.

Presume by default that tooltips are done for you. Also, all temp variables used by these scripted effects will be reset to 0 after firing the effect.

## Status of this document

This is the plan for the new internal politics system. The design is under final review, and most of it is not coded yet. The biggest recent change is that the political axes are gone: groups now have views on specific laws.

- Everything here is agreed, unless it is marked **[Proposed]** (nobody has signed it off) or **[Open]** (needs a decision).
- All numbers are starting values to tune in playtests.
- The [decision log](#decision-log) lists what was decided and what was replaced.

**Scope.** The new system stays separate from the old one until it can fully replace it.

- Country setup for the new system lives in `common/scripted_effects/_eoanbr_history_1857.txt`, not in the countries' own history files. Ignore the laws those history files add.
- Don't touch old laws, the HOI4 ideologies (centrism, traditional conservatism and so on), events, decisions or focuses yet. They get converted later.
- Design comes first. No new mechanics are coded until the plan is settled.

## Overview

### The loop

```mermaid
flowchart LR
	Pops[Pops] -->|popularity| IG[Interest groups]
	Economy[Economy and institutions] -->|strength| IG
	IG -->|join together| Parties
	Parties -->|elections or appointment| Gov[Government]
	Gov -->|proposes and votes| Laws
	Laws -->|change| Pops
	Laws -->|change| Economy
	Rigidity[Political Rigidity] -.->|institutions or ideologies| IG
	Player([Player]) -.->|amenability, negotiation, orders| Gov
```

### The player

The player is the soul of the state, not the head of state or a party.

- The player can follow a different path from whoever is in charge, but it is harder. Playing the USA under Buchanan does not mean following Buchanan's policies.
- A law can only be put to a vote if someone in the governing coalition is interested in it.
- The government can also [start a law itself](#laws-the-government-starts) when nearly everyone in power wants it, so the player can't ignore a very popular law.
- After losing an election, the player carries on with the new government. It may resist what the player wants, and it is open to things the last one wasn't.
- Staying with one party for too long should be a bad plan, above all in democracies. Getting everything the player wants takes governments from across the political spectrum.

### National values

| Value | What it represents |
|---|---|
| Political Legitimacy | How legitimate the whole structure of government is |
| Political Rigidity | How firmly politics is held by its institutions. High: people and power gather in institutional groups. Low: they gather in ideological groups |
| Coalition Cohesion | How well the ruling coalition holds together |
| Bureaucratic Capacity | The economy's administrative capacity, reused and not built twice |

The effects of each level are listed in `internal_politics_redesign.txt`. Political Rigidity was called Institutional Resilience in earlier notes.

**What each value does**

| Value | Its jobs |
|---|---|
| Political Legitimacy | Scales the head of state's strength, protects the form of government, slows revolutions and lowers militancy |
| Political Rigidity | Raises the cost of negotiating, makes laws take up to 25% longer, and holds people and power in institutional groups |
| Coalition Cohesion | Sets how fast Negotiation Power builds up, and ends the government below 20 |
| Bureaucratic Capacity | None in politics. It already limits taxes and spending |

**What moves Political Legitimacy**

```
target = 10 + average approval of all groups, weighted by strength
```

It moves 0.5 a month toward the target, so a cost of 20 takes over 3 years to recover. Lost wars, defaults and scandals lower it directly. Each country's starting value is set in the 1857 setup.

**What moves Political Rigidity**

- **Up:** legitimacy, administrative capacity, laws such as Monarchy and Theocracy, and long quiet periods.
- **Down:** lost wars, economic crises, defaults, failed reforms, upheaval events at home, and upheaval abroad (a revolutionary year like 1848 lowers it everywhere, less so in distant countries).

High rigidity is not simply good. It also makes laws slower and harder to pass.

### Government types

There is no separate government type. Three laws define it between them:

| Law category | What it decides |
|---|---|
| Governance Principles | Who the head of state is |
| Distribution of Power | Whose votes count |
| Role of the Legislature | Who has to approve a law |

### Tribes and very small countries

They have two to four interest groups and no elections. Their laws go through the same three stages as everyone else's, with the head of state deciding each one, much as in an autocracy.

These are the countries with the Chiefdom law (82 at the start), without the Divine Right tech, or with fewer than 100,000 people. Their groups are the strongest of Tribalists or Monarchists, Clergy, Army and Ruralists.

## Objects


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


### Parties

Parties are dynamic collections of interest groups that have agreed to vote together.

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
			<td><p>Character that represents the leader of the party. This character will typically be the leader of the party's most strong interest group and will become your head of state, if the party comes to power within the legislature (dependent on government type).</p><p></p></td>
		</tr>
		<tr class="define-row">
			<td>Marginalized</td>
			<td>marginalized</td>
			<td>&lt;boolean&gt;</td>
			<td><p>Represents whether the party is considered 'marginalized' in national politics. Marginalized Parties cannot join either the ruling coalition, nor the oppositional coalition. A party is marginalized if the law bans it or it has under 5% of the seats.</p><p></p></td>
		</tr>
		<tr class="define-row">
			<td>Interest Groups</td>
			<td>interest_groups</td>
			<td>array of &lt;ig_token(s)&gt;</td>
			<td><p>Array that represents the group of Interest Groups that will vote together per Party Interests.</p><p></p></td>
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

#### Default Parties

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
			<td>Communists, Vanguard Socialists</td>
			<td><p></p></td>
		</tr>
		<tr class="example-row">
			<td>Socialist Party</td>
			<td>party_socialist_party</td>
			<td>Ideological</td>
			<td>Light Red</td>
			<td>Collectivist Socialists, Laborists</td>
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
			<td><p></p></td>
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

#### How groups choose a party

**One group, one party.** A group belongs to one party at a time. It is an abstraction, but it keeps the system simple to read. All the hand-made parties already work this way: none of the 17 countries that have them splits a group between two parties.

**Fit** says how well two groups get along, from 0 to 100:

```
fit = 50 + 50 × how alike their views are      (from −1, opposite, to +1, the same)
```

- Laws they both like or both dislike raise it. Laws that one likes and the other dislikes lower it. Only categories both care about count, and strong views count more.
- Two groups that share fewer than 6 categories are pulled toward 50, because there is too little to compare.
- A group's fit with a party is its average fit with the party's groups, weighted by their popularity. The fit between two parties works the same way.
- Each trait two groups share adds 10, and each pair of opposite traits takes away 10.

| Pair | Fit | Pair | Fit |
|---|---|---|---|
| Monarchists and Reactionaries | 93 | Liberals and Conservatives | 70 |
| Conservatives and Capitalists | 89 | Clergy and Liberals | 58 |
| Laborists and Collectivist Socialists | 96 | Landowners and Laborists | 20 |
| Liberals and Entrepreneurs | 92 | Monarchists and Liberals | 33 |
| Army and Securocrats | 90 | Reactionaries and Egalitarians | 10 |

The groups in every default party fit together at 63 or more. In the hand-made parties, 96% of memberships are above the leaving point of 45.

*In code:* the base views are the same in every country, so the fit of every pair is a stored table. The similarity is the cosine of the two lists of views.

- **Root groups** (see Default Parties) define a party and never leave it.
- **Other groups** join the party with the best fit, if it is at least 60. They leave if it falls below 45.
- A group that fits nowhere has no party. It keeps its own seats and votes for itself.
- A party without groups disappears.

**New parties.** A group without a party founds one if either is true:

- it holds at least 15% of all political strength, or
- there is another group without a party that it fits with, at 60 or more.

It founds the default party it is a root group of, if there is one.

Nine groups are not a root of any default party.

- Intelligentsia usually join the Liberal Party, and found parties by the same rule as Bureaucrats below.
- Cultural Minorities, Religious Minorities, Separatists, Supernationalists and Foreign Interests found a Single Issue party named after the group.
- Bureaucrats, Urbanists and Ruralists only found a party together with another group, and use that group's default party if it has one.

**When groups move.** Groups join, leave and found parties at the election itself, just before the votes are counted. In countries without elections they do it on 1 January. Events can move them at any time.

**Alert.** The player gets an alert three months ahead, so three months before the election or on 1 October. It lists the groups about to move, and where to. Moves made by events have no alert. A snap election is therefore held three months after it is called.

The alert is only a warning for now. A later version could let the player ask one group to stay put until the next election, at a cost in amenability. **[Proposed, for later]**

**Party types** change these rules:

| Type | Joins at | Leaves below | Also |
|---|---|---|---|
| Big Tent | 50 | 35 | Its groups vote together less |
| Ideological | 75 | 60 | Its groups vote together more |
| Institutional | 60 | 45 | +15 fit for institutional groups, −15 for ideological ones |
| Establishment | 60 | 45 | Fits better the more a group approves of the government |
| Oppositional | 60 | 45 | Fits better the less a group approves of the government |
| Single Issue | 60 | 45 | Only the categories its own group cares about count |

#### Voting together

In a vote decided by seats, a party pulls its groups toward its shared line, which is their average position weighted by seats:

```
position in the vote = own position + discipline × (party line − own position)
```

Discipline is 25% for Big Tent parties, 75% for Ideological ones and 50% for the rest. These are starting values to adjust in playtests. When strength decides, groups act for themselves. A group moved by negotiation keeps its new level, and the party can't pull it back.

#### How a coalition forms

1. **Who leads.** If the head of state decides Sponsorship, their party leads, with or without a majority. Under Separation of Powers it is the president's party, which is the one with the most votes. In a monarchy with that law, such as Prussia, it is the monarch's party instead. Otherwise it is the party with the most seats.
2. **Partners.** The leader adds the party with the best fit, one at a time, until the coalition has more than half the seats. Two parties with a fit below 55 never share a government.
3. **The player chooses.** An event offers every coalition that could work with these results, from one to three of them. Where the head of state's party leads, it is part of every choice.
4. **Minority governments** are allowed. They have 20 less cohesion.

Every party then falls into one group: ruling coalition, opposition, or marginalized. A party is marginalized if the law bans it or it has under 5% of the seats. Marginalized parties can't join a government. Their seats don't count in votes.

**Legitimacy.** Choosing a coalition changes Political Legitimacy by how far its share of the seats is from 55%:

```
legitimacy change = coalition's share of the seats − 55
```

A coalition with 44% costs 11 legitimacy, and one with 60% gives 5.

- Seats count, not strength, because the election has already weighed the groups. Without elections the two are the same number.
- A coalition gives 10 at most. The cost has no limit.
- Legitimacy can be gained after an election or when a new head of state takes over, and not after a collapse. Otherwise a player could break up a government to earn it again.

**Countries without elections** use the same rules, even where there is no real parliament. Seats equal strength, the head of state's party always leads, and banned parties can't join. They choose a new government when the head of state changes or the government collapses, and their seats are updated on 1 January.

**Too weak to offer.** The event shows the best three coalitions at most. One that would start under 20 cohesion would fall apart at once, so it is never offered unless it is the only one.

#### Coalition Cohesion

It moves toward a target, by up to 3 a month:

- **Base:** (average fit between the partners − 50) × 2. A government of one party has a base of 100.
- **Down:** a minority government, passing laws that a partner rejects, and breaking deals.
- **Up:** passing laws that every partner supports.

When it falls below 20, the partner with the worst fit leaves. If that ends the majority, a snap election follows where the Election Cycles law allows one. Elsewhere the player chooses a new government from the same seats.

There is no time limit on a government. Governments change through elections, events or a collapse, never just because they are old.

The old government stays in office until a snap election is held, and a law in progress carries on.

#### Heads of state

The head of state always belongs to one interest group. For an elected one it is the strongest group in their party. For a monarch it is usually the Monarchists, but a ruler can belong to another group.

#### Party treasuries

They fill from company lobbying (a company's money goes to the party of the group it funds), from wealthy members, and from money paid in negotiations. They are spent on elections.

### Interest Groups

Interest groups are what the population and the institutions want. Everyone belongs to **one pool**: each person follows an institutional group or an ideological one, never both.

| Type | Where it comes from |
|---|---|
| Institutional | Institutions that already exist, many of them in the economy: land, companies, offices, the army, the church |
| Ideological | Literacy, philosophy techs, and political or social upheaval, at home and in the global climate |

Many institutional groups have an ideological counterpart. Socialists, for example, are Laborists who have turned against the establishment or want a revolution. Low Political Rigidity moves people from the first to the second, and high rigidity draws them back.

#### Institutional groups

| Group | Strength comes from |
|---|---|
| Landowners | Land they own, and rent |
| Capitalists | Profits and company lobbying |
| Laborists | Employed workers, unions |
| Bureaucrats | Filled government jobs |
| Army | Manpower and military funding |
| Monarchists | Governance Principles, legitimacy |
| Clergy | Religious Acceptance, religious schools and courts |
| Intelligentsia | Education, qualified pops |
| Navy | Fleet size and funding |
| Securocrats | Policing and Internal Security laws, intelligence funding |
| Entrepreneurs | Small and new industries outside the big companies |
| Urbanists | Urban population, services |
| Ruralists | Peasants, village life |
| Tribalists | Chiefdom law, tribal population |

#### Ideological groups and their counterparts

| Ideological group | Draws mostly from |
|---|---|
| Collectivist Socialists, Vanguard Socialists, Communists | Laborists |
| Agrarians | Ruralists |
| Liberals | Entrepreneurs, Intelligentsia |
| Egalitarians | Intelligentsia, Laborists |
| Solidarists | Laborists, Clergy |
| Conservatives | Capitalists, Bureaucrats |
| Reactionaries | Landowners, Monarchists |
| Moralists | Clergy |
| Patriots, Chauvinists | Army |
| Fascists | Securocrats, Army |
| Anarchists | Laborists, Ruralists |
| Environmentalists | Urbanists, Intelligentsia |

#### Contextual groups

Most groups are generic and can appear in every country (some only once their tech is known). These six appear only in the right context. They were a third type, "particularist", in the code. They now belong to the two normal types:

- **Foreign Interests** is institutional. Its strength comes from foreign branches and their lobbying.
- **The other five** are ideological. Their attraction comes from the culture and religion of the population, not from class.

| Group | Appears when |
|---|---|
| Independence Supporters | The country is another country's subject |
| Cultural Minorities | Marginalized cultures are at least 5% of the population |
| Religious Minorities | Marginalized religions are at least 5% of the population |
| Separatists | A marginalized culture is the majority in at least one state |
| Supernationalists | The primary culture is split between several independent countries (Italians, Germans), once Romanticism is known |
| Foreign Interests | Foreign companies have a branch in the country, or the law grants foreign concessions |

A group that appears starts with no followers and grows at the normal monthly step. When its context ends, its people go back to the other groups.

#### Unlocking groups

Every interest group is unlocked by a tech in the Socio-Economics or Humanities trees. Which tech unlocks which group:

| Group | Tech | Year | Tree | Why |
|---|---|---|---|---|
| Monarchists | Divine Right | 1500 | Humanities | God chose the king |
| Clergy | Divine Right | 1500 | Humanities | God chose his judges and schools too |
| Landowners | Divine Right | 1500 | Humanities | The same tech opens Estate Society |
| Moralists | Printing Press | 1500 | Humanities | Bibles and pamphlets reach ordinary homes |
| Army | Balance of Power | 1700 | Humanities | Rival states keep standing armies |
| Conservatives | Popular Sovereignty | 1700 | Humanities | Rulers answer to those who own property |
| Patriots | Popular Sovereignty | 1700 | Humanities | Citizens bear arms for their country |
| Agrarians | Romanticism | 1700 | Humanities | Poets praise the village over the factory. It also opens Agrarian Economy |
| Bureaucrats | Bureaucracy | 1700 | Socio-Economics | Paid officials replace nobles and tax farmers |
| Capitalists | Capitalism | 1700 | Socio-Economics | Land, factories and ideas belong to their owners |
| Liberals | Liberalism | 1750 | Humanities | Rights come with being human |
| Reactionaries | Separation of Powers | 1750 | Humanities | The first attack on absolute rule creates its defenders |
| Intelligentsia | State Universities | 1750 | Humanities | Universities train engineers and officials |
| Entrepreneurs | Classical Economics | 1750 | Socio-Economics | Free trade, low taxes and a state that keeps out |
| Collectivist Socialists | Socialism | 1800 | Socio-Economics | Owen's mill and Fourier's communes |
| Anarchists | Socialism | 1800 | Socio-Economics | Proudhon wants no state at all |
| Laborists | Trade Unions | 1820 | Socio-Economics | Britain legalizes unions in 1824 |
| Egalitarians | Egalitarianism | 1820 | Humanities | If all are equal, everyone can vote |
| Navy | Gunboat Diplomacy | 1840 | Humanities | A steamer offshore makes the argument |
| Urbanists | Sewage System | 1860 | Socio-Economics | Clean water ends cholera, and cities start to plan |
| Ruralists | Sewage System | 1860 | Socio-Economics | As cities modernise, the countryside organises against them |
| Communists | Communism | 1870 | Socio-Economics | The Paris Commune gives Marx's followers a model |
| Chauvinists | Imperialism | 1880 | Humanities | Colonies become a matter of national pride |
| Solidarists | Corporatism | 1890 | Humanities | The Church's answer to socialism |
| Securocrats | Intelligence Agencies | 1910 | Humanities | Spies become civil servants, with an office, a budget and a file on everyone |
| Vanguard Socialists | Total War | 1915 | Humanities | The war that brings the Bolsheviks to power |
| Fascists | Fascism | 1925 | Humanities | One leader, and someone to blame |
| Environmentalists | Environmentalism | 1970 | Socio-Economics | The first Earth Day |

Contextual groups need their tech and their context:

| Group | Tech | Year | Tree | Why |
|---|---|---|---|---|
| Independence Supporters | Popular Sovereignty | 1700 | Humanities | Rulers answer to the ruled |
| Supernationalists | Romanticism | 1700 | Humanities | Poets and folk tales invent the nation before the state does |
| Foreign Interests | Chartered Companies | 1700 | Socio-Economics | The East India companies |
| Cultural Minorities | Liberalism | 1750 | Humanities | Rights whatever your birth |
| Religious Minorities | Liberalism | 1750 | Humanities | Rights whatever your church |
| Separatists | National Sovereignty | 1840 | Humanities | The state belongs to a nation, not to a crown |

**The one exception is Tribalists.** They come from the Chiefdom law or a tribal population, because tribes know none of these techs.

**Countries without Divine Right.** 88 of the 331 countries start without it. They know no Socio-Economics or Humanities tech at all, so they would have no politics. They use the short list for [tribes and very small countries](#tribes-and-very-small-countries) until they research it. Groups they already have from that list then stay, even if their own tech comes later.

| 1857 starting techs | Countries | Groups unlocked |
|---|---|---|
| None | 88 | The short list |
| Divine Right, some with Private Banks (1500) | 65 | 3 |
| Other techs of 1500, such as Ethiopia | 47 | 4 |
| Up to 1700 | 28 | 10 |
| Up to 1750, such as Prussia and Russia | 37 | 14 |
| Up to 1800, such as Brazil | 2 | 16 |
| Up to 1820, such as Austria | 43 | 18 |
| Up to 1850, such as Britain, France and the United States | 21 | 19 |

Counts leave out Tribalists and the contextual groups.

- **How it works in code:** a tech gives the existing `ig_<group>_unlocked` modifier. Events and national spirits can give it too. No effect reads it yet.
- **A group unlocked during the game** starts with no followers and grows at the normal monthly step. If a class has no unlocked group in one half of the pool, all its people follow the other half.
- **Hand-made parties:** a group that isn't unlocked is left out of its party until it is. Only Russia's parties are affected, and those are placeholders.

#### Values

| Value | Question it answers | Kept per | Range |
|---|---|---|---|
| Popularity | How many people follow it? | Group | % of people |
| Strength | How much power does it have? | Group | % of power |
| Approval | What does it think of **this government**? | Group | 0–100, neutral 50 |
| Amenability | How willing is it to work with **the player**? | Group | 0–100, neutral 50 |
| Militancy | Would it act outside the system? | Group | 0–100 |
| Consciousness | How many people hold political views of their own? | **Pop class**, not group | 0–100 |
| Attraction | How appealing is it to a class right now? | Worked out monthly, not saved | A weight |
| Treasury | How much money can it spend? | **Party** only, not group | Money |

**Why approval and amenability are separate.** Approval belongs to the government in power, so an election resets much of it. Amenability belongs to the player, so it survives elections. A group can hate the government and still work with the player.

#### Formulas

Percentages are written as 0–1 inside the formulas.

**1. Consciousness**, for each pop class. It moves slowly toward a target set by literacy, schooling, speech and press laws, philosophy techs and work in towns. Peasants are lowest, and the middle and upper classes are highest. For example, lower class Consciousness can be affected by high GINI if rigidity isn't high.

**2. The split of the pool**, for each class:

```
ideological share   = consciousness × (1 − 0.75 × rigidity)
institutional share = 1 − ideological share
```

Consciousness is how many people *could* leave the institutions. Rigidity is how firmly the institutions hold them.

| | Rigidity 80 | Rigidity 50 | Rigidity 15 |
|---|---|---|---|
| Consciousness 10 | 4% | 6% | 9% |
| Consciousness 40 | 16% | 25% | 36% |
| Consciousness 70 | 28% | 44% | 62% |

**3. Attraction** decides which group people follow within each half:

```
attraction = class appeal × (1 + modifiers) × situation × global climate      (0 until its tech is known)
group's share of a class's half = its attraction ÷ all attraction in that half
```

- *Class appeal* is a fixed table, such as Socialists appealing to the working class.
- *Situation* covers unemployment, falling wealth, war and similar pressures.
- *Global climate* is one worldwide value per ideology that events raise and lower.

**4. Popularity** adds up a group's people in every class. Actual popularity closes part of the gap to that target each month:

```
monthly step = 2% + 6% × (1 − rigidity)
```

At rigidity 80, half the gap takes about 21 months. At rigidity 10, about 9 months. Slaves are not counted until they are freed.

**5. Strength** is part position and part people:

```
institutional weight = Distribution of Power's weight × (0.4 + 0.8 × rigidity)      (at most 95%)
strength = institutional weight × share of institutional position
         + (1 − institutional weight) × share of voice
```

- *Institutional position* comes from the table of institutional groups above, plus Foreign Interests. Ideological groups have none.
- *Voice* is popularity weighted by who can vote. People with the vote count in full, and people without it count a quarter (the street).
- Distribution of Power sets the weight, and who has the right to vote:

| Law | Weight | Upper class | Middle class | Working class | Peasants |
|---|---|---|---|---|---|
| Autocracy | 90% | 0 | 0 | 0 | 0 |
| Single-Party State | 80% | 0 | 0 | 0 | 0 |
| Oligarchy | 80% | 1 | 0 | 0 | 0 |
| Technocracy | 75% | 0.5 | 0.5 | 0 | 0 |
| Landed Voting | 65% | 1 | 0.3 | 0 | 0 |
| Wealth Voting | 55% | 1 | 0.7 | 0.05 | 0 |
| Census Voting | 45% | 1 | 1 | 0.4 | 0.2 |
| Universal Suffrage | 30% | 1 | 1 | 1 | 1 |
| Direct Democracy | 20% | 1 | 1 | 1 | 1 |
| Anarchy | 10% | 1 | 1 | 1 | 1 |

Strength adds up to 100% over all groups. In the example country behind these formulas:

| Situation | Rigidity | Consciousness | People in ideological groups | Power of ideological groups |
|---|---|---|---|---|
| Stable autocracy | 75 | 20 | 6% | 1% |
| Autocracy in upheaval | 15 | 50 | 29% | 15% |
| Stable mass democracy | 75 | 70 | 19% | 14% |

**6. Approval** moves toward a target made of what the group thinks of the country's current laws, its living conditions, and whether it is in the government. A change of government moves it halfway back to 50. Formula, moving up to 2 a month:

```
target = 40 + 30 × average view of the current laws + living conditions (−20 to +20) + 10 if in the government
```

The average runs from −2 to +2, a little further with traits. Only categories the group cares about count. So it only has to be updated when a law changes. A group that is indifferent to the laws sits at 40, or 50 in the government.

The real 1857 laws give these targets, for a group outside the government with normal living conditions and no traits:

| Group | United States | Britain | France | Prussia | Russia |
|---|---|---|---|---|---|
| Monarchists | 32 | 51 | 60 | 54 | 79 |
| Landowners | 55 | 59 | 51 | 66 | 73 |
| Reactionaries | 31 | 45 | 59 | 57 | 81 |
| Conservatives | 60 | 71 | 65 | 67 | 60 |
| Clergy | 44 | 58 | 61 | 62 | 58 |
| Bureaucrats | 33 | 37 | 61 | 32 | 44 |
| Capitalists | 64 | 66 | 46 | 59 | 44 |
| Liberals | 68 | 66 | 42 | 36 | 15 |
| Intelligentsia | 55 | 48 | 41 | 35 | 17 |
| Laborists | 33 | 31 | 30 | 25 | 10 |

The first version compared averages on the axes, which put most groups between 55 and 90. Liberals had a fit of 55 with Russia's laws, and now their approval is 15.

Tested together with legitimacy, militancy and movements on seven large countries, using an example population:

- **Calm times:** six have no movement large enough to form. Austria has a small one, of liberals, workers and intellectuals.
- **After a lost war with falling wealth:** all seven have one.
- **Legitimacy** settles between 63 and 80 in calm times.

**7. Amenability** starts at 50 and is pushed by events, decisions, promises, leaders and context. It fades back by 4% of the gap each month, so half of a favour is gone after about 17 months, the time it takes to pass two or three laws. The `ig_x_amenability_modifier` modifiers move the value it fades back to.

**8. Militancy** rises with low approval, low legitimacy and being shut out of power, and falls when the group gets something it wants. Strong and militant groups outside the government are what start [revolutions](#revolutions). It moves by up to 3 a month toward this target:

```
target = 60 − approval + (50 − legitimacy) ÷ 2 + 20 if outside the government + 20 if its party is banned
```

| Approval | Legitimacy | Outside the government | Inside it |
|---|---|---|---|
| 50 | 70 | 20 | 0 |
| 30 | 50 | 50 | 30 |
| 20 | 30 | 70 | 50 |

### What groups think of laws

Each interest group has its own view of specific laws, much as in Victoria 3. A view runs from −2 to +2:

| View | Meaning |
|---|---|
| +2 | Strongly likes |
| +1 | Likes |
| 0 | Neutral |
| −1 | Dislikes |
| −2 | Strongly dislikes |

- **Most groups care about only part of the law list.** A category a group has no view on doesn't move it at all: it abstains, whatever the law. The Navy cares about 10 of the 54 categories, Landowners about 32, and nobody more than 36.
- **The base views are the same in every country.** Traits, leaders and events make groups differ, and techs and events add traits over time.
- **Traits can add views where a group had none.** Landowners have no view on slavery, for example. Those in slave-owning countries get it from the Slaver trait, so British landowners don't fight for it.

**What we took from Victoria 3.** Its eight interest groups each have views on 6 to 18 of the game's 26 law groups, on the same five-step scale. Its groups get their views from small shared ideologies. Here the base views belong to the group itself, and traits do the job of ideologies.

#### Views of each group

This is the first full version, good enough to build with, and it will get another pass later. It covers all 332 laws and the four budget doctrines. Laws a group is neutral on are left out.

**Institutional groups**

<details>
<summary><b>Monarchists</b>: crown, church, rank and an officer class of nobles (24 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Governance Principles | Monarchy | Social Monarchy | Chiefdom, Corporate State | Republic, Council Republic, AI Governance |
| Distribution of Power | Autocracy | Oligarchy, Landed Voting | Single-Party State, Technocracy, Census Voting | Universal Suffrage, Direct Democracy, Anarchy |
| Role of the Legislature | Executive Legislation | Consultative Assembly, Crown in Council | Separation of Powers | Parliamentary Government, Directoral Government, Party-State Assembly |
| Centralization | Centralized | – | Fragmented | Decentralized |
| Citizenship | Subjecthood | Cultural Exclusion, National Supremacy | Multiculturalism | – |
| Religious Acceptance | State Religion | Freedom of Conscience | Separation of Church and State, Secularism | State Atheism |
| Political Parties | – | Only Underground, Harassment | Secret Ballots | Non-Partisan Commissions |
| Election Cycles | No Elections | Snap Elections | Term Elections | – |
| Diplomacy | – | Jingoism, Flexible Policy, Just War Doctrine | Ultramilitarism, Pacifism | – |
| Army Model | – | Feudal Levies, Professional Army | Private Military | Abolished Army |
| Officer Composition | Aristocratic Officers | Military Caste, Purchased Commissions | – | Politicized Officers, Elected Officers |
| Navy Model | – | Diplomatic Fleet, Capital Fleet | No Permanent Navy | – |
| Social Mobility | Estate Society, Serfdom | Caste System | Meritocracy | Affirmative Action |
| Corporate Affairs | Royal Monopolies | State Enterprises Only | Stakeholder Corporations | – |
| Policing | – | Dedicated Police Force, Paramilitary Police | Communal Policing, Private Police | – |
| Internal Security | – | Domestic Intelligence, Secret Police, Regional Baliffs | No Home Affairs, Guaranteed Liberties | – |
| Criminal Justice | Arbitrary Justice, Severe Punishments | Political Incarceration, Penal Labor | Criminal Rehabilitation | – |
| Speech | Censorship | Socially Regulated, Outlawed Dissent | Right of Assembly | Protected Speech |
| Bureaucracy | Appointments, Hereditary | Patronage | Examinations, Managerial | – |
| Education System | – | Religious Schools, Elite Schools | Subsidized Tertiary, Universal Education | – |
| Sociopolitical Policy (policy) | Paternalist | Order First | Welfare State | – |
| Military Readiness (policy) | – | Armed Peace, Rearmament | Demobilised, Total War | – |

</details>

<details>
<summary><b>Landowners</b>: land, rents, rank, low taxes on property, and votes for those who own it (32 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Governance Principles | – | Monarchy, Theocracy | – | Council Republic, AI Governance |
| Distribution of Power | Landed Voting | Autocracy, Oligarchy, Wealth Voting | Single-Party State, Census Voting | Technocracy, Universal Suffrage, Direct Democracy, Anarchy |
| Role of the Legislature | – | Consultative Assembly, Crown in Council, Parliamentary Government | Directoral Government | Party-State Assembly |
| Centralization | – | Decentralized, Fragmented, Confederation | Centralized | – |
| Citizenship | – | Subjecthood, Racial Segregation, Cultural Exclusion, National Supremacy | Cosmopolitanism | Multiculturalism |
| Religious Acceptance | – | State Religion, Freedom of Conscience | Secularism | State Atheism |
| Political Parties | Harassment | Patronage Politics | Secret Ballots | Non-Partisan Commissions |
| Army Model | – | Feudal Levies, National Militia | – | Abolished Army |
| Officer Composition | Aristocratic Officers, Purchased Commissions | – | Professional Officers | Politicized Officers, Elected Officers |
| Trade | – | Mercantilism, Protectionism, Export Oriented | Autarky, State Controlled Trade | – |
| Migration | Contract Labor | Encouraged Immigration, No Migration Controls | No Borders, Closed Borders, Deportation | – |
| Personal Taxation | Poll Taxation | No Personal Taxation, Class-Based | Proportional | Graduated, Profit Expropriation |
| Asset Taxation | Yield Tithe | No Asset Taxation | Land Assessment, Property Valuation | Wealth Tax |
| Taxation Level | Low Taxation | Minimal Taxation | High Taxation | Extreme Taxation |
| Economic System | Agrarian Economy, Customary Economy | Rentier Economy | Free Market Capitalism | Market Socialism, Command Economy |
| Social Mobility | Serfdom | Caste System, Estate Society | Meritocracy | Affirmative Action |
| Property Law | Customary Tenure | Property Rights, Intellectual Property Protections | State Ownership and Leasing | Cooperative Ownership |
| Labor Associations | Guild System | Anti-Strike Laws, Combination Acts | Factory Councils | – |
| Welfare | Charity Only | Poor Laws | Income Security, Safety Net | Welfare State, Universal Basic Income |
| Policing | Local Police Force | Private Police | – | – |
| Internal Security | Regional Bailiffs | National Guard | Police State | – |
| Housing | – | – | Social Housing | State Housing |
| Criminal Justice | Severe Punishments | Arbitrary Justice, Penal Labor | Penal Correction, Criminal Rehabilitation | – |
| Women's Rights | Legal Guardianship | Enforced Patriarchy, Propertied Women | Women's Suffrage, Women in the Workplace | Gender Equality, Gender Equity |
| Child Growth | Child Labor Allowed | Child Soldiers Allowed, Restricted Child Labor | Compulsory Primary School | Compulsory Secondary School, Compulsory Tertiary Education |
| Insolvency Law | Peonage | Debtors' Prison | – | – |
| Commodity Regulations | – | No Commodity Regulations | Production Quotas | Price Controls |
| Land Development | Unregulated Development | Urban Planning | Municipal Zoning |  Growth Controls, State Directed Development |
| Bureaucracy | Hereditary, Patronage | Venal Offices | Examinations | Managerial |
| Education System | Elite Schools | Informal Schooling, Religious Schools, Private Schools | Subsidized Tertiary | Universal Education |
| Industrial Policy | Agriculture Focus | Extraction Focus | Light Industry Focus, Heavy Industry Focus | – |
| Economic Development (policy) | – | Laissez-Faire, Infrastructure First | Industrial Promotion | Developmental State |
| Sociopolitical Policy (policy) | – | Night-Watchman State, Order First, Paternalist | – | Welfare State |

</details>

<details>
<summary><b>Bureaucrats</b>: central rule, good tax income, state direction and paid officials (30 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Distribution of Power | Technocracy | Single-Party State | Universal Suffrage | Direct Democracy, Anarchy |
| Role of the Legislature | Rationalized Parliament | Executive Legislation, Consultative Assembly | Separation of Powers, Directoral Government | – |
| Centralization | Centralized | Devolved | Confederation | Decentralized, Fragmented |
| Anti-Corruption | Anti-Corruption Agency | Bribery Laws | Gifts and Graft | – |
| Officer Composition | – | Professional Officers | Military Caste, Aristocratic Officers, Purchased Commissions, Elected Officers | – |
| Trade | – | State Controlled Trade, Mercantilism, Protectionism, Strategic Controls | Free Trade | – |
| Foreign Direct Investment | Regulated Foreign Investment | Capital Controls | – | Foreign Concessions |
| Migration | Regulated Migration | Quota Migration | No Migration Controls | No Borders |
| Personal Taxation | Graduated | Proportional | – | No Personal Taxation |
| Asset Taxation | Property Valuation | Land Assessment | Yield Tithe | No Asset Taxation |
| Taxation Level | Extreme Taxation | High Taxation | Low Taxation | Minimal Taxation |
| Economic System | State Guided Capitalism, Market Socialism | Command Economy | Customary Economy, Rentier Economy | Free Market Capitalism |
| Monetary System | – | Mixed Standard, Fiat Standard, Pegged Currency | – | No Standard |
| Financial System | Independent Central Bank, Central Bank Interference | Bank Nationalization | Capital Markets | No Banking System, Free Banking |
| Social Mobility | Meritocracy | Stratified Society | Serfdom, Affirmative Action | Caste System |
| Property Law | State Ownership and Leasing | Property Rights | Arbitrary Enforcement, Customary Tenure | – |
| Regulatory Structure | Command and Control | Management-Based, Responsive and Risk Based | Incentive-Based | Self-Regulation |
| Corporate Affairs | – | Royal Monopolies, Anti-Trust Regulation, Consumer Protection, State Enterprises Only | Industry Titans | Non-Interference |
| Labor Associations | – | Anti-Strike Laws, Corporatized Unions | Factory Councils | – |
| Healthcare | Universal Healthcare | Mixed-System Healthcare, National Health Service | Charity Clinics, Private Healthcare | Traditional Remedies |
| Welfare | Safety Net | Income Security, Welfare State | Universal Basic Income | Charity Only |
| Pensions | Disability Pensions, Old-Age Pensions | Public Servant Pensions | – | No Pensions |
| Policing | Dedicated Police Force | – | Private Police | Communal Policing |
| Internal Security | – | Police State, Domestic Intelligence | No Home Affairs | – |
| Research System | State Research Institutes | Academic Societies, Research Councils, Mission Oriented Research | Uninstitutionalized, Independent Scholarship | – |
| Financial Regulations | Prudential Regulations, Investment Regulations | Financial Disclosure | – | No Financial Regulations |
| Commodity Regulations | – | Quality Standards, Price Controls | No Commodity Regulations | – |
| Land Development | State Directed Development | Urban Planning, Building Codes | – | Unregulated Development |
| Bureaucracy | Managerial | Examinations | Hereditary, Venal Offices | – |
| Education System | Public Schools | Subsidized Tertiary, Universal Education | – | Informal Schooling |
| Fiscal Management (policy) | – | Balanced Budget, Steady Deficit | – | Austerity |
| Economic Development (policy) | Developmental State | Infrastructure First, Industrial Promotion | – | Laissez-Faire |
| Sociopolitical Policy (policy) | – | Paternalist, Welfare State | – | Night-Watchman State |

</details>

<details>
<summary><b>Intelligentsia</b>: free speech, schools, research, secular government and merit (31 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Governance Principles | – | Republic | Chiefdom, Council Republic, Corporate State, Social Monarchy | Theocracy |
| Distribution of Power | – | Technocracy, Census Voting, Wealth Voting | Oligarchy, Landed Voting | Single-Party State, Autocracy, Anarchy |
| Role of the Legislature | Separation of Powers | Parliamentary Government, Directoral Government | Consultative Assembly | Executive Legislation, Party-State Assembly |
| Citizenship | Cultural Exclusion |  Cosmopolitanism | National Supremacy, Subjecthood, Multiculturalism | Ethnostate |
| Religious Acceptance | Separation of Church and State, Secularism | Freedom of Conscience | State Atheism | State Religion |
| Political Parties | Non-Partisan Commissions | Secret Ballots | Harassment, Patronage Politics | Only Underground |
| Election Cycles | – | Term and Snap Elections, Term Elections | – | No Elections |
| Anti-Corruption | Independent Inquiries | Anti-Corruption Agency | – | Gifts and Graft |
| Diplomacy | Just War Doctrine | Flexible Policy, Collective Security | Jingoism | Ultramilitarism |
| Officer Composition | Professional Officers | – | Aristocratic Officers, Purchased Commissions, Politicized Officers | Military Caste |
| Migration | – | Encouraged Immigration, No Migration Controls, Regulated Migration | Quota Migration, Closed Borders | Contract Labor, Deportation |
| Colonization | Nation Building | Decolonization | Neo-Imperialism | Colonial Exploitation |
| Social Mobility | Meritocracy | Stratified Society | Estate Society | Caste System, Serfdom |
| Healthcare | Mixed-System Healthcare | Universal Healthcare, National Health Service | Charity Clinics, Private Healthcare | Traditional Remedies |
| Welfare | – | Income Security, Safety Net, Welfare State | Charity Only, Poor Laws | – |
| Policing | – | Local Police Force, Dedicated Police Force | – | Paramilitary Police, Private Police |
| Internal Security | Guaranteed Liberties | – | Domestic Intelligence | Secret Police, Police State |
| Research System | Academic Societies, Research Councils | Independent Scholarship | Corporate Laboratories | Uninstitutionalized |
| Criminal Justice | Penal Correction | Penitentiary System, Criminal Rehabilitation | Penal Labor, Severe Punishments | Arbitrary Justice, Political Incarceration |
| Judicial Composition | Adversarial | Inquisitive, Restorative | Customary | Religious Law |
| Speech | Protected Speech | Right of Assembly | Censorship | Outlawed Dissent |
| Women's Rights | Women's Suffrage | Propertied Women, Women in the Workplace, Gender Equality | Legal Guardianship | Enforced Patriarchy |
| Child Growth | Compulsory Secondary School | Compulsory Primary School, Compulsory Tertiary Education | – | Child Soldiers Allowed, Child Labor Allowed |
| Slavery | Slavery Banned | Gradual Emancipation | Legacy Slavery | Slave Trade, Colonial Slavery |
| Drug Regulations | Controlled Substances | Safe Injection Sites | Total Prohibition, Alcohol Banned | – |
| Weapon Ownership | Gun Control | Firearm Licensing | Unregulated Firearms, Mandatory Ownership | Gun Handouts |
| Bureaucracy | Examinations | Managerial | Patronage | Hereditary, Venal Offices |
| Education System | Subsidized Tertiary, Universal Education | Public Schools | Religious Schools | Informal Schooling |
| Economic Development (policy) | – | Infrastructure First, Industrial Promotion | Laissez-Faire | – |
| Sociopolitical Policy (policy) | – | Welfare State | Order First | – |
| Military Readiness (policy) | – | Demobilised, Peacetime | Rearmament | Total War |

</details>

<details>
<summary><b>Tribalists</b>: local rule, customary law and land held in common (27 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Governance Principles | Chiefdom | – | Republic, Corporate State | Council Republic, AI Governance |
| Distribution of Power | – | Oligarchy, Direct Democracy | Single-Party State, Technocracy, Wealth Voting, Census Voting, Universal Suffrage | – |
| Role of the Legislature | Consultative Assembly | – | Separation of Powers, Parliamentary Government, Rationalized Parliament, Party-State Assembly | – |
| Centralization | Decentralized, Fragmented | Confederation | Devolved | Centralized |
| Citizenship | – | Subjecthood, National Supremacy, Ethnostate | Racial Segregation, Cosmopolitanism | Multiculturalism |
| Religious Acceptance | – | State Religion, Freedom of Conscience | Separation of Church and State | Secularism, State Atheism |
| Diplomacy | Armed Neutrality | – | Ideological Interventionism, Collective Security, Pacifism | – |
| Army Model | Feudal Levies | National Militia | Professional Army, Private Military | Abolished Army |
| Conscription Model | – | Inherited Service, No Conscription | Impressment | Service by Requirement, Scraping the Barrel |
| Colonization | Decolonization | No Colonial Affairs | Nation Building, Neo-Imperialism | Frontier Colonization, Colonial Resettlement, Colonial Exploitation |
| Taxation Level | Minimal Taxation | Low Taxation | Moderate Taxation | High Taxation, Extreme Taxation |
| Economic System | Customary Economy | Agrarian Economy | Rentier Economy, Free Market Capitalism | Extraction Economy, State Guided Capitalism, Command Economy |
| Monetary System | No Standard | – | Mixed Standard, Pegged Currency | Fiat Standard |
| Financial System | No Banking System | – | Commercial Banking, Free Banking, Independent Central Bank, Central Bank Interference, Bank Nationalization | Capital Markets |
| Social Mobility | – | Caste System, Estate Society | Serfdom, Meritocracy, Affirmative Action | – |
| Property Law | Customary Tenure | Cooperative Ownership | – | State Ownership and Leasing, Property Rights, Intellectual Property Protections |
| Healthcare | Traditional Remedies | – | Private Healthcare, Mixed-System Healthcare, Universal Healthcare | National Health Service |
| Policing | Communal Policing | – | Dedicated Police Force, Private Police | Paramilitary Police |
| Internal Security | No Home Affairs | – | Regional Bailiffs, National Guard, Domestic Intelligence | Secret Police, Police State |
| Judicial Composition | Customary, Restorative | Religious Law | Adversarial | Inquisitive |
| Women's Rights | Enforced Patriarchy | Legal Guardianship | Propertied Women, Women's Suffrage, Gender Equality | Gender Equity |
| Drug Regulations | Traditional Substances Only | – | Total Prohibition, Alcohol Banned, Controlled Substances, Safe Injection Sites | – |
| Weapon Ownership | Unregulated Firearms | Gun Handouts | Firearm Licensing, Gun Control | Military and Security Only |
| Environmental Protection | Nature Conservation | Forest Protection, Pollution Controls | No Environmental Laws | – |
| Bureaucracy | – | Hereditary | Venal Offices, Appointments | Examinations, Managerial |
| Education System | Informal Schooling | – | Elite Schools, Private Schools, Public Schools, Subsidized Tertiary | Universal Education |
| Industrial Policy | – | No Focus, Agriculture Focus | Light Industry Focus | Extraction Focus, Heavy Industry Focus |
| Economic Development (policy) | – | Laissez-Faire | Industrial Promotion | Developmental State |
| Sociopolitical Policy (policy) | – | Night-Watchman State, Paternalist | – | Order First |

</details>

<details>
<summary><b>Clergy</b>: the state church, church schools, charity and a weekly rest day (20 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Governance Principles | Theocracy | Monarchy | – | Council Republic, AI Governance |
| Religious Acceptance | State Religion | Freedom of Conscience | Separation of Church and State | Secularism, State Atheism |
| Diplomacy | Just War Doctrine | Collective Security, Pacifism | Jingoism | Ultramilitarism |
| Economic System | – | Customary Economy, Agrarian Economy | Market Socialism | Command Economy |
| Social Mobility | – | Estate Society, Stratified Society | Caste System, Serfdom | – |
| Work Hours | Weekly Rest Day | Work Week Limitations, Parental Leave | No Work Time Limit, Voluntary Work | – |
| Healthcare | Charity Clinics | Mixed-System Healthcare | National Health Service | – |
| Welfare | Charity Only | Poor Laws | Welfare State | Universal Basic Income |
| Research System | – | Uninstitutionalized, Independent Scholarship, Academic Societies | – | – |
| Judicial Composition | Religious Law | Customary, Restorative | Adversarial | – |
| Speech | Socially Regulated | Censorship | Protected Speech | – |
| Women's Rights | Legal Guardianship | Enforced Patriarchy | Women in the Workplace, Women's Suffrage | Gender Equity, Gender Equality |
| Child Growth | – | – | Child Soldiers Allowed | – |
| Drug Regulations | – | Traditional Substances Only, Controlled Substances | – | Safe Injection Sites, Drug Legalization |
| Education System | Religious Schools | Informal Schooling, Elite Schools | Public Schools, Subsidized Tertiary, Universal Education | – |
| Sociopolitical Policy (policy) | Paternalist | – | Night-Watchman State | – |

</details>

<details>
<summary><b>Army</b>: a professional army, conscription, its own officers, and order at home (17 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Centralization | – | Devolved, Centralized | Fragmented | Decentralized |
| Diplomacy | Jingoism | Ultramilitarism, Ideological Interventionism, Flexible Policy | – | Pacifism |
| Army Model | Professional Army | – | National Militia, Private Military | Feudal Levies, Abolished Army |
| Conscription Model | Service by Requirement | Limited Conscription, Scraping the Barrel | – | No Conscription |
| Officer Composition | Professional Officers | Military Caste, Aristocratic Officers | Purchased Commissions | Politicized Officers, Elected Officers |
| Trade | Strategic Controls | Protectionism | – | – |
| Taxation Level | – | High Taxation, Extreme Taxation | Minimal Taxation, Low Taxation | – |
| Pensions | Military Pensions, Public Servant Pensions, Old Age Pensions, Disability Pensions | – | No Pensions | – |
| Policing | Paramilitary Police | Dedicated Police Force | Communal Policing, Private Police | – |
| Internal Security | – | National Guard, Domestic Intelligence, Secret Police | No Home Affairs | Guaranteed Liberties |
| Research System | Mission Oriented Research | State Research Institutes | – | – |
| Speech | – | Outlawed Dissent, Censorship | Right of Assembly, Protected Speech | – |
| Weapon Ownership | – | Military and Security Only, Firearm Licensing, Mandatory Ownership | Unregulated Firearms, Gun Handouts | – |
| Industrial Policy | Heavy Industry Focus | Extraction Focus | Services Focus | – |
| Fiscal Management (policy) | – | Steady Deficit, Expansionary | Debt Reduction | Austerity |
| Economic Development (policy) | Industrial Promotion | Infrastructure First, Developmental State | – | – |
| Sociopolitical Policy (policy) | – | Order First | Night-Watchman State, Welfare State | – |
| Military Readiness (policy) | Rearmament | Armed Peace, Total War | Peacetime | Demobilised |

</details>

<details>
<summary><b>Navy</b>: a capital fleet, colonies and military spending (10 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Diplomacy | Jingoism | Ideological Interventionism, Flexible Policy | Armed Neutrality | Pacifism |
| Conscription Model | – | Impressment, Limited Conscription, Service by Requirement | No Conscription, Scraping the Barrel | – |
| Officer Composition | Professional Officers | Aristocratic Officers | Purchased Commissions | Politicized Officers, Elected Officers |
| Navy Model | Capital Fleet | Diplomatic Fleet, Raiding Fleet | Merchant Fleet | No Permanent Navy |
| Trade | – | – | – | Autarky |
| Colonization | – | Indirect Colonization, Colonial Resettlement, Colonial Exploitation | No Colonial Affairs | Decolonization |
| Taxation Level | – | High Taxation, Extreme Taxation | Minimal Taxation, Low Taxation | – |
| Pensions | Military Pensions, Public Servant Pensions, Old Age Pensions, Disability Pensions | – | No Pensions | – |
| Research System | Mission Oriented Research | State Research Institutes | – | – |
| Industrial Policy | Heavy Industry Focus | – | Agriculture Focus | – |
| Fiscal Management (policy) | – | Steady Deficit, Expansionary | Debt Reduction | Austerity |
| Economic Development (policy) | – | Infrastructure First, Industrial Promotion | – | – |
| Military Readiness (policy) | Rearmament | Armed Peace | Peacetime | Demobilised |

</details>

<details>
<summary><b>Securocrats</b>: police, spies, censorship and strong central rule (20 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Distribution of Power | Single-Party State | Autocracy, Oligarchy, Technocracy, AI Governance | Universal Suffrage | Direct Democracy, Anarchy |
| Role of the Legislature | Party-State Assembly | Executive Legislation, Consultative Assembly, Rationalized Parliament | Separation of Powers, Parliamentary Government | Directoral Government |
| Centralization | Centralized | – | Fragmented, Confederation | Decentralized |
| Political Parties | Only Underground, Harassment | Patronage Politics | Secret Ballots | Non-Partisan Commissions |
| Election Cycles | No Elections | – | Term Elections | – |
| Anti-Corruption | – | Anti-Corruption Agency | Independent Inquiries | – |
| Diplomacy | – | Ultramilitarism, Jingoism, Ideological Interventionism, Flexible Policy | Collective Security | Pacifism |
| Army Model | – | Professional Army | Feudal Levies, National Militia | Abolished Army |
| Officer Composition | Politicized Officers | Military Caste, Professional Officers | Purchased Commissions | Elected Officers |
| Foreign Direct Investment | – | Foreign Investment Banned, Capital Controls, Regulated Foreign Investment | FDI Encouraged | Foreign Concessions |
| Migration | – | Regulated Migration, Quota Migration, Closed Borders, Deportation | Encouraged Immigration | No Borders, No Migration Controls |
| Labor Associations | Corporatized Unions | Combination Acts, Anti-Strike Laws | Right To Associate, Union Protections | Factory Councils |
| Policing | Paramilitary Police | Dedicated Police Force | Private Police | Communal Policing |
| Internal Security | Secret Police, Police State | Domestic Intelligence | Regional Bailiffs | No Home Affairs, Guaranteed Liberties |
| Criminal Justice | Political Incarceration | Penal Labor, Severe Punishments | Penal Correction | Criminal Rehabilitation |
| Judicial Composition | Inquisitive | – | Customary, Adversarial | Restorative |
| Speech | Outlawed Dissent | Censorship | Socially Regulated | Right of Assembly, Protected Speech |
| Drug Regulations | – | Total Prohibition, Controlled Substances | – | Drug Legalization, Safe Injection Sites |
| Weapon Ownership | Military and Security Only | Firearm Licensing, Gun Control | Mandatory Ownership | Unregulated Firearms, Gun Handouts |
| Bureaucracy | Appointments | Managerial | Hereditary, Venal Offices | – |
| Sociopolitical Policy (policy) | Order First | Paternalist | Welfare State | Night-Watchman State |
| Military Readiness (policy) | – | Armed Peace, Rearmament | – | Demobilised |

</details>

<details>
<summary><b>Capitalists</b>: free markets, private banks, sound money, weak unions and light regulation (36 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Governance Principles | – | – | Chiefdom, Theocracy, Corporate State, Social Monarchy | Council Republic |
| Distribution of Power | Wealth Voting | Oligarchy, Landed Voting | Single-Party State, Autocracy, Universal Suffrage | Direct Democracy, Anarchy |
| Role of the Legislature | – | Separation of Powers, Parliamentary Government, Rationalized Parliament | Executive Legislation | Party-State Assembly |
| Political Parties | Patronage Politics | Non-Secret Ballots | Only Underground, Non-Partisan Commissions | – |
| Army Model | Private Military | Professional Army | Feudal Levies, Abolished Army | – |
| Navy Model | Merchant Fleet | Diplomatic Fleet | Raiding Fleet, No Permanent Navy | – |
| Trade | Free Trade | Export Oriented, Protectionism | Mercantilism, Strategic Controls | Autarky, State Controlled Trade |
| Foreign Direct Investment | – | FDI Encouraged | Foreign Investment Banned, Capital Controls, Foreign Concessions | – |
| Migration | Encouraged Immigration, Contract Labor | No Migration Controls | Quota Migration | Closed Borders, Deportation |
| Colonization | Colonial Exploitation, Neo-Imperialism | Frontier Colonization, Indirect Colonization | No Colonial Affairs, Decolonization | – |
| Personal Taxation | No Personal Taxation, Poll Taxation | Proportional | Graduated | Profit Expropriation |
| Asset Taxation | – | No Asset Taxation, Yield Tithe, Land Assessment | – | Wealth Tax |
| Taxation Level | Low Taxation | Minimal Taxation | – | High Taxation, Extreme Taxation |
| Economic System | Free Market Capitalism | Rentier Economy, State Guided Capitalism | Market Socialism, Customary Economy, Agrarian Economy | Command Economy |
| Monetary System | Single Commodity Standard | Dual Commodity Standard, Pegged Currency | Fiat Standard | No Standard |
| Financial System | Capital Markets | Commercial Banking, Independent Central Bank | Central Bank Interference | No Banking System, Bank Nationalization |
| Property Law | Intellectual Property Protections | Property Rights | Customary Tenure | Arbitrary Enforcement, State Ownership and Leasing, Cooperative Ownership |
| Regulatory Structure | Self-Regulation | Incentive-Based | Management-Based, Responsive and Risk Based | Command and Control |
| Corporate Affairs | Industry Titans | Non-Interference | Royal Monopolies, Consumer Protection | Stakeholder Corporations, State Enterprises Only |
| Labor Associations | Combination Acts | Anti-Strike Laws | Guild System, Union Protections | Factory Councils |
| Work Hours | No Work Time Limit | Weekly Rest Day | Right To Rest, Parental Leave | Voluntary Work |
| Worker Protections | No Worker Protections | Workplace Safety Standards | Employment Security | Offshoring Protections, Automation Protections |
| Healthcare | Private Healthcare | Charity Clinics | Traditional Remedies, Universal Healthcare | National Health Service |
| Welfare | Poor Laws | Charity Only | Safety Net | Welfare State, Universal Basic Income |
| Pensions | No Pensions | Military Pensions | Old-Age Pensions | Disability Pensions |
| Policing | Private Police | Dedicated Police Force | Communal Policing | – |
| Research System | Corporate Laboratories | Mission Oriented Research, Independent Scholarship, Academic Societies | Uninstitutionalized, State Research Institutes | – |
| Child Growth | Child Labor Allowed | Restricted Child Labor, Child Soldiers Allowed | Compulsory Secondary School | Compulsory Tertiary Education |
| Insolvency Law | Debt Restructuring | Bankruptcy Discharge | – | – |
| Financial Regulations | No Financial Regulations | Usury Laws | Prudential Regulations | Investment Regulations |
| Commodity Regulations | No Commodity Regulations | Quality Standards | – | Price Controls, Production Quotas |
| Environmental Protection | – | No Environmental Laws, Forest Protection | Pollution Controls, Emission Controls | Net Zero, Industry Bans |
| Land Development | – | Unregulated Development, Urban Planning | Municipal Zoning, State Directed Development | Growth Controls |
| Bureaucracy | – | Patronage, Appointments, Managerial | Hereditary | – |
| Education System | Private Schools | Elite Schools | Informal Schooling | Universal Education |
| Industrial Policy | – | No Focus, Light Industry Focus, Heavy Industry Focus, Services Focus | Agriculture Focus | – |
| Fiscal Management (policy) | Balanced Budget | Austerity, Debt Reduction | Steady Deficit, Expansionary | – |
| Economic Development (policy) | Laissez-Faire | Infrastructure First, Industrial Promotion | – | – |
| Sociopolitical Policy (policy) | Night-Watchman State | Order First | – | Welfare State |
| Military Readiness (policy) | – | Peacetime, Armed Peace | Demobilised | Total War |

</details>

<details>
<summary><b>Entrepreneurs</b>: open markets, no big monopolies, education and low taxes (28 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Distribution of Power | Census Voting | Technocracy, Wealth Voting | Autocracy, Oligarchy, Direct Democracy | Single-Party State, Anarchy |
| Role of the Legislature | – | Separation of Powers, Parliamentary Government, Directoral Government | Consultative Assembly | Executive Legislation, Party-State Assembly |
| Political Parties | – | Non-Secret Ballots, Secret Ballots, Non-Partisan Commissions | Only Underground, Harassment, Patronage Politics | – |
| Anti-Corruption | Anti-Corruption Agency | Independent Inquiries | – | Gifts and Graft |
| Trade | Export Oriented | Protectionism, Free Trade | Autarky, Mercantilism | State Controlled Trade |
| Foreign Direct Investment | – | Regulated Foreign Investment, FDI Encouraged | – | Foreign Concessions |
| Migration | – | No Migration Controls, Encouraged Immigration | Quota Migration | Closed Borders, Deportation |
| Personal Taxation | No Personal Taxation | Proportional | Class-Based, Graduated | Profit Expropriation |
| Asset Taxation | – | No Asset Taxation, Land Assessment | – | Wealth Tax |
| Taxation Level | Minimal Taxation | Low Taxation | – | High Taxation, Extreme Taxation |
| Economic System | Free Market Capitalism | State Guided Capitalism | Agrarian Economy, Extraction Economy, Market Socialism | Customary Economy, Rentier Economy, Command Economy |
| Monetary System | – | Single Commodity Standard, Dual Commodity Standard, Mixed Standard | No Standard | – |
| Financial System | Capital Markets | Commercial Banking, Independent Central Bank | Bank Nationalization | No Banking System |
| Social Mobility | Meritocracy | Stratified Society | Estate Society | Caste System, Serfdom |
| Property Law | Intellectual Property Protections | Property Rights | Cooperative Ownership | Arbitrary Enforcement, State Ownership and Leasing |
| Regulatory Structure | Self-Regulation | Performance-Based | Responsive and Risk Based | Command and Control, Management-Based |
| Corporate Affairs | Anti-Trust Regulation | Non-Interference | Stakeholder Corporations | Royal Monopolies, Industry Titans, State Enterprises Only |
| Labor Associations | – | Combination Acts, Anti-Strike Laws | Union Protections, Corporatized Unions | Guild System, Factory Councils |
| Work Hours | No Work Time Limit | Weekly Rest Day | Right To Rest, Parental Leave | Voluntary Work |
| Worker Protections | No Worker Protections | Workplace Safety Standards | Employment Security, Offshoring Protections | Automation Protections |
| Welfare | – | Charity Only | Universal Basic Income | Welfare State |
| Research System | Independent Scholarship | Corporate Laboratories, Research Councils | Uninstitutionalized, State Research Institutes | – |
| Insolvency Law | Debt Restructuring | Bankruptcy Discharge | – | Peonage, Debtor's Prison |
| Financial Regulations | – | No Financial Regulations, Financial Disclosure | Investment Regulations | – |
| Land Development | – | Unregulated Development, Building Codes | State Directed Development | Growth Controls |
| Bureaucracy | – | Managerial, Examinations | Patronage | Hereditary, Venal Offices |
| Education System | Subsidized Tertiary | Private Schools, Public Schools | Elite Schools | – |
| Industrial Policy | Light Industry Focus | No Focus, Services Focus | Agriculture Focus, Extraction Focus | – |
| Fiscal Management (policy) | – | Debt Reduction, Balanced Budget | – | – |
| Economic Development (policy) | Laissez-Faire | Infrastructure First | – | Developmental State |
| Sociopolitical Policy (policy) | Night-Watchman State | – | Paternalist, Welfare State | – |

</details>

<details>
<summary><b>Laborists</b>: unions, wages, work hours, welfare and the vote (34 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Governance Principles | – | Republic, Council Republic | Chiefdom, Monarchy, Theocracy, AI Governance | – |
| Distribution of Power | Universal Suffrage | Census Voting, Direct Democracy | Single-Party State, Technocracy | Autocracy, Oligarchy, Landed Voting |
| Political Parties | Secret Ballots | Non-Partisan Commissions | Patronage Politics | Only Underground, Harassment |
| Election Cycles | – | – | – | No Elections |
| Trade | – | Protectionism | Autarky, Mercantilism | Free Trade |
| Migration | Quota Migration, Closed Borders | Regulated Migration | No Borders, Encouraged Immigration, No Migration Controls | Contract Labor |
| Personal Taxation | Graduated | Profit Expropriation | Class-Based | Poll Taxation |
| Asset Taxation | Wealth Tax | Property Valuation | No Asset Taxation, Yield Tithe | – |
| Taxation Level | – | Moderate Taxation, High Taxation | Minimal Taxation, Extreme Taxation | – |
| Economic System | Market Socialism | State Guided Capitalism, Command Economy | Customary Economy, Agrarian Economy, Free Market Capitalism | Extraction Economy, Rentier Economy |
| Social Mobility | – | Meritocracy, Affirmative Action | Estate Society | Caste System, Serfdom |
| Property Law | Cooperative Ownership | State Ownership and Leasing | Property Rights, Intellectual Property Protections | Arbitrary Enforcement |
| Corporate Affairs | Stakeholder Corporations |Consumer Protection, State Enterprises Only | Non-Interference | Royal Monopolies, Industry Titans |
| Labor Associations | Union Protections | Right To Associate, Factory Councils, Guild System | Anti-Strike Laws, Corporatized Unions | Combination Acts |
| Work Hours | Parental Leave | Right To Rest, Voluntary Work | Weekly Rest Day | No Work Time Limit |
| Worker Protections | Employment Security | Minimum Wage | Workplace Safety Standards | No Worker Protections |
| Healthcare | Universal Healthcare | Mixed-System Healthcare, National Health Service | Charity Clinics | Traditional Remedies, Private Healthcare |
| Welfare | Safety Net, Welfare State | Income Security | Charity Only | Poor Laws |
| Pensions | Disability Pensions | Old-Age Pensions | Military Pensions | No Pensions |
| Policing | – | Communal Policing, Local Police Force | – | Paramilitary Police, Private Police |
| Internal Security | Guaranteed Liberties | – | National Guard, Domestic Intelligence | Secret Police, Police State |
| Housing | Social Housing | Housing Projects, State Housing | No Public Housing | – |
| Speech | Right of Assembly | Protected Speech | Censorship | Outlawed Dissent |
| Child Growth | Compulsory Primary School | Restricted Child Labor, Compulsory Secondary School | Child Labor Allowed | Child Soldiers Allowed |
| Slavery | – | Slavery Banned | Legacy Slavery, Slave Trade, Colonial Slavery | – |
| Insolvency Law | Bankruptcy Discharge | Debt Restructuring | Creditor Liquidation, Debtors' Prison | Peonage |
| Financial Regulations | – | Usury Laws, Prudential Regulations, Investment Regulations | – | No Financial Regulations |
| Commodity Regulations | Price Controls | Quality Standards | No Commodity Regulations | – |
| Education System | Universal Education | Public Schools, Subsidized Tertiary | Private Schools | Elite Schools |
| Industrial Policy | Heavy Industry Focus | Extraction Focus, Light Industry Focus | No Focus, Services Focus | – |
| Fiscal Management (policy) | Expansionary | Steady Deficit | Debt Reduction | Austerity |
| Economic Development (policy) | – | Infrastructure First, Industrial Promotion, Developmental State | – | Laissez-Faire |
| Sociopolitical Policy (policy) | Welfare State | – | Order First | Night-Watchman State |
| Military Readiness (policy) | – | Demobilised, Peacetime | Rearmament | Total War |

</details>

<details>
<summary><b>Urbanists</b>: city planning, public health, schools and open borders (30 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Distribution of Power | – | Technocracy, Census Voting, Universal Suffrage | Single-Party State, Autocracy, Oligarchy | Landed Voting, Anarchy |
| Centralization | – | Devolved | Decentralized, Fragmented | – |
| Citizenship | Cosmopolitanism | Multiculturalism | Subjecthood, National Supremacy, Racial Segregation | Ethnostate |
| Religious Acceptance | – | Freedom of Conscience, Separation of Church and State, Secularism | State Religion, State Atheism | – |
| Political Parties | – | Secret Ballots, Non-Partisan Commissions | Only Underground, Harassment, Patronage Politics | – |
| Migration | Encouraged Immigration | No Migration Controls, Regulated Migration | Quota Migration, Contract Labor | Closed Borders, Deportation |
| Asset Taxation | Property Valuation | Wealth Tax, Land Assessment | – | – |
| Taxation Level | – | Moderate Taxation | High Taxation | Minimal Taxation, Extreme Taxation |
| Economic System | State Guided Capitalism | Free Market Capitalism, Market Socialism | Extraction Economy, Rentier Economy, Command Economy | Customary Economy, Agrarian Economy |
| Social Mobility | Meritocracy | Stratified Society, Affirmative Action | Estate Society | Caste System, Serfdom |
| Regulatory Structure | Responsive and Risk Based | Performance-Based | – | Self-Regulation |
| Corporate Affairs | Consumer Protection | Anti-Trust Regulation, Stakeholder Corporations | Royal Monopolies, Industry Titans, Non-Interference, State Enterprises Only | – |
| Healthcare | Universal Healthcare | Mixed-System Healthcare | Charity Clinics, Private Healthcare, Traditional Remedies | – |
| Welfare | – | Income Security, Safety Net, Welfare State | Charity Only | – |
| Policing | Dedicated Police Force | – | Communal Policing, Private Police | Paramilitary Police |
| Housing | Housing Projects, Social Housing| Housing Assistance | No Public Housing | – |
| Criminal Justice | Criminal Rehabilitation | Penitentiary System, Penal Correction | Political Incarceration, Penal Labor, Severe Punishments | Arbitrary Justice |
| Speech | – | Right of Assembly, Protected Speech | Censorship | Outlawed Dissent |
| Women's Rights | Women's Suffrage | Women in the Workplace, Gender Equality, Gender Equity | Legal Guardianship, Enforced Patriarchy | – |
| Child Growth | Compulsory Secondary School | Compulsory Primary School, Compulsory Tertiary Education | Restricted Child Labor | Child Soldiers Allowed, Child Labor Allowed |
| Drug Regulations | Safe Injection Site, Drug Legalization | Controlled Substances | Alcohol Banned | Total Prohibition |
| Weapon Ownership | Gun Control | Firearm Licensing | Mandatory Ownership | Unregulated Firearms, Gun Handouts |
| Commodity Regulations | Quality Standards | Price Controls | Production Quotas | No Commodity Regulations |
| Environmental Protection | Pollution Controls, Emission Controls | Nature Conservation, Net Zero | Industry Bans | No Environmental Laws |
| Land Development |  Growth Controls |  Municipal Zoning, State-Directed Development | Urban Planning | Unregulated Development |
| Bureaucracy | Managerial | Examinations | Patronage | Hereditary, Venal Offices |
| Education System | Subsidized Tertiary | Public Schools, Universal Education | Informal Schooling | – |
| Industrial Policy | Services Focus | Light Industry Focus | Agriculture Focus, Extraction Focus | – |
| Fiscal Management (policy) | – | Steady Deficit, Expansionary | Debt Reduction | Austerity |
| Economic Development (policy) | Infrastructure First | Industrial Promotion | Laissez-Faire | – |
| Sociopolitical Policy (policy) | Welfare State | – | Night-Watchman State | – |
| Military Readiness (policy) | Peacetime | Demobilised | Rearmament | Total War |

</details>

<details>
<summary><b>Ruralists</b>: farms, village rule, tradition, low taxes and no conscription (28 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Centralization | – | Decentralized, Fragmented, Confederation | – | Centralized |
| Citizenship | – | Ethnostate, National Supremacy, Racial Segregation | Cosmopolitanism | Multiculturalism |
| Religious Acceptance | – | State Religion, Freedom of Conscience | Secularism | State Atheism |
| Diplomacy | Armed Neutrality | Pacifism | Jingoism, Ideological Interventionism, Collective Security | Ultramilitarism |
| Army Model | National Militia | – | Professional Army, Private Military | – |
| Conscription Model | No Conscription | – | Service by Requirement | Impressment, Scraping the Barrel |
| Migration | Closed Borders | Regulated Migration, Quota Migration, Deportation | Encouraged Immigration, No Migration Controls, Contract Labor | No Borders |
| Colonization | – | No Colonial Affairs, Frontier Colonization | Colonial Exploitation, Neo-Imperialism | – |
| Personal Taxation | – | No Personal Taxation, Proportional, Graduated | Poll Taxation | Class-Based |
| Asset Taxation | – | No Asset Taxation, Wealth Tax | Yield Tithe, Land Assessment | – |
| Taxation Level | Low Taxation | Minimal Taxation | High Taxation | Extreme Taxation |
| Economic System | Agrarian Economy | Customary Economy | Extraction Economy, Rentier Economy, Free Market Capitalism | Command Economy |
| Financial System | – | No Banking System, Commercial Banking | Independent Central Bank | Capital Markets |
| Social Mobility | – | Stratified Society | Caste System, Affirmative Action | Serfdom |
| Property Law | Property Rights | Customary Tenure, Cooperative Ownership, Intellectual Property Rights | – | Arbitrary Enforcement, State Ownership and Leasing |
| Corporate Affairs | – | – | Royal Monopolies, State Enterprises Only | Industry Titans |
| Welfare | – | Charity Only, Safety Net | Poor Laws, Universal Basic Income | – |
| Policing | Local Police Force | Communal Policing | Private Police | Paramilitary Police |
| Child Growth | Child Labor Allowed | Restricted Child Labor | Compulsory Secondary School | Child Soldiers Allowed, Compulsory Tertiary Education |
| Insolvency Law | Bankruptcy Discharge | Debt Restructuring | Debtors' Prison | Peonage |
| Drug Regulations | Traditional Substances Only | – | Alcohol Banned, Drug Legalization, Safe Injection Sites | – |
| Weapon Ownership | Unregulated Firearms | Mandatory Ownership | Gun Control | Military and Security Only, Firearm Licensing |
| Financial Regulations | Usury Laws | Financial Disclosure | No Financial Regulations | – |
| Environmental Protection | – | – | Forest Protection, Nature Conservation, Net Zero, Industry Bans | – |
| Education System | – | Informal Schooling, Religious Schools, Public Schools | Private Schools, Universal Education | Elite Schools |
| Industrial Policy | Agriculture Focus | – | Heavy Industry Focus, Services Focus | – |
| Economic Development (policy) | – | Infrastructure First | Industrial Promotion, Developmental State | – |
| Sociopolitical Policy (policy) | – | Night-Watchman State, Paternalist | – | – |
| Military Readiness (policy) | – | Demobilised, Peacetime | Rearmament | Total War |

</details>

**Ideological groups**

<details>
<summary><b>Moralists</b>: religion, family, temperance and strict justice (17 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Governance Principles | Theocracy | Monarchy, Social Monarchy | – | Council Republic, AI Governance |
| Religious Acceptance | State Religion | Freedom of Conscience | – | Secularism, State Atheism |
| Anti-Corruption | – | Bribery Laws, Independent Inquiries, Anti-Corruption Agency | – | Gifts and Graft |
| Diplomacy | Just War Doctrine | Ideological Interventionism | Ultramilitarism | – |
| Colonization | Nation Building | Frontier Colonization, Indirect Colonization, Colonial Resettlement | No Colonial Affairs, Colonial Exploitation | – |
| Work Hours | Weekly Rest Day | Parental Leave | No Work Time Limit | Voluntary Work |
| Healthcare | Charity Clinics | Mixed-System Healthcare | Private Healthcare, National Health Service | – |
| Welfare | Charity Only | – | Welfare State | Universal Basic Income |
| Criminal Justice | Severe Punishments | Penal Labor, Penitentiary System | Criminal Rehabilitation | – |
| Judicial Composition | Religious Law | Customary | Restorative, Adversarial | – |
| Speech | Censorship | Socially Regulated, Outlawed Dissent | Right of Assembly | Protected Speech |
| Women's Rights | Legal Guardianship | Enforced Patriarchy, Propertied Women | Women in the Workplace, Women's Suffrage | Gender Equality, Gender Equity |
| Child Growth | Restricted Child Labor | Compulsory Primary School | Child Labor Allowed, Compulsory Tertiary Education | Child Soldiers Allowed |
| Slavery | Slavery Banned | Gradual Emancipation | Colonial Slavery | Slave Trade |
| Drug Regulations | Total Prohibition, Alcohol Banned | – | – | Drug Legalization, Safe Injection Sites |
| Financial Regulations | Usury Laws | Prudential Regulations | No Financial Regulations | – |
| Education System | Religious Schools | Private Schools | Informal Schooling, Public Schools, Universal Education | Subsidized Tertiary |
| Sociopolitical Policy (policy) | Paternalist | Order First | Night-Watchman State, Welfare State | – |

</details>

<details>
<summary><b>Patriots</b>: nation, army, navy and protected trade (19 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Centralization | – | Centralized | Fragmented, Confederation | Decentralized |
| Citizenship | National Supremacy | Ethnostate, Cultural Exclusion | Cosmopolitanism | Multiculturalism |
| Anti-Corruption | – | Bribery Laws, Independent Inquiries, Anti-Corruption Agency | Gifts and Graft | – |
| Diplomacy | Jingoism | Ultramilitarism, Flexible Policy, Just War Doctrine, Armed Neutrality | Collective Security | Pacifism |
| Army Model | Professional Army | National Militia | Feudal Levies | Private Military, Abolished Army |
| Conscription Model | Service by Requirement | Scraping the Barrel | Impressment | No Conscription |
| Officer Composition | Professional Officers | – | Military Caste, Purchased Commissions, Elected Officers | – |
| Navy Model | Capital Fleet | Raiding Fleet | – | No Permanent Navy |
| Trade | Protectionism | Autarky, Mercantilism, Strategic Controls | – | Free Trade |
| Foreign Direct Investment | Foreign Investment Banned | Capital Controls | FDI Encouraged | Foreign Concessions |
| Migration | Quota Migration | Regulated Migration, Closed Borders, Deportation | Encouraged Immigration, No Migration Controls, Contract Labor | No Borders |
| Colonization | Frontier Colonization, Colonial Resettlement | Indirect Colonization, Colonial Exploitation, Neo-Imperialism | No Colonial Affairs, Nation Building | Decolonization |
| Worker Protections | Offshoring Protections | Employment Security | – | – |
| Pensions | Military Pensions | Old-Age Pensions, Disability Pensions | No Pensions | – |
| Policing | – | Dedicated Police Force, Paramilitary Police | Communal Policing, Private Police | – |
| Internal Security | National Guard | Domestic Intelligence | Guaranteed Liberties, Police State | No Home Affairs |
| Speech | – | Socially Regulated, Censorship | Protected Speech | – |
| Weapon Ownership | Mandatory Ownership | Unregulated Firearms | Military and Security Only, Gun Control | – |
| Education System | Public Schools | Subsidized Tertiary | Informal Schooling | – |
| Sociopolitical Policy (policy) | – | Order First, Paternalist | Night-Watchman State | – |
| Military Readiness (policy) | Rearmament | Armed Peace, Total War | Peacetime | Demobilised |

</details>

<details>
<summary><b>Agrarians</b>: land for those who work it, cheap credit, votes and local rule (29 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Governance Principles | – | Republic | Theocracy, Council Republic, Corporate State, AI Governance | – |
| Distribution of Power | Universal Suffrage, Direct Democracy | Census Voting | Single-Party State, Autocracy, Wealth Voting | Oligarchy, Technocracy, Landed Voting |
| Role of the Legislature | Directoral Government | Parliamentary Government | Consultative Assembly, Crown in Council, Rationalized Parliament, Party-State Assembly | Executive Legislation |
| Centralization | – | Decentralized, Fragmented, Confederation, Devolved | – | Centralized |
| Political Parties | Secret Ballots | Non-Partisan Commissions | Harassment, Patronage Politics | Only Underground |
| Election Cycles | Term Elections | Term and Snap Elections | Snap Elections | No Elections |
| Anti-Corruption | Anti-Corruption Agency | Independent Inquiries | – | Gifts and Graft |
| Army Model | National Militia | – | Feudal Levies, Professional Army | Private Military |
| Trade | Export Oriented | Free Trade | Autarky, State Controlled Trade, Mercantilism, Protectionism | – |
| Migration | – | Encouraged Immigration, Regulated Migration | No Borders, Deportation | Contract Labor |
| Colonization | Frontier Colonization | No Colonial Affairs, Colonial Resettlement, Decolonization | Indirect Colonization, Neo-Imperialism | Colonial Exploitation |
| Personal Taxation | Graduated | Proportional | – | Poll Taxation, Class-Based |
| Asset Taxation | Wealth Tax | Property Valuation | Land Assessment | Yield Tithe |
| Taxation Level | – | Low Taxation, Moderate Taxation | High Taxation | Extreme Taxation |
| Economic System | Agrarian Economy | State Guided Capitalism, Market Socialism | Extraction Economy, Command Economy | Rentier Economy, Free Market Capitalism |
| Monetary System | Dual Commodity Standard | Mixed Standard, Fiat Standard | Pegged Currency | Single Commodity Standard |
| Financial System | Bank Nationalization | Central Bank Interference | Free Banking, Independent Central Bank | Capital Markets |
| Social Mobility | – | Meritocracy | Estate Society | Caste System, Serfdom |
| Property Law | Cooperative Ownership | Customary Tenure, Property Rights | State Ownership and Leasing, Intellectual Property Protections | Arbitrary Enforcement |
| Corporate Affairs | Anti-Trust Regulation | Consumer Protection, Stakeholder Corporations | Non-Interference | Royal Monopolies, Industry Titans |
| Labor Associations | – | Right To Associate, Union Protections, Factory Councils | Combination Acts, Anti-Strike Laws, Corporatized Unions | – |
| Welfare | – | Income Security, Safety Net, Welfare State | Charity Only | Poor Laws |
| Slavery | – | Gradual Emancipation, Slavery Banned | Slave Trade, Colonial Slavery, Legacy Slavery | – |
| Insolvency Law | Bankruptcy Discharge, Debt Restructuring | – | – | Peonage, Debtors' Prison, Creditor Liquidation |
| Financial Regulations | Usury Laws | Financial Disclosure, Prudential Regulations, Investment Regulations | – | No Financial Regulations |
| Commodity Regulations | – | Production Quotas | No Commodity Regulations | – |
| Bureaucracy | – | Examinations | Patronage, Managerial | Hereditary, Venal Offices |
| Education System | Public Schools | Subsidized Tertiary | Private Schools | Elite Schools |
| Industrial Policy | Agriculture Focus | – | Extraction Focus, Services Focus | Heavy Industry Focus |
| Fiscal Management (policy) | – | Steady Deficit, Expansionary | Debt Reduction | Austerity |
| Economic Development (policy) | Infrastructure First | – | Laissez-Faire, Industrial Promotion | – |
| Sociopolitical Policy (policy) | – | Welfare State | Order First | – |
| Military Readiness (policy) | Peacetime | Demobilised | Rearmament | Total War |

</details>

<details>
<summary><b>Anarchists</b>: no state, no police, no ranks and no bosses (32 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Governance Principles | – | Council Republic | Chiefdom, Republic | Monarchy, Theocracy, Corporate State, Social Monarchy, AI Governance |
| Distribution of Power | Direct Democracy, Anarchy | – | Census Voting | Single-Party State, Autocracy, Oligarchy, Technocracy, Landed Voting, Wealth Voting |
| Role of the Legislature | Directoral Government | – | Separation of Powers, Parliamentary Government | Executive Legislation, Consultative Assembly, Crown in Council, Rationalized Parliament, Party-State Assembly |
| Centralization | Decentralized | Fragmented, Confederation | – | Centralized |
| Citizenship | Multiculturalism | Cosmopolitanism | Cultural Exclusion | Subjecthood, Ethnostate, National Supremacy, Racial Segregation |
| Religious Acceptance | Secularism | Separation of Church and State, State Atheism | – | State Religion |
| Political Parties | – | Secret Ballots, Non-Partisan Commissions | Patronage Politics | Only Underground, Harassment |
| Diplomacy | Pacifism | – | – | Ultramilitarism, Jingoism |
| Army Model | Abolished Army | National Militia | – | Feudal Levies, Professional Army, Private Military |
| Conscription Model | No Conscription | – | Limited Conscription | Inherited Service, Impressment, Service by Requirement, Scraping the Barrel |
| Officer Composition | Elected Officers | – | Professional Officers, Politicized Officers | Military Caste, Aristocratic Officers, Purchased Commissions |
| Migration | No Borders | Encouraged Immigration, No Migration Controls | Regulated Migration | Quota Migration, Contract Labor, Closed Borders, Deportation |
| Colonization | No Colonial Affairs, Decolonization | – | Frontier Colonization, Indirect Colonization | Colonial Resettlement, Colonial Exploitation, Neo-Imperialism |
| Personal Taxation | No Personal Taxation | Profit Expropriation | Proportional, Graduated | Poll Taxation, Class-Based |
| Taxation Level | Minimal Taxation | Low Taxation | Moderate Taxation | High Taxation, Extreme Taxation |
| Economic System | – | Market Socialism | State Guided Capitalism | Extraction Economy, Rentier Economy, Free Market Capitalism, Command Economy |
| Social Mobility | – | Affirmative Action | Stratified Society | Caste System, Serfdom, Estate Society |
| Property Law | Cooperative Ownership | Customary Tenure | – | Arbitrary Enforcement, State Ownership and Leasing, Property Rights, Intellectual Property Protections |
| Corporate Affairs | – | Stakeholder Corporations | – | Royal Monopolies, Industry Titans, Non-Interference, State Enterprises Only |
| Labor Associations | Factory Councils | Right To Associate, Union Protections | Guild System | Combination Acts, Anti-Strike Laws, Corporatized Unions |
| Work Hours | Voluntary Work | Right To Rest | Weekly Rest Day | No Work Time Limit |
| Policing | Communal Policing | – | – | Dedicated Police Force, Paramilitary Police, Private Police |
| Internal Security | No Home Affairs, Guaranteed Liberties | – | – | Regional Bailiffs, National Guard, Domestic Intelligence, Secret Police, Police State |
| Criminal Justice | – | Criminal Rehabilitation | Penitentiary System | Arbitrary Justice, Political Incarceration, Penal Labor, Severe Punishments |
| Judicial Composition | Restorative | Customary | – | Inquisitive, Religious Law |
| Speech | Protected Speech | Right of Assembly | Socially Regulated | Outlawed Dissent, Censorship |
| Women's Rights | Gender Equality, Gender Equity | – | Women in the Workplace | Enforced Patriarchy, Legal Guardianship, Propertied Women |
| Slavery | Slavery Banned | – | – | Slave Trade, Colonial Slavery, Legacy Slavery |
| Insolvency Law | Bankruptcy Discharge | Debt Restructuring | – | Peonage, Debtors' Prison, Creditor Liquidation |
| Drug Regulations | Drug Legalization | Safe Injection Sites | Controlled Substances | Total Prohibition, Alcohol Banned |
| Weapon Ownership | Gun Handouts | Unregulated Firearms | Firearm Licensing | Military and Security Only, Gun Control |
| Education System | – | Informal Schooling, Universal Education | Private Schools, Public Schools | Religious Schools, Elite Schools |
| Sociopolitical Policy (policy) | – | Night-Watchman State | Paternalist | Order First |
| Military Readiness (policy) | Demobilised | Peacetime | Armed Peace | Rearmament, Total War |

</details>

<details>
<summary><b>Environmentalists</b>: nature, clean industry, peace and local democracy (17 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Distribution of Power | Direct Democracy | Technocracy, Universal Suffrage | Single-Party State, Autocracy, Oligarchy, Landed Voting, Wealth Voting | – |
| Centralization | – | Confederation, Devolved | Centralized | – |
| Political Parties | – | Secret Ballots, Non-Partisan Commissions | Only Underground, Harassment | – |
| Diplomacy | Collective Security, Pacifism | Just War Doctrine | Ideological Interventionism | Ultramilitarism, Jingoism |
| Conscription Model | – | No Conscription | Impressment, Service by Requirement | Scraping the Barrel |
| Trade | – | Strategic Controls | Free Trade | Export Oriented |
| Colonization | – | Nation Building, Decolonization | Neo-Imperialism | Frontier Colonization, Colonial Resettlement, Colonial Exploitation |
| Economic System | – | Agrarian Economy, State Guided Capitalism, Market Socialism | Rentier Economy, Free Market Capitalism, Command Economy | Extraction Economy |
| Regulatory Structure | Command and Control | Performance-Based, Responsive and Risk Based | – | Self-Regulation |
| Corporate Affairs | Consumer Protection, Stakeholder Corporations | Anti-Trust Regulation | – | Industry Titans, Non-Interference |
| Welfare | Universal Basic Income | Welfare State | Charity Only, Poor Laws | – |
| Speech | Right of Assembly | Protected Speech | Outlawed Dissent, Censorship | – |
| Weapon Ownership | Gun Control | Firearm Licensing | – | Unregulated Firearms, Mandatory Ownership, Gun Handouts |
| Commodity Regulations | – | Quality Standards, Production Quotas | – | No Commodity Regulations |
| Environmental Protection | Emission Controls, Net Zero | Nature Conservation, Pollution Controls, Industry Bans | – | No Environmental Laws |
| Land Development | Growth Controls | Urban Planning, Building Codes, Municipal Zoning | State Directed Development | Unregulated Development |
| Industrial Policy | Services Focus | Light Industry Focus | – | Extraction Focus, Heavy Industry Focus |
| Economic Development (policy) | – | – | Laissez-Faire, Developmental State | Industrial Promotion |
| Sociopolitical Policy (policy) | – | Welfare State | Night-Watchman State, Order First | – |
| Military Readiness (policy) | Demobilised | Peacetime | Armed Peace | Rearmament, Total War |

</details>

<details>
<summary><b>Communists</b>: common ownership, equality, atheism and world revolution (35 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Governance Principles | Council Republic | – | Republic, Social Monarchy | Chiefdom, Monarchy, Theocracy, Corporate State |
| Distribution of Power | Direct Democracy, Anarchy | Universal Suffrage | Technocracy, Census Voting | Autocracy, Oligarchy, Landed Voting, Wealth Voting |
| Role of the Legislature | Directoral Government | Party-State Assembly | Executive Legislation, Separation of Powers, Rationalized Parliament | Consultative Assembly, Crown in Council |
| Centralization | – | Centralized | Decentralized, Fragmented | – |
| Citizenship | Multiculturalism | Cosmopolitanism | Cultural Exclusion | Subjecthood, Ethnostate, National Supremacy, Racial Segregation |
| Religious Acceptance | State Atheism | Secularism | Freedom of Conscience | State Religion |
| Political Parties | – | Secret Ballots, Non-Partisan Commissions | Patronage Politics | Only Underground, Harassment |
| Diplomacy | Ideological Interventionism | – | Ultramilitarism | Jingoism |
| Army Model | National Militia | – | Professional Army | Feudal Levies, Private Military |
| Trade | State Controlled Trade | Autarky, Strategic Controls | Mercantilism, Export Oriented | Free Trade |
| Foreign Direct Investment | Foreign Investment Banned, Capital Controls | – | FDI Encouraged | Foreign Concessions |
| Migration | No Borders | Encouraged Immigration, No Migration Controls | Quota Migration | Contract Labor, Closed Borders, Deportation |
| Colonization | Decolonization | No Colonial Affairs, Nation Building | Frontier Colonization, Indirect Colonization | Colonial Resettlement, Colonial Exploitation, Neo-Imperialism |
| Personal Taxation | Profit Expropriation | Graduated | Proportional | Poll Taxation, Class-Based |
| Asset Taxation | Wealth Tax | – | No Asset Taxation, Land Assessment | Yield Tithe |
| Taxation Level | – | High Taxation, Extreme Taxation | Minimal Taxation, Low Taxation | – |
| Economic System | Command Economy | Market Socialism | Customary Economy, Agrarian Economy, State Guided Capitalism | Extraction Economy, Rentier Economy, Free Market Capitalism |
| Financial System | Bank Nationalization | – | Commercial Banking, Independent Central Bank | Free Banking, Capital Markets |
| Social Mobility | Affirmative Action | – | – | Caste System, Serfdom, Estate Society, Stratified Society |
| Property Law | Cooperative Ownership | State Ownership and Leasing | Arbitrary Enforcement | Property Rights, Intellectual Property Protections |
| Corporate Affairs | State Enterprises Only | Stakeholder Corporations | Anti-Trust Regulation | Royal Monopolies, Industry Titans, Non-Interference |
| Labor Associations | Factory Councils | Right To Associate, Union Protections | Corporatized Unions | Guild System, Combination Acts, Anti-Strike Laws |
| Work Hours | Voluntary Work | Right To Rest, Parental Leave | Weekly Rest Day | No Work Time Limit |
| Worker Protections | Employment Security | Minimum Wage, Offshoring Protections | Workplace Safety Standards | No Worker Protections |
| Healthcare | National Health Service | Universal Healthcare | Traditional Remedies, Charity Clinics, Mixed-System Healthcare | Private Healthcare |
| Welfare | Universal Basic Income | Welfare State | Income Security | Charity Only, Poor Laws |
| Pensions | Disability Pensions | Old-Age Pensions | No Pensions, Military Pensions, Public Servant Pensions | – |
| Housing | State Housing | Social Housing | Housing Assistance | No Public Housing |
| Women's Rights | Gender Equality, Gender Equity | – | – | Enforced Patriarchy, Legal Guardianship, Propertied Women |
| Child Growth | Compulsory Secondary School, Compulsory Tertiary Education | Compulsory Primary School | Restricted Child Labor | Child Soldiers Allowed, Child Labor Allowed |
| Slavery | Slavery Banned | – | – | Slave Trade, Colonial Slavery, Legacy Slavery |
| Insolvency Law | – | Bankruptcy Discharge, Debt Restructuring | – | Peonage, Debtors' Prison, Creditor Liquidation |
| Commodity Regulations | Production Quotas | Price Controls | – | No Commodity Regulations |
| Bureaucracy | – | Examinations | Patronage | Hereditary, Venal Offices |
| Education System | Universal Education | Public Schools, Subsidized Tertiary | Informal Schooling | Religious Schools, Elite Schools, Private Schools |
| Economic Development (policy) | – | Developmental State | – | Laissez-Faire |
| Sociopolitical Policy (policy) | – | Welfare State | Order First, Paternalist | Night-Watchman State |
| Military Readiness (policy) | – | Demobilised | Rearmament, Total War | – |

</details>

<details>
<summary><b>Vanguard Socialists</b>: one party, a command economy and a strong state (36 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Governance Principles | Council Republic | – | Republic, Social Monarchy | Chiefdom, Monarchy, Theocracy, Corporate State |
| Distribution of Power | Single-Party State | Technocracy | Autocracy, Universal Suffrage, Direct Democracy | Oligarchy, Landed Voting, Wealth Voting, Census Voting, Anarchy |
| Role of the Legislature | Party-State Assembly | Executive Legislation | Consultative Assembly, Directoral Government | Crown in Council, Separation of Powers, Parliamentary Government |
| Centralization | Centralized | – | Confederation | Decentralized, Fragmented |
| Citizenship | Cosmopolitanism | Multiculturalism | Subjecthood, National Supremacy | Ethnostate, Racial Segregation |
| Religious Acceptance | State Atheism | Secularism | Freedom of Conscience | State Religion |
| Election Cycles | No Elections | – | Term and Snap Elections, Term Elections | – |
| Diplomacy | Ideological Interventionism | Ultramilitarism | Jingoism, Just War Doctrine, Pacifism | – |
| Army Model | Professional Army | – | – | Feudal Levies, Private Military, Abolished Army |
| Officer Composition | Politicized Officers | – | Elected Officers | Military Caste, Aristocratic Officers, Purchased Commissions |
| Trade | State Controlled Trade | Autarky, Protectionism, Strategic Controls | Export Oriented | Free Trade |
| Foreign Direct Investment | Foreign Investment Banned, Capital Controls | – | FDI Encouraged | Foreign Concessions |
| Colonization | Nation Building, Decolonization | – | Indirect Colonization, Colonial Resettlement, Neo-Imperialism | Colonial Exploitation |
| Personal Taxation | Profit Expropriation | Graduated | No Personal Taxation, Class-Based, Proportional | Poll Taxation |
| Asset Taxation | Wealth Tax | – | No Asset Taxation | Yield Tithe |
| Economic System | Command Economy | – | Agrarian Economy, Extraction Economy | Customary Economy, Rentier Economy, Free Market Capitalism |
| Financial System | Bank Nationalization | Central Bank Interference | No Banking System, Commercial Banking, Independent Central Bank | Free Banking, Capital Markets |
| Social Mobility | – | Meritocracy, Affirmative Action | Stratified Society | Caste System, Serfdom, Estate Society |
| Property Law | State Ownership and Leasing | Cooperative Ownership | Customary Tenure | Property Rights, Intellectual Property Protections |
| Corporate Affairs | State Enterprises Only | – | Royal Monopolies, Anti-Trust Regulation | Industry Titans, Non-Interference |
| Labor Associations | Corporatized Unions | Union Protections | Anti-Strike Laws | Guild System, Combination Acts |
| Work Hours | – | Work Week Limitations, Right To Rest | No Work Time Limit, Voluntary Work | – |
| Worker Protections | Employment Security | Minimum Wage, Offshoring Protections | Automation Protections | No Worker Protections |
| Healthcare | National Health Service | Universal Healthcare | Charity Clinics, Mixed-System Healthcare | Traditional Remedies, Private Healthcare |
| Welfare | Welfare State | Safety Net | Charity Only, Universal Basic Income | Poor Laws |
| Policing | Paramilitary Police | Dedicated Police Force | Communal Policing, Local Police Force | Private Police |
| Internal Security | Secret Police | Domestic Intelligence, Police State | Regional Bailiffs | No Home Affairs, Guaranteed Liberties |
| Housing | State Housing | Housing Projects, Social Housing | Housing Assistance | No Public Housing |
| Research System | Mission Oriented Research, State Research Institutes | – | Uninstitutionalized | Independent Scholarship, Corporate Laboratories |
| Speech | Outlawed Dissent | Censorship | Socially Regulated, Right of Assembly | Protected Speech |
| Women's Rights | Gender Equality | Women in the Workplace, Women's Suffrage | Propertied Women | Enforced Patriarchy, Legal Guardianship |
| Slavery | Slavery Banned | – | – | Slave Trade, Colonial Slavery, Legacy Slavery |
| Commodity Regulations | Production Quotas | Price Controls | – | No Commodity Regulations |
| Bureaucracy | Appointments | Patronage, Managerial | – | Hereditary, Venal Offices |
| Education System | Public Schools | Subsidized Tertiary, Universal Education | Elite Schools | Informal Schooling, Religious Schools, Private Schools |
| Industrial Policy | Heavy Industry Focus | Extraction Focus | Agriculture Focus, Services Focus | No Focus |
| Fiscal Management (policy) | – | Steady Deficit, Expansionary | Austerity | – |
| Economic Development (policy) | Developmental State | Industrial Promotion | – | Laissez-Faire |
| Sociopolitical Policy (policy) | Welfare State | Order First | – | Night-Watchman State |
| Military Readiness (policy) | – | Armed Peace, Rearmament, Total War | Demobilised | – |

</details>

<details>
<summary><b>Collectivist Socialists</b>: common ownership through the ballot box, unions and welfare (34 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Governance Principles | Council Republic | Republic | Chiefdom, Monarchy, AI Governance | Theocracy, Corporate State |
| Distribution of Power | Universal Suffrage | Direct Democracy | Technocracy | Single-Party State, Autocracy, Oligarchy, Landed Voting, Wealth Voting |
| Role of the Legislature | Parliamentary Government | Directoral Government | Party-State Assembly | Executive Legislation, Consultative Assembly, Crown in Council |
| Citizenship | Cosmopolitanism | Multiculturalism | National Supremacy | Subjecthood, Ethnostate, Racial Segregation |
| Religious Acceptance | Secularism | Separation of Church and State | – | State Religion |
| Political Parties | Secret Ballots | Non-Partisan Commissions | Patronage Politics | Only Underground, Harassment |
| Election Cycles | – | Term and Snap Elections, Term Elections | – | No Elections |
| Diplomacy | Collective Security | Just War Doctrine, Pacifism | – | Ultramilitarism, Jingoism |
| Army Model | National Militia | Abolished Army | Feudal Levies, Professional Army | Private Military |
| Migration | – | No Borders, Encouraged Immigration, No Migration Controls, Regulated Migration | Quota Migration | Contract Labor, Closed Borders, Deportation |
| Colonization | Decolonization | No Colonial Affairs, Nation Building | Colonial Resettlement | Colonial Exploitation, Neo-Imperialism |
| Personal Taxation | Graduated | Profit Expropriation | – | Poll Taxation, Class-Based |
| Asset Taxation | Wealth Tax | Property Valuation | – | No Asset Taxation, Yield Tithe |
| Taxation Level | High Taxation | Moderate Taxation | Low Taxation | Minimal Taxation |
| Economic System | Market Socialism | State Guided Capitalism, Command Economy | Customary Economy, Agrarian Economy | Extraction Economy, Rentier Economy, Free Market Capitalism |
| Financial System | Bank Nationalization | Central Bank Interference | Commercial Banking | Free Banking, Capital Markets |
| Social Mobility | Affirmative Action | Meritocracy | Stratified Society | Caste System, Serfdom, Estate Society |
| Property Law | Cooperative Ownership | State Ownership and Leasing | Property Rights, Intellectual Property Protections | Arbitrary Enforcement |
| Corporate Affairs | Stakeholder Corporations | Anti-Trust Regulation, Consumer Protection, State Enterprises Only | – | Royal Monopolies, Industry Titans, Non-Interference |
| Labor Associations | Union Protections, Factory Councils | Right To Associate | Guild System, Corporatized Unions | Combination Acts, Anti-Strike Laws |
| Work Hours | Right To Rest | Work Week Limitations, Parental Leave, Voluntary Work | Weekly Rest Day | No Work Time Limit |
| Worker Protections | Minimum Wage, Employment Security | Workers' Compensation, Offshoring Protections, Automation Protections | – | No Worker Protections |
| Healthcare | Universal Healthcare, National Health Service | – | Charity Clinics | Traditional Remedies, Private Healthcare |
| Welfare | Welfare State | Safety Net, Universal Basic Income | – | Charity Only, Poor Laws |
| Pensions | Old-Age Pensions, Disability Pensions | – | Military Pensions, Public Servant Pensions | No Pensions |
| Internal Security | Guaranteed Liberties | – | Domestic Intelligence | Secret Police, Police State |
| Housing | Social Housing | Housing Projects, State Housing | – | No Public Housing |
| Speech | Right of Assembly | Protected Speech | – | Outlawed Dissent, Censorship |
| Women's Rights | Gender Equality | Women's Suffrage, Gender Equity | Propertied Women | Enforced Patriarchy, Legal Guardianship |
| Child Growth | Compulsory Secondary School | Compulsory Primary School, Compulsory Tertiary Education | – | Child Soldiers Allowed, Child Labor Allowed |
| Slavery | Slavery Banned | – | – | Slave Trade, Colonial Slavery, Legacy Slavery |
| Insolvency Law | Debt Restructuring | Bankruptcy Discharge | Creditor Liquidation | Peonage, Debtors' Prison |
| Bureaucracy | Examinations | Managerial | Patronage | Hereditary, Venal Offices |
| Education System | Public Schools, Universal Education | Subsidized Tertiary | Informal Schooling, Private Schools | Religious Schools, Elite Schools |
| Fiscal Management (policy) | Expansionary | Steady Deficit | Debt Reduction | Austerity |
| Economic Development (policy) | – | Infrastructure First, Industrial Promotion, Developmental State | – | Laissez-Faire |
| Sociopolitical Policy (policy) | Welfare State | – | – | Night-Watchman State, Order First |
| Military Readiness (policy) | Peacetime | Demobilised | Rearmament | Total War |

</details>

<details>
<summary><b>Egalitarians</b>: equal rights for everyone, whatever their class, sex or origin (32 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Governance Principles | Republic | Council Republic | Chiefdom | Monarchy, Theocracy, Corporate State |
| Distribution of Power | Universal Suffrage, Direct Democracy | – | Technocracy, Census Voting | Single-Party State, Autocracy, Oligarchy, Landed Voting, Wealth Voting |
| Role of the Legislature | Parliamentary Government, Directoral Government | Separation of Powers | – | Executive Legislation, Consultative Assembly, Crown in Council, Party-State Assembly |
| Citizenship | Multiculturalism | Cosmopolitanism | Cultural Exclusion | Subjecthood, Ethnostate, National Supremacy, Racial Segregation |
| Religious Acceptance | Separation of Church and State | Freedom of Conscience, Secularism | State Atheism | State Religion |
| Political Parties | Secret Ballots, Non-Partisan Commissions | – | Patronage Politics | Only Underground, Harassment |
| Election Cycles | Term Elections | Term and Snap Elections | Snap Elections | No Elections |
| Anti-Corruption | Anti-Corruption Agency | Independent Inquiries | Bribery Laws | Gifts and Graft |
| Diplomacy | Collective Security | Ideological Interventionism, Just War Doctrine, Pacifism | – | Ultramilitarism, Jingoism |
| Migration | – | No Borders, Encouraged Immigration, No Migration Controls, Regulated Migration | Quota Migration | Contract Labor, Closed Borders, Deportation |
| Colonization | Nation Building, Decolonization | No Colonial Affairs | Indirect Colonization | Colonial Resettlement, Colonial Exploitation, Neo-Imperialism |
| Personal Taxation | Graduated | Profit Expropriation | No Personal Taxation | Poll Taxation, Class-Based |
| Economic System | – | State Guided Capitalism, Market Socialism | Customary Economy, Agrarian Economy, Extraction Economy, Free Market Capitalism | Rentier Economy |
| Social Mobility | Affirmative Action | Meritocracy | Stratified Society | Caste System, Serfdom, Estate Society |
| Corporate Affairs | Stakeholder Corporations | Anti-Trust Regulation, Consumer Protection | Industry Titans, Non-Interference | Royal Monopolies |
| Labor Associations | Union Protections | Right To Associate, Factory Councils | Guild System, Corporatized Unions | Combination Acts, Anti-Strike Laws |
| Work Hours | Parental Leave | Work Week Limitations, Right To Rest, Voluntary Work | Weekly Rest Day | No Work Time Limit |
| Worker Protections | Minimum Wage | Workers' Compensation, Employment Security | – | No Worker Protections |
| Healthcare | Universal Healthcare | National Health Service | Charity Clinics | Traditional Remedies, Private Healthcare |
| Welfare | Welfare State, Universal Basic Income | Safety Net | – | Charity Only, Poor Laws |
| Pensions | Disability Pensions | Old-Age Pensions | Military Pensions, Public Servant Pensions | No Pensions |
| Internal Security | Guaranteed Liberties | – | National Guard, Domestic Intelligence | Secret Police, Police State |
| Housing | Social Housing | Housing Projects, State Housing | – | No Public Housing |
| Criminal Justice | Criminal Rehabilitation | Penal Correction | – | Arbitrary Justice, Political Incarceration, Penal Labor, Severe Punishments |
| Judicial Composition | Restorative | Adversarial | Customary | Inquisitive, Religious Law |
| Speech | Protected Speech | Right of Assembly | Socially Regulated | Outlawed Dissent, Censorship |
| Women's Rights | Gender Equality, Gender Equity | Women's Suffrage | Propertied Women | Enforced Patriarchy, Legal Guardianship |
| Child Growth | Compulsory Secondary School, Compulsory Tertiary Education | Compulsory Primary School | Restricted Child Labor | Child Soldiers Allowed, Child Labor Allowed |
| Slavery | Slavery Banned | – | – | Slave Trade, Colonial Slavery, Legacy Slavery |
| Insolvency Law | Debt Restructuring | Bankruptcy Discharge | Creditor Liquidation | Peonage, Debtors' Prison |
| Bureaucracy | Examinations | Managerial | Patronage | Hereditary, Venal Offices |
| Education System | Universal Education | Public Schools, Subsidized Tertiary | Religious Schools, Private Schools | Informal Schooling, Elite Schools |
| Fiscal Management (policy) | – | Steady Deficit, Expansionary | Debt Reduction | Austerity |
| Sociopolitical Policy (policy) | Welfare State | – | Night-Watchman State, Paternalist | Order First |
| Military Readiness (policy) | – | Demobilised, Peacetime | Rearmament | Total War |

</details>

<details>
<summary><b>Solidarists</b>: Christian social policy: family, unions, welfare and property together (31 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Governance Principles | Social Monarchy | Monarchy, Theocracy, Corporate State | AI Governance | Council Republic |
| Distribution of Power | – | Census Voting, Universal Suffrage | Single-Party State, Autocracy, Oligarchy, Landed Voting | Anarchy |
| Role of the Legislature | – | Parliamentary Government, Rationalized Parliament | Executive Legislation | Party-State Assembly |
| Centralization | Devolved | Confederation | Centralized | – |
| Citizenship | – | Cultural Exclusion, Cosmopolitanism | Subjecthood, National Supremacy, Racial Segregation | Ethnostate |
| Religious Acceptance | Freedom of Conscience | State Religion | Secularism | State Atheism |
| Political Parties | – | Secret Ballots, Non-Partisan Commissions | Only Underground, Harassment | – |
| Diplomacy | Just War Doctrine | Collective Security, Pacifism | Jingoism | Ultramilitarism |
| Migration | Regulated Migration | Encouraged Immigration | No Borders, Closed Borders | Contract Labor, Deportation |
| Colonization | Nation Building | Decolonization | Neo-Imperialism | Colonial Exploitation |
| Personal Taxation | Graduated | Proportional | No Personal Taxation, Poll Taxation, Class-Based | Profit Expropriation |
| Taxation Level | Moderate Taxation | – | Minimal Taxation | Extreme Taxation |
| Economic System | State Guided Capitalism | Agrarian Economy | Extraction Economy, Rentier Economy, Free Market Capitalism | Command Economy |
| Social Mobility | – | Meritocracy, Affirmative Action | – | Caste System, Serfdom |
| Property Law | Cooperative Ownership | Customary Tenure, Property Rights | Arbitrary Enforcement, State Ownership and Leasing | – |
| Corporate Affairs | Stakeholder Corporations | Anti-Trust Regulation, Consumer Protection | Royal Monopolies, Non-Interference, State Enterprises Only | Industry Titans |
| Labor Associations | – | Guild System, Right To Associate, Union Protections, Corporatized Unions | Combination Acts, Anti-Strike Laws | – |
| Work Hours | Parental Leave | Weekly Rest Day, Work Week Limitations, Right To Rest | Voluntary Work | No Work Time Limit |
| Worker Protections | Workers' Compensation | Workplace Safety Standards, Minimum Wage, Employment Security, Offshoring Protections | – | No Worker Protections |
| Healthcare | Mixed-System Healthcare | Charity Clinics, Universal Healthcare | Traditional Remedies, Private Healthcare | – |
| Welfare | Safety Net | Income Security, Welfare State | Poor Laws, Universal Basic Income | – |
| Pensions | Old-Age Pensions | Disability Pensions | – | No Pensions |
| Housing | Housing Assistance | Housing Projects, Social Housing | No Public Housing, State Housing | – |
| Criminal Justice | Penal Correction | Penitentiary System, Criminal Rehabilitation | Arbitrary Justice, Penal Labor | Political Incarceration |
| Women's Rights | – | Propertied Women, Women's Suffrage | Enforced Patriarchy, Gender Equity | – |
| Child Growth | Compulsory Primary School | Restricted Child Labor, Compulsory Secondary School | – | Child Soldiers Allowed, Child Labor Allowed |
| Slavery | Slavery Banned | Gradual Emancipation | Legacy Slavery | Slave Trade, Colonial Slavery |
| Insolvency Law | Debt Restructuring | Bankruptcy Discharge | – | Peonage, Debtors' Prison |
| Financial Regulations | Usury Laws | Financial Disclosure, Prudential Regulations | No Financial Regulations | – |
| Environmental Protection | – | Nature Conservation, Pollution Controls, Emission Controls | No Environmental Laws, Industry Bans | – |
| Education System | Religious Schools | Public Schools, Subsidized Tertiary | Informal Schooling, Elite Schools | – |
| Fiscal Management (policy) | Balanced Budget | – | Austerity, Expansionary | – |
| Economic Development (policy) | – | Infrastructure First, Industrial Promotion | Laissez-Faire | – |
| Sociopolitical Policy (policy) | Paternalist | Welfare State | Night-Watchman State | – |
| Military Readiness (policy) | – | Demobilised, Peacetime | Rearmament | Total War |

</details>

<details>
<summary><b>Liberals</b>: civil rights, elections, free trade and free markets (34 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Governance Principles | – | Republic, Social Monarchy | Chiefdom | Theocracy, Council Republic, Corporate State |
| Distribution of Power | Census Voting | Wealth Voting, Universal Suffrage | Oligarchy, Landed Voting, Direct Democracy | Single-Party State, Autocracy, Anarchy |
| Role of the Legislature | Separation of Powers, Parliamentary Government | Directoral Government | Consultative Assembly | Executive Legislation, Party-State Assembly |
| Citizenship | Cosmopolitanism | Cultural Exclusion, Multiculturalism | National Supremacy, Racial Segregation | Subjecthood, Ethnostate |
| Religious Acceptance | Separation of Church and State | Freedom of Conscience, Secularism | State Atheism | State Religion |
| Political Parties | Secret Ballots | Non-Secret Ballots, Non-Partisan Commissions | Harassment, Patronage Politics | Only Underground |
| Election Cycles | – | Term and Snap Elections, Term Elections | – | No Elections |
| Anti-Corruption | Independent Inquiries | Anti-Corruption Agency | – | Gifts and Graft |
| Diplomacy | – | Ideological Interventionism, Flexible Policy, Just War Doctrine, Collective Security | Jingoism | Ultramilitarism |
| Conscription Model | No Conscription | Limited Conscription | Service by Requirement | Inherited Service, Impressment, Scraping the Barrel |
| Trade | Free Trade | Export Oriented | Protectionism, Strategic Controls | Autarky, State Controlled Trade, Mercantilism |
| Foreign Direct Investment | FDI Encouraged | Regulated Foreign Investment | Capital Controls, Foreign Concessions | Foreign Investment Banned |
| Migration | No Migration Controls | Encouraged Immigration, Regulated Migration | Quota Migration | Contract Labor, Closed Borders, Deportation |
| Personal Taxation | Proportional | No Personal Taxation | Poll Taxation, Graduated | Class-Based, Profit Expropriation |
| Taxation Level | Low Taxation | Minimal Taxation | High Taxation | Extreme Taxation |
| Economic System | Free Market Capitalism | – | Customary Economy, Agrarian Economy, Extraction Economy, Rentier Economy, Market Socialism | Command Economy |
| Monetary System | Single Commodity Standard | Dual Commodity Standard, Pegged Currency | Fiat Standard | No Standard |
| Financial System | Independent Central Bank | Commercial Banking, Free Banking, Capital Markets | Central Bank Interference | No Banking System, Bank Nationalization |
| Social Mobility | Meritocracy | Stratified Society | Estate Society | Caste System, Serfdom |
| Property Law | Property Rights | Intellectual Property Protections | Customary Tenure, Cooperative Ownership | Arbitrary Enforcement, State Ownership and Leasing |
| Corporate Affairs | Anti-Trust Regulation | Non-Interference | Industry Titans, Stakeholder Corporations | Royal Monopolies, State Enterprises Only |
| Labor Associations | Right To Associate | – | Combination Acts, Anti-Strike Laws, Factory Councils | Guild System, Corporatized Unions |
| Worker Protections | – | Workplace Safety Standards, Workers' Compensation | Minimum Wage, Offshoring Protections | Employment Security, Automation Protections |
| Welfare | – | Income Security, Safety Net | Poor Laws, Welfare State, Universal Basic Income | – |
| Internal Security | Guaranteed Liberties | – | Domestic Intelligence | Secret Police, Police State |
| Criminal Justice | Penal Correction | Penitentiary System, Criminal Rehabilitation | Penal Labor, Severe Punishments | Arbitrary Justice, Political Incarceration |
| Judicial Composition | Adversarial | – | Customary | Inquisitive, Religious Law |
| Speech | Protected Speech | Right of Assembly | – | Outlawed Dissent, Censorship |
| Women's Rights | Propertied Women | Women in the Workplace, Women's Suffrage | Legal Guardianship, Gender Equity | Enforced Patriarchy |
| Child Growth | Compulsory Primary School | Restricted Child Labor, Compulsory Secondary School | Child Labor Allowed | Child Soldiers Allowed |
| Slavery | Slavery Banned | Gradual Emancipation | Legacy Slavery | Slave Trade, Colonial Slavery |
| Insolvency Law | Bankruptcy Discharge | Creditor Liquidation | – | Peonage, Debtors' Prison |
| Bureaucracy | Examinations | Managerial | Patronage | Hereditary, Venal Offices |
| Education System | Public Schools | Private Schools, Subsidized Tertiary | Religious Schools | Informal Schooling |
| Fiscal Management (policy) | Balanced Budget | Austerity, Debt Reduction | Steady Deficit | Expansionary |
| Economic Development (policy) | Laissez-Faire | Infrastructure First | Industrial Promotion | Developmental State |
| Sociopolitical Policy (policy) | Night-Watchman State | – | Order First | – |
| Military Readiness (policy) | Peacetime | Armed Peace | Rearmament | Total War |

</details>

<details>
<summary><b>Conservatives</b>: order, property, church and slow change (31 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Governance Principles | – | Monarchy, Social Monarchy | AI Governance | Council Republic |
| Distribution of Power | Wealth Voting | Oligarchy, Landed Voting, Census Voting | Single-Party State, Universal Suffrage | Direct Democracy, Anarchy |
| Role of the Legislature | – | Crown in Council, Separation of Powers, Parliamentary Government, Rationalized Parliament | Directoral Government | Party-State Assembly |
| Citizenship | Cultural Exclusion | National Supremacy | Multiculturalism | – |
| Religious Acceptance | – | State Religion, Freedom of Conscience | Secularism | State Atheism |
| Political Parties | – | Harassment, Patronage Politics, Non-Secret Ballots | Non-Partisan Commissions | – |
| Election Cycles | – | Snap Elections, Term and Snap Elections | – | – |
| Diplomacy | Flexible Policy | Jingoism, Just War Doctrine, Armed Neutrality | Ultramilitarism | Pacifism |
| Army Model | Professional Army | – | – | Abolished Army |
| Conscription Model | Limited Conscription | Service by Requirement | No Conscription, Impressment, Scraping the Barrel | – |
| Trade | – | Protectionism, Export Oriented | Autarky | State Controlled Trade |
| Colonization | Indirect Colonization | Frontier Colonization, Colonial Resettlement, Neo-Imperialism | No Colonial Affairs, Decolonization | – |
| Personal Taxation | – | No Personal Taxation, Poll Taxation, Proportional | Graduated | Profit Expropriation |
| Asset Taxation | – | No Asset Taxation, Land Assessment | – | Wealth Tax |
| Taxation Level | Low Taxation | Moderate Taxation | High Taxation | Extreme Taxation |
| Economic System | – | Agrarian Economy, Free Market Capitalism, State Guided Capitalism | – | Market Socialism, Command Economy |
| Monetary System | Single Commodity Standard | Dual Commodity Standard, Pegged Currency | No Standard, Fiat Standard | – |
| Financial System | – | Commercial Banking, Capital Markets, Independent Central Bank | No Banking System, Free Banking | Bank Nationalization |
| Social Mobility | Stratified Society | Estate Society | Serfdom | Affirmative Action |
| Property Law | Property Rights | Customary Tenure | Arbitrary Enforcement, Cooperative Ownership | State Ownership and Leasing |
| Corporate Affairs | – | Industry Titans, Non-Interference | Stakeholder Corporations | State Enterprises Only |
| Labor Associations | – | Guild System, Combination Acts, Anti-Strike Laws | Union Protections | Factory Councils |
| Welfare | Poor Laws | Charity Only | – | Welfare State, Universal Basic Income |
| Policing | Dedicated Police Force | Local Police Force | Communal Policing | – |
| Internal Security | National Guard | Regional Bailiffs, Domestic Intelligence | No Home Affairs | Police State |
| Criminal Justice | Penitentiary System | Penal Labor, Severe Punishments | Arbitrary Justice, Criminal Rehabilitation | – |
| Speech | Socially Regulated | Censorship | Protected Speech | – |
| Women's Rights | Propertied Women | Legal Guardianship | Women's Suffrage, Gender Equality | Gender Equity |
| Slavery | – | Gradual Emancipation, Slavery Banned | Colonial Slavery | Slave Trade |
| Bureaucracy | – | Patronage, Appointments | Venal Offices | – |
| Education System | Private Schools | Religious Schools, Elite Schools | Informal Schooling, Universal Education | – |
| Fiscal Management (policy) | Debt Reduction | Austerity, Balanced Budget | Steady Deficit | Expansionary |
| Economic Development (policy) | – | Laissez-Faire, Infrastructure First, Industrial Promotion | Developmental State | – |
| Sociopolitical Policy (policy) | – | Night-Watchman State, Order First, Paternalist | Welfare State | – |
| Military Readiness (policy) | Armed Peace | Peacetime | Demobilised, Total War | – |

</details>

<details>
<summary><b>Reactionaries</b>: throne, altar and the old ranks (29 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Governance Principles | Monarchy | Theocracy, Corporate State | Social Monarchy | Republic, Council Republic, AI Governance |
| Distribution of Power | Autocracy | Oligarchy, Landed Voting | Technocracy | Census Voting, Universal Suffrage, Direct Democracy, Anarchy |
| Role of the Legislature | Executive Legislation, Consultative Assembly | Crown in Council | Separation of Powers, Party-State Assembly | Parliamentary Government, Directoral Government |
| Citizenship | National Supremacy | Subjecthood, Ethnostate, Racial Segregation, Cultural Exclusion | – | Cosmopolitanism, Multiculturalism |
| Religious Acceptance | State Religion | – | Separation of Church and State | Secularism, State Atheism |
| Political Parties | Only Underground | Harassment | Secret Ballots | Non-Partisan Commissions |
| Election Cycles | No Elections | Snap Elections | Term Elections | – |
| Diplomacy | – | Jingoism, Flexible Policy, Armed Neutrality | Collective Security | Pacifism |
| Army Model | – | Feudal Levies, Professional Army | – | Abolished Army |
| Officer Composition | Aristocratic Officers | Military Caste, Purchased Commissions | Professional Officers, Politicized Officers | Elected Officers |
| Trade | – | Autarky, Mercantilism, Protectionism | Export Oriented | Free Trade |
| Migration | – | Quota Migration, Contract Labor, Closed Borders, Deportation | Encouraged Immigration, No Migration Controls | No Borders |
| Colonization | – | Frontier Colonization, Indirect Colonization, Colonial Resettlement, Colonial Exploitation | No Colonial Affairs, Nation Building | Decolonization |
| Personal Taxation | Class-Based | Poll Taxation | Proportional | Graduated, Profit Expropriation |
| Asset Taxation | Yield Tithe | No Asset Taxation | Property Valuation | Wealth Tax |
| Economic System | Customary Economy, Agrarian Economy | Rentier Economy | Free Market Capitalism | Market Socialism, Command Economy |
| Social Mobility | Caste System, Estate Society | Serfdom | – | Meritocracy, Affirmative Action |
| Property Law | Customary Tenure | Property Rights | State Ownership and Leasing | Cooperative Ownership |
| Labor Associations | Guild System, Combination Acts | Anti-Strike Laws, Corporatized Unions | – | Right To Associate, Union Protections, Factory Councils |
| Welfare | Charity Only | Poor Laws | Income Security, Safety Net | Welfare State, Universal Basic Income |
| Policing | – | Local Police Force, Dedicated Police Force, Paramilitary Police | Communal Policing | – |
| Internal Security | Secret Police | Regional Bailiffs, National Guard, Domestic Intelligence | No Home Affairs | Guaranteed Liberties |
| Criminal Justice | Severe Punishments | Arbitrary Justice, Political Incarceration, Penal Labor | Penal Correction | Criminal Rehabilitation |
| Judicial Composition | – | Inquisitive, Customary, Religious Law | Adversarial | Restorative |
| Speech | Censorship | Socially Regulated, Outlawed Dissent | – | Right of Assembly, Protected Speech |
| Women's Rights | Enforced Patriarchy, Legal Guardianship | – | Women in the Workplace | Women's Suffrage, Gender Equality, Gender Equity |
| Child Growth | Restricted Child Labor | Child Labor Allowed | Compulsory Primary School | Compulsory Secondary School, Compulsory Tertiary Education |
| Bureaucracy | Hereditary | Venal Offices, Patronage | – | Examinations, Managerial |
| Education System | Religious Schools | Informal Schooling, Elite Schools | – | Public Schools, Subsidized Tertiary, Universal Education |
| Economic Development (policy) | – | Infrastructure First | Industrial Promotion, Developmental State | – |
| Sociopolitical Policy (policy) | Order First | Paternalist | – | Welfare State |
| Military Readiness (policy) | – | Armed Peace, Rearmament | Demobilised | – |

</details>

<details>
<summary><b>Chauvinists</b>: nation first, colonies, conscription and protected trade (17 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Governance Principles | – | Corporate State | Chiefdom, Theocracy, AI Governance | Council Republic |
| Role of the Legislature | – | Executive Legislation, Rationalized Parliament | Separation of Powers, Parliamentary Government | Directoral Government |
| Centralization | Centralized | – | Fragmented, Confederation | Decentralized |
| Citizenship | Ethnostate, National Supremacy | Racial Segregation | – | Cosmopolitanism, Multiculturalism |
| Diplomacy | Jingoism | Ultramilitarism | Just War Doctrine | Collective Security, Pacifism |
| Army Model | Professional Army | – | Feudal Levies | Abolished Army |
| Conscription Model | Service by Requirement | Scraping the Barrel | – | No Conscription |
| Officer Composition | – | Professional Officers, Politicized Officers | Purchased Commissions | Elected Officers |
| Navy Model | Capital Fleet | Raiding Fleet | Merchant Fleet, Coastal Defense | No Permanent Navy |
| Trade | Mercantilism, Protectionism | Autarky, State Controlled Trade | – | Free Trade |
| Foreign Direct Investment | Foreign Investment Banned | Capital Controls | Regulated Foreign Investment | FDI Encouraged, Foreign Concessions |
| Migration | Closed Borders | Quota Migration, Deportation | – | No Borders, Encouraged Immigration, No Migration Controls |
| Colonization | Colonial Resettlement, Colonial Exploitation, Neo-Imperialism | Frontier Colonization, Indirect Colonization | Nation Building | No Colonial Affairs, Decolonization |
| Economic System | State Guided Capitalism | – | Customary Economy, Rentier Economy, Market Socialism | – |
| Internal Security | – | National Guard, Domestic Intelligence, Secret Police | Guaranteed Liberties | No Home Affairs |
| Speech | Censorship | Outlawed Dissent | Right of Assembly, Protected Speech | – |
| Weapon Ownership | Mandatory Ownership | Gun Handouts | Gun Control | – |
| Economic Development (policy) | Industrial Promotion | Infrastructure First, Developmental State | Laissez-Faire | – |
| Sociopolitical Policy (policy) | – | Order First, Paternalist | Night-Watchman State | – |
| Military Readiness (policy) | Rearmament | Total War | Peacetime | Demobilised |

</details>

<details>
<summary><b>Fascists</b>: one leader, one nation, a militarised state and no unions (31 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Governance Principles | Corporate State | – | Chiefdom, Theocracy, Social Monarchy | Republic, Council Republic |
| Distribution of Power | Single-Party State | Autocracy | Landed Voting, Wealth Voting, Census Voting | Universal Suffrage, Direct Democracy, Anarchy |
| Role of the Legislature | Executive Legislation, Party-State Assembly | – | Crown in Council | Separation of Powers, Parliamentary Government, Directoral Government |
| Centralization | Centralized | – | Devolved | Decentralized, Fragmented, Confederation |
| Citizenship | Ethnostate, National Supremacy, Racial Segregation | – | Cultural Exclusion | Cosmopolitanism, Multiculturalism |
| Religious Acceptance | – | State Religion | Freedom of Conscience, Separation of Church and State | – |
| Political Parties | Harassment | Only Underground | Non-Secret Ballots, Secret Ballots | Non-Partisan Commissions |
| Election Cycles | No Elections | Snap Elections | Term and Snap Elections | Term Elections |
| Diplomacy | Ultramilitarism, Jingoism | Ideological Interventionism | Flexible Policy, Armed Neutrality | Just War Doctrine, Collective Security, Pacifism |
| Army Model | Professional Army | National Militia | – | Feudal Levies, Abolished Army |
| Conscription Model | Service by Requirement, Scraping the Barrel | – | Inherited Service, Limited Conscription | No Conscription |
| Officer Composition | Politicized Officers | Military Caste | Aristocratic Officers | Purchased Commissions, Elected Officers |
| Navy Model | Capital Fleet | Raiding Fleet | Merchant Fleet, Coastal Defense | No Permanent Navy |
| Trade | Autarky, State Controlled Trade | Mercantilism, Protectionism, Strategic Controls | Export Oriented | Free Trade |
| Foreign Direct Investment | Foreign Investment Banned, Capital Controls | – | – | FDI Encouraged, Foreign Concessions |
| Migration | Deportation | Quota Migration, Closed Borders | Regulated Migration | No Borders, Encouraged Immigration, No Migration Controls |
| Colonization | Colonial Resettlement, Colonial Exploitation | Frontier Colonization, Neo-Imperialism | Indirect Colonization | No Colonial Affairs, Nation Building, Decolonization |
| Economic System | State Guided Capitalism | Agrarian Economy, Command Economy | Customary Economy, Rentier Economy, Free Market Capitalism, Market Socialism | – |
| Financial System | Central Bank Interference | Bank Nationalization | No Banking System, Free Banking, Capital Markets | Independent Central Bank |
| Social Mobility | – | Stratified Society | Serfdom | Affirmative Action |
| Corporate Affairs | – | Industry Titans, State Enterprises Only | Anti-Trust Regulation | Non-Interference |
| Labor Associations | Corporatized Unions | Combination Acts, Anti-Strike Laws | – | Right To Associate, Union Protections, Factory Councils |
| Policing | Paramilitary Police | – | Local Police Force, Private Police | Communal Policing |
| Internal Security | Secret Police, Police State | Domestic Intelligence | Regional Bailiffs | No Home Affairs, Guaranteed Liberties |
| Criminal Justice | Political Incarceration, Severe Punishments | Arbitrary Justice, Penal Labor | – | Penal Correction, Criminal Rehabilitation |
| Speech | Outlawed Dissent | Censorship | Socially Regulated | Right of Assembly, Protected Speech |
| Women's Rights | Legal Guardianship | Enforced Patriarchy | Women in the Workplace, Women's Suffrage | Gender Equality, Gender Equity |
| Weapon Ownership | Mandatory Ownership | Military and Security Only | Unregulated Firearms | – |
| Bureaucracy | – | Patronage, Appointments | Venal Offices, Examinations | Hereditary |
| Education System | Public Schools | – | Informal Schooling, Religious Schools, Private Schools | – |
| Industrial Policy | Heavy Industry Focus | Agriculture Focus, Extraction Focus | No Focus, Services Focus | – |
| Fiscal Management (policy) | Expansionary | Steady Deficit | Austerity | Debt Reduction |
| Economic Development (policy) | Developmental State | Industrial Promotion | – | Laissez-Faire |
| Sociopolitical Policy (policy) | Order First | – | – | Night-Watchman State |
| Military Readiness (policy) | Rearmament | Total War | – | Demobilised, Peacetime |

</details>

**Contextual groups**

<details>
<summary><b>Independence Supporters</b>: their own state, free speech and no secret police (7 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Distribution of Power | – | Census Voting, Universal Suffrage, Direct Democracy | Single-Party State, Autocracy, Oligarchy, Technocracy | – |
| Political Parties | – | Secret Ballots, Non-Partisan Commissions | – | Only Underground, Harassment |
| Foreign Direct Investment | – | Foreign Investment Banned, Capital Controls | FDI Encouraged | Foreign Concessions |
| Colonization | Decolonization | No Colonial Affairs, Nation Building | Frontier Colonization, Neo-Imperialism | Colonial Resettlement, Colonial Exploitation |
| Internal Security | – | No Home Affairs, Guaranteed Liberties | National Guard | Domestic Intelligence, Secret Police, Police State |
| Speech | Right of Assembly | Protected Speech | – | Outlawed Dissent, Censorship |
| Weapon Ownership | Gun Handouts | Unregulated Firearms | Firearm Licensing, Gun Control | Military and Security Only |

</details>

<details>
<summary><b>Cultural Minorities</b>: equal citizenship, devolution and free speech (13 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Distribution of Power | – | Universal Suffrage, Direct Democracy | Autocracy, Oligarchy, Landed Voting, Wealth Voting | Single-Party State |
| Centralization | Devolved | Decentralized, Fragmented, Confederation | – | Centralized |
| Citizenship | Cosmopolitanism, Multiculturalism | – | Cultural Exclusion | Subjecthood, Ethnostate, National Supremacy, Racial Segregation |
| Political Parties | Secret Ballots | Non-Partisan Commissions | – | Only Underground, Harassment |
| Conscription Model | – | No Conscription | Impressment, Service by Requirement | Scraping the Barrel |
| Migration | – | No Borders, Encouraged Immigration, No Migration Controls, Regulated Migration | Quota Migration, Contract Labor | Closed Borders, Deportation |
| Colonization | – | Nation Building, Decolonization | Frontier Colonization | Colonial Resettlement, Colonial Exploitation |
| Social Mobility | Affirmative Action | Meritocracy | Serfdom, Estate Society | Caste System |
| Policing | Communal Policing | Local Police Force | Private Police | Paramilitary Police |
| Internal Security | Guaranteed Liberties | No Home Affairs | National Guard, Domestic Intelligence | Secret Police, Police State |
| Judicial Composition | – | Customary, Restorative, Adversarial | Inquisitive, Religious Law | – |
| Speech | Protected Speech | Right of Assembly | Socially Regulated, Censorship | Outlawed Dissent |
| Slavery | Slavery Banned | Gradual Emancipation | – | Slave Trade, Colonial Slavery, Legacy Slavery |
| Sociopolitical Policy (policy) | – | Night-Watchman State, Welfare State | – | Order First |

</details>

<details>
<summary><b>Religious Minorities</b>: freedom of conscience and free speech (9 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Governance Principles | – | Republic | – | Theocracy |
| Citizenship | Multiculturalism | Cosmopolitanism | Subjecthood, National Supremacy, Racial Segregation | Ethnostate |
| Religious Acceptance | Freedom of Conscience | Separation of Church and State | – | State Religion, State Atheism |
| Political Parties | – | Secret Ballots | Only Underground, Harassment | – |
| Migration | – | Encouraged Immigration, No Migration Controls, Regulated Migration | Quota Migration, Closed Borders | Deportation |
| Internal Security | Guaranteed Liberties | – | Domestic Intelligence | Secret Police, Police State |
| Judicial Composition | – | Restorative, Adversarial | Inquisitive | Religious Law |
| Speech | Protected Speech | Right of Assembly | Socially Regulated, Censorship | Outlawed Dissent |
| Education System | Private Schools | Religious Schools | Public Schools | – |

</details>

<details>
<summary><b>Separatists</b>: decentralization, local police and no conscription (9 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Centralization | Decentralized, Fragmented | Confederation, Devolved | – | Centralized |
| Citizenship | – | Multiculturalism | Cultural Exclusion | Ethnostate, National Supremacy, Racial Segregation |
| Political Parties | – | Secret Ballots, Non-Partisan Commissions | – | Only Underground, Harassment |
| Conscription Model | No Conscription | – | Service by Requirement | Impressment, Scraping the Barrel |
| Colonization | Decolonization | No Colonial Affairs | Frontier Colonization, Colonial Exploitation, Neo-Imperialism | Colonial Resettlement |
| Policing | Communal Policing | Local Police Force | Dedicated Police Force, Private Police | Paramilitary Police |
| Internal Security | No Home Affairs | Guaranteed Liberties | National Guard | Domestic Intelligence, Secret Police, Police State |
| Speech | Right of Assembly | Protected Speech | – | Outlawed Dissent, Censorship |
| Weapon Ownership | Gun Handouts | Unregulated Firearms | Firearm Licensing | Military and Security Only, Gun Control |
| Sociopolitical Policy (policy) | – | Night-Watchman State | – | Order First |

</details>

<details>
<summary><b>Supernationalists</b>: one strong state for the whole nation (4 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Centralization | Centralized | – | – | Decentralized, Fragmented |
| Citizenship | National Supremacy | Ethnostate, Cultural Exclusion | Cosmopolitanism, Multiculturalism | – |
| Diplomacy | Jingoism | Ultramilitarism, Flexible Policy | Collective Security, Armed Neutrality | Pacifism |
| Army Model | Professional Army | National Militia | Feudal Levies | Abolished Army |
| Military Readiness (policy) | Rearmament | Armed Peace, Total War | Peacetime | Demobilised |

</details>

<details>
<summary><b>Foreign Interests</b>: concessions, free trade, hard money and no regulation (23 of 54 law categories)</summary>

| Category | +2 | +1 | −1 | −2 |
|---|---|---|---|---|
| Governance Principles | – | – | Corporate State | Council Republic |
| Distribution of Power | – | Autocracy, Oligarchy, Wealth Voting | Direct Democracy | Anarchy |
| Citizenship | – | Cosmopolitanism, Multiculturalism | National Supremacy | Ethnostate |
| Anti-Corruption | Gifts and Graft | Bribery Laws | Independent Inquiries | Anti-Corruption Agency |
| Navy Model | Merchant Fleet | Diplomatic Fleet | Capital Fleet, No Permanent Navy | Raiding Fleet |
| Trade | Free Trade, Export Oriented | – | Mercantilism, Protectionism, Strategic Controls | Autarky, State Controlled Trade |
| Foreign Direct Investment | FDI Encouraged, Foreign Concessions | – | – | Foreign Investment Banned, Capital Controls |
| Migration | Contract Labor | No Borders, Encouraged Immigration, No Migration Controls | Quota Migration, Closed Borders, Deportation | – |
| Colonization | Neo-Imperialism | Indirect Colonization, Colonial Exploitation | – | – |
| Taxation Level | Minimal Taxation | Low Taxation | High Taxation | Extreme Taxation |
| Economic System | Extraction Economy, Free Market Capitalism | Rentier Economy | State Guided Capitalism | Market Socialism, Command Economy |
| Monetary System | Single Commodity Standard, Pegged Currency | Dual Commodity Standard | – | No Standard, Fiat Standard |
| Financial System | Capital Markets | Commercial Banking, Free Banking, Independent Central Bank | – | No Banking System, Central Bank Interference, Bank Nationalization |
| Property Law | Property Rights, Intellectual Property Protections | – | Customary Tenure | Arbitrary Enforcement, State Ownership and Leasing, Cooperative Ownership |
| Regulatory Structure | Self-Regulation | Performance-Based, Incentive-Based | Management-Based, Responsive and Risk Based | Command and Control |
| Corporate Affairs | Industry Titans, Non-Interference | – | Consumer Protection | Anti-Trust Regulation, Stakeholder Corporations, State Enterprises Only |
| Labor Associations | Combination Acts, Anti-Strike Laws | Corporatized Unions | Guild System, Right To Associate | Union Protections, Factory Councils |
| Worker Protections | No Worker Protections | – | Workers' Compensation, Automation Protections | Minimum Wage, Employment Security, Offshoring Protections |
| Policing | Private Police | Dedicated Police Force, Paramilitary Police | – | – |
| Financial Regulations | No Financial Regulations | – | Usury Laws, Prudential Regulations | Investment Regulations |
| Commodity Regulations | No Commodity Regulations | – | – | Price Controls, Production Quotas |
| Environmental Protection | No Environmental Laws | – | Nature Conservation, Pollution Controls | Emission Controls, Net Zero, Industry Bans |
| Industrial Policy | Extraction Focus | No Focus | – | – |
| Fiscal Management (policy) | Austerity, Debt Reduction | Balanced Budget | Steady Deficit | Expansionary |
| Economic Development (policy) | Laissez-Faire | Infrastructure First | Industrial Promotion | Developmental State |
| Military Readiness (policy) | – | Demobilised, Peacetime | Rearmament | Total War |

</details>

#### How the views were tested

Every possible change from one law to another in the same category was checked against the 29 institutional and ideological groups, without traits or amenability.

- On an average change, 22% of groups support, 22% reject and 55% abstain. Only 4% of positions reach the limit of 100.
- Of 1,786 possible changes, 54 have no supporter. Most are steps to an extreme, such as Emission Controls to Industry Bans or Secret Police to Police State. Traits can fill 15 of them.
- Three laws are liked by nobody: AI Governance, Arbitrary Enforcement and Child Soldiers Allowed. A group only supports one of them if it dislikes the current law even more.
- Nobody wants slavery back without the Slaver trait.

### Interest Traits

Traits make groups differ between countries, and change them over time. A trait adds its own views on specific laws, on a wider scale from −4 to +4.

- A trait can cover one category or several, including ones the group had no view on.
- There is no limit on how many traits a group can have, but they are meant to be used sparingly.
- A group gets traits from the country's 1857 setup, techs, events and leaders. A leader's trait leaves with the leader.
- A group can't have two opposite traits. Gaining one removes the other.

**How traits work.** A trait's view is added to the group's own view of the same law. Each point is then worth 30, as shown in [What a group thinks of a law change](#what-a-group-thinks-of-a-law-change).

| Group and trait | Change | Without | With |
|---|---|---|---|
| Capitalists, Abolitionist | Legacy Slavery to Slavery Banned | 0 (abstains) | +100 (supports) |
| Laborists, Free Trade | Protectionism to Free Trade | −60 (rejects) | +100 (supports) |
| Capitalists, Protectionist | Protectionism to Free Trade | +90 (supports) | −100 (rejects) |
| Liberals, Democratic | Census Voting to Universal Suffrage | −30 (rejects) | +90 (supports) |
| Conservatives, Democratic | Universal Suffrage to Census Voting | +60 (supports) | −60 (rejects) |
| Laborists, Devout | Public Schools to Religious Schools | −90 (rejects) | 0 (abstains) |

- **3 or 4 points:** what the trait is mainly about.
- **1 or 2 points:** a side subject, or a law it only mildly cares about.

The range is twice as wide as a group's own views, so a trait has the last word on its main subject. Checked for every trait and all 35 groups: when the two disagree about the best and the worst law there, the trait wins 647 times out of 650 and never loses. On side subjects a strong view of the group can still cancel it out. That is the last row of the table.

Positions stop at ±100, so any gap of more than 3 points already counts in full. The finer steps matter most between similar laws, and when a group's own view pulls the other way.

**Two traits change every view the group has:**

| Trait | Effect | Opposite | Groups that often have it | From |
|---|---|---|---|---|
| Moderate | The group's own views count half | Radical | Socialists who accept the system | Start |
| Radical | The group's own views count one and a half times | Moderate | Groups shut out of power | Start |

#### Traits: Society

| Trait | Views it adds | Opposite | Groups that often have it | From |
|---|---|---|---|---|
| Slaver | <b>Slavery:</b> +4 Colonial Slavery, Legacy Slavery; +3 Slave Trade; −2 Gradual Emancipation; −4 Slavery Banned | Abolitionist | Landowners in slave-owning countries | Start |
| Abolitionist | <b>Slavery:</b> +4 Slavery Banned; +2 Gradual Emancipation; −3 Legacy Slavery; −4 Slave Trade, Colonial Slavery | Slaver | Clergy, Liberals, Intelligentsia | Start |
| Segregationist | <b>Citizenship:</b> +4 Racial Segregation; +2 Ethnostate, Cultural Exclusion; +1 National Supremacy; −3 Cosmopolitanism; −4 Multiculturalism | Civil Rights | Landowners, Laborists, Reactionaries | Start |
| Civil Rights | <b>Citizenship:</b> +4 Multiculturalism; +3 Cosmopolitanism; −2 National Supremacy, Cultural Exclusion; −4 Subjecthood, Ethnostate, Racial Segregation | Segregationist | Liberals, Clergy, Laborists | Civil Rights (1960) |
| Nativist | <b>Migration:</b> +4 Closed Borders; +3 Quota Migration; +2 Deportation; −2 No Migration Controls, Contract Labor; −3 Encouraged Immigration; −4 No Borders<br><b>Citizenship:</b> +2 National Supremacy, Cultural Exclusion; +1 Ethnostate; −1 Cosmopolitanism; −2 Multiculturalism | Open Door | Laborists, Patriots | Start |
| Open Door | <b>Migration:</b> +4 Encouraged Immigration, No Migration Controls; +2 No Borders; +1 Regulated Migration; −2 Quota Migration; −3 Deportation; −4 Closed Borders | Nativist | Capitalists, Entrepreneurs | Start |
| Suffragist | <b>Women's Rights:</b> +4 Women's Suffrage; +3 Gender Equality; +2 Gender Equity; −2 Propertied Women; −3 Legal Guardianship; −4 Enforced Patriarchy |  | Liberals, Laborists, then others | Women's Movement (1865) |
| Temperance | <b>Drug Regulations:</b> +4 Alcohol Banned; +2 Total Prohibition; +1 Controlled Substances; −1 Traditional Substances Only; −3 Drug Legalization, Safe Injection Sites |  | Clergy, Moralists | Start |
| Free Church | <b>Religious Acceptance:</b> +4 Separation of Church and State; +2 Freedom of Conscience; +1 Secularism; −3 State Atheism; −4 State Religion | Devout | Clergy without a state church | Start |
| Devout | <b>Religious Acceptance:</b> +4 State Religion; +2 Freedom of Conscience; −2 Separation of Church and State; −3 Secularism; −4 State Atheism<br><b>Education System:</b> +2 Religious Schools; −1 Public Schools, Subsidized Tertiary; −2 Universal Education | Free Church, Anti-Clerical | Landowners, Ruralists, Monarchists | Start |
| Anti-Clerical | <b>Religious Acceptance:</b> +4 Secularism; +3 Separation of Church and State; −4 State Religion<br><b>Education System:</b> +2 Public Schools; +1 Subsidized Tertiary, Universal Education; −3 Religious Schools<br><b>Judicial Composition:</b> +1 Adversarial; −2 Religious Law | Devout | Liberals in Catholic countries | Start |
| Public Schooling | <b>Education System:</b> +4 Public Schools; +3 Universal Education; +2 Subsidized Tertiary; −1 Religious Schools; −2 Elite Schools; −4 Informal Schooling<br><b>Child Growth:</b> +2 Compulsory Primary School, Compulsory Secondary School; +1 Compulsory Tertiary Education; −2 Child Labor Allowed; −3 Child Soldiers Allowed |  | Liberals, Laborists, Intelligentsia | Public Education (1700) |
| Sanitarian | <b>Healthcare:</b> +4 Universal Healthcare; +3 National Health Service; +2 Mixed-System Healthcare; −1 Charity Clinics; −2 Private Healthcare; −4 Traditional Remedies<br><b>Housing:</b> +2 Housing Projects, Social Housing; +1 Housing Assistance, State Housing; −2 No Public Housing<br><b>Land Development:</b> +2 Urban Planning; +1 Building Codes, Municipal Zoning; −2 Unregulated Development |  | Urbanists, Intelligentsia | Sewage System (1860) |

#### Traits: Government

| Trait | Views it adds | Opposite | Groups that often have it | From |
|---|---|---|---|---|
| Royalist | <b>Governance Principles:</b> +4 Monarchy; +2 Social Monarchy; −2 Chiefdom, Theocracy, Corporate State; −3 AI Governance; −4 Republic, Council Republic | Republican | Groups loyal to a popular crown | Start |
| Republican | <b>Governance Principles:</b> +4 Republic; −1 AI Governance; −2 Chiefdom, Corporate State; −3 Social Monarchy; −4 Monarchy, Theocracy | Royalist | Groups loyal to a republic | Start |
| Constitutionalist | <b>Role of the Legislature:</b> +4 Separation of Powers, Parliamentary Government; +2 Rationalized Parliament, Directoral Government; −2 Consultative Assembly; −4 Executive Legislation, Party-State Assembly<br><b>Election Cycles:</b> +2 Term and Snap Elections, Term Elections; −2 No Elections | Absolutist | Landowners and Conservatives in parliamentary countries | Start |
| Absolutist | <b>Role of the Legislature:</b> +4 Executive Legislation; +2 Consultative Assembly; +1 Crown in Council; −1 Rationalized Parliament; −2 Party-State Assembly; −3 Separation of Powers; −4 Parliamentary Government, Directoral Government<br><b>Election Cycles:</b> +2 No Elections; +1 Snap Elections; −1 Term and Snap Elections; −2 Term Elections | Constitutionalist | Groups loyal to a strong ruler | Start |
| Democratic | <b>Distribution of Power:</b> +4 Universal Suffrage; +3 Direct Democracy; −2 Technocracy, Wealth Voting; −3 Oligarchy, Landed Voting; −4 Single-Party State, Autocracy<br><b>Political Parties:</b> +2 Secret Ballots, Non-Partisan Commissions; −1 Patronage Politics; −2 Only Underground, Harassment |  | Liberals, later Conservatives | Mass Politics (1870) |
| Federalist | <b>Centralization:</b> +4 Confederation; +3 Fragmented; +2 Decentralized; −4 Centralized<br><b>Policing:</b> +2 Local Police Force; +1 Communal Policing; −1 Dedicated Police Force; −2 Paramilitary Police | Centralist | Landowners with regional power | Start |
| Centralist | <b>Centralization:</b> +4 Centralized; +2 Devolved; −2 Confederation; −4 Decentralized, Fragmented<br><b>Policing:</b> +2 Dedicated Police Force; +1 Paramilitary Police; −1 Communal Policing, Local Police Force, Private Police | Federalist | Liberals and Patriots building a nation | Start |
| Good Government | <b>Bureaucracy:</b> +4 Examinations; +3 Managerial; +2 Appointments; −2 Patronage; −3 Venal Offices; −4 Hereditary<br><b>Anti-Corruption:</b> +3 Anti-Corruption Agency; +2 Independent Inquiries; −4 Gifts and Graft | Machine Politics | Bureaucrats, Intelligentsia | Modern Meritocracy (1875) |
| Machine Politics | <b>Bureaucracy:</b> +4 Patronage; +3 Venal Offices; −1 Hereditary; −3 Managerial; −4 Examinations<br><b>Anti-Corruption:</b> +4 Gifts and Graft; +1 Bribery Laws; −2 Independent Inquiries; −4 Anti-Corruption Agency<br><b>Political Parties:</b> +2 Patronage Politics; +1 Non-Secret Ballots; −1 Secret Ballots; −2 Non-Partisan Commissions | Good Government | Groups living off patronage | Start |
| Law and Order | <b>Policing:</b> +4 Dedicated Police Force; +2 Paramilitary Police; −3 Communal Policing<br><b>Internal Security:</b> +3 National Guard; +2 Domestic Intelligence; −1 Police State; −2 Guaranteed Liberties; −3 No Home Affairs<br><b>Criminal Justice:</b> +4 Severe Punishments; +2 Penal Labor; +1 Penitentiary System; −2 Penal Correction; −4 Criminal Rehabilitation | Civil Libertarian | Conservatives, Entrepreneurs | Professional Law Enforcement (1820) |
| Civil Libertarian | <b>Internal Security:</b> +4 Guaranteed Liberties; −2 Domestic Intelligence; −4 Secret Police, Police State<br><b>Speech:</b> +4 Protected Speech; +2 Right of Assembly; −2 Censorship; −4 Outlawed Dissent<br><b>Criminal Justice:</b> +2 Penal Correction, Criminal Rehabilitation; +1 Penitentiary System; −1 Penal Labor, Severe Punishments; −3 Arbitrary Justice; −4 Political Incarceration | Law and Order | Liberals, Landowners who fear the state | Liberalism (1750) |

#### Traits: Economy

| Trait | Views it adds | Opposite | Groups that often have it | From |
|---|---|---|---|---|
| Free Trade | <b>Trade:</b> +4 Free Trade; +2 Export Oriented; −2 Mercantilism; −3 Protectionism; −4 Autarky, State Controlled Trade | Protectionist | Exporting Landowners, Laborists | Start |
| Protectionist | <b>Trade:</b> +4 Protectionism; +2 Mercantilism; +1 State Controlled Trade, Strategic Controls; −1 Export Oriented; −4 Free Trade | Free Trade | Capitalists in young industries | Start |
| Laissez-Faire | <b>Economic System:</b> +4 Free Market Capitalism; −2 Customary Economy, State Guided Capitalism; −4 Market Socialism, Command Economy<br><b>Corporate Affairs:</b> +3 Non-Interference; −1 Royal Monopolies, Consumer Protection; −2 Stakeholder Corporations; −3 State Enterprises Only<br><b>Taxation Level:</b> +2 Low Taxation; +1 Minimal Taxation; −1 High Taxation; −2 Extreme Taxation<br><b>Economic Development:</b> +4 Laissez-Faire; −2 Industrial Promotion; −4 Developmental State | Interventionist | Conservatives | Classical Economics (1750), again with Neoliberalism (1980) |
| Interventionist | <b>Economic System:</b> +4 State Guided Capitalism; +2 Market Socialism; −1 Customary Economy, Extraction Economy; −2 Rentier Economy; −3 Free Market Capitalism<br><b>Corporate Affairs:</b> +2 Anti-Trust Regulation, Consumer Protection; −2 Industry Titans, Non-Interference<br><b>Fiscal Management:</b> +3 Expansionary; +2 Steady Deficit; −1 Debt Reduction; −3 Austerity<br><b>Economic Development:</b> +3 Developmental State; +2 Infrastructure First, Industrial Promotion; −4 Laissez-Faire | Laissez-Faire | Liberals, Conservatives | Keynesian Economics (1940) |
| Hard Money | <b>Monetary System:</b> +4 Single Commodity Standard; +2 Dual Commodity Standard; +1 Pegged Currency; −2 Mixed Standard; −3 No Standard; −4 Fiat Standard | Easy Money | Capitalists | Start |
| Easy Money | <b>Monetary System:</b> +4 Dual Commodity Standard; +2 Mixed Standard, Fiat Standard; −2 Pegged Currency; −4 Single Commodity Standard | Hard Money | Agrarians, Ruralists | Start |
| Land Reformer | <b>Social Mobility:</b> +2 Stratified Society; −2 Caste System, Estate Society; −4 Serfdom<br><b>Property Law:</b> +3 Property Rights; +2 Cooperative Ownership; −1 Customary Tenure; −3 Arbitrary Enforcement<br><b>Asset Taxation:</b> +3 Wealth Tax; +2 Property Valuation; +1 Land Assessment; −2 Yield Tithe; −3 No Asset Taxation |  | Agrarians, Ruralists, Liberals in landlord countries | Start |
| Factory Reformer | <b>Work Hours:</b> +4 Work Week Limitations; +2 Weekly Rest Day, Right To Rest; +1 Parental Leave; −1 Voluntary Work; −4 No Work Time Limit<br><b>Child Growth:</b> +3 Restricted Child Labor; +2 Compulsory Primary School; +1 Compulsory Secondary School; −3 Child Labor Allowed; −4 Child Soldiers Allowed<br><b>Worker Protections:</b> +3 Workplace Safety Standards; +2 Workers' Compensation; +1 Minimum Wage; −4 No Worker Protections |  | Clergy, Conservatives, Moralists | Start |
| Paternalist | <b>Welfare:</b> +4 Safety Net; +3 Income Security; −2 Charity Only, Universal Basic Income<br><b>Pensions:</b> +3 Old-Age Pensions; +2 Public Servant Pensions, Disability Pensions; +1 Military Pensions; −3 No Pensions<br><b>Worker Protections:</b> +2 Workplace Safety Standards, Workers' Compensation; −2 No Worker Protections<br><b>Sociopolitical Policy:</b> +4 Paternalist; −2 Night-Watchman State |  | Conservatives, Monarchists | Social Insurance (1880) |
| Syndicalist | <b>Labor Associations:</b> +4 Factory Councils; +3 Union Protections; +2 Right To Associate; −1 Guild System; −3 Corporatized Unions; −4 Combination Acts, Anti-Strike Laws<br><b>Property Law:</b> +3 Cooperative Ownership; −1 Arbitrary Enforcement, Intellectual Property Protections; −2 State Ownership and Leasing; −3 Property Rights |  | Laborists, Anarchists | Syndicalism (1890) |
| Green | <b>Environmental Protection:</b> +4 Net Zero; +3 Emission Controls; +2 Nature Conservation, Pollution Controls; −4 No Environmental Laws | Extraction Lobby | Urbanists, Liberals | Environmentalism (1970) |

#### Traits: War and empire

| Trait | Views it adds | Opposite | Groups that often have it | From |
|---|---|---|---|---|
| Nationalist | <b>Citizenship:</b> +4 National Supremacy; +2 Ethnostate, Cultural Exclusion; −1 Subjecthood; −2 Cosmopolitanism; −4 Multiculturalism<br><b>Centralization:</b> +2 Centralized; +1 Devolved; −1 Confederation; −2 Decentralized, Fragmented<br><b>Diplomacy:</b> +2 Jingoism; +1 Flexible Policy; −1 Collective Security; −2 Pacifism | Internationalist | Liberals in divided nations | National Sovereignty (1840) |
| Internationalist | <b>Citizenship:</b> +4 Cosmopolitanism; +3 Multiculturalism; −1 Cultural Exclusion; −2 Subjecthood, Racial Segregation; −3 National Supremacy; −4 Ethnostate<br><b>Diplomacy:</b> +4 Collective Security; +1 Just War Doctrine, Pacifism; −2 Armed Neutrality; −3 Ultramilitarism; −4 Jingoism<br><b>Migration:</b> +2 Encouraged Immigration; +1 No Borders, No Migration Controls, Regulated Migration; −1 Quota Migration, Deportation; −2 Closed Borders | Nationalist | Laborists, socialists, later Liberals | The Labor Movement (1850) |
| Militarist | <b>Diplomacy:</b> +4 Jingoism; +2 Ultramilitarism, Ideological Interventionism; −1 Just War Doctrine; −2 Collective Security; −4 Pacifism<br><b>Conscription Model:</b> +2 Service by Requirement; +1 Scraping the Barrel; −2 No Conscription<br><b>Military Readiness:</b> +4 Rearmament; +3 Total War; +1 Armed Peace; −2 Peacetime; −4 Demobilised | Pacifist | Conservatives, Monarchists | Start |
| Pacifist | <b>Diplomacy:</b> +4 Pacifism; +2 Collective Security, Armed Neutrality; +1 Just War Doctrine; −2 Ideological Interventionism; −4 Ultramilitarism, Jingoism<br><b>Conscription Model:</b> +2 No Conscription; −1 Inherited Service, Service by Requirement; −2 Impressment, Scraping the Barrel<br><b>Military Readiness:</b> +4 Demobilised; +2 Peacetime; −1 Armed Peace; −3 Rearmament; −4 Total War | Militarist | Laborists, Clergy | Geneva Convention (1865) |
| Colonialist | <b>Colonization:</b> +4 Colonial Resettlement; +3 Indirect Colonization, Colonial Exploitation; +2 Frontier Colonization, Neo-Imperialism; −4 No Colonial Affairs, Decolonization | Anti-Colonialist | Capitalists, Navy, Clergy | Start |
| Anti-Colonialist | <b>Colonization:</b> +4 Decolonization; +3 No Colonial Affairs; +2 Nation Building; −2 Indirect Colonization; −3 Neo-Imperialism; −4 Colonial Resettlement, Colonial Exploitation | Colonialist | Liberals, socialists | Start |
| Blue Water | <b>Navy Model:</b> +4 Capital Fleet; +2 Raiding Fleet; +1 Diplomatic Fleet; −1 Merchant Fleet; −3 Coastal Defense; −4 No Permanent Navy | Land Power | Navy | Start |
| Land Power | <b>Navy Model:</b> +4 Coastal Defense; +1 Merchant Fleet, No Permanent Navy; −2 Raiding Fleet; −4 Capital Fleet<br><b>Army Model:</b> +3 Professional Army; −1 National Militia; −2 Feudal Levies; −3 Abolished Army | Blue Water | Army | Start |
| Citizen Militia | <b>Army Model:</b> +4 National Militia; −3 Professional Army; −4 Private Military<br><b>Weapon Ownership:</b> +4 Mandatory Ownership; +2 Unregulated Firearms; +1 Gun Handouts; −3 Gun Control; −4 Military and Security Only |  | Ruralists, Patriots | Start |

#### Traits: Industry lobbies

| Trait | Views it adds | Opposite | Groups that often have it | From |
|---|---|---|---|---|
| Farm Lobby | <b>Industrial Policy:</b> +4 Agriculture Focus |  | Landowners, Ruralists | Start |
| Extraction Lobby | <b>Industrial Policy:</b> +4 Extraction Focus<br><b>Environmental Protection:</b> +3 No Environmental Laws; +1 Forest Protection; −1 Nature Conservation; −2 Pollution Controls; −3 Emission Controls; −4 Net Zero, Industry Bans | Green | Owners and workers of mines | Start |
| Light Industry Lobby | <b>Industrial Policy:</b> +4 Light Industry Focus |  | Entrepreneurs | Start |
| Heavy Industry Lobby | <b>Industrial Policy:</b> +4 Heavy Industry Focus |  | Capitalists, Laborists | Start |
| Services Lobby | <b>Industrial Policy:</b> +4 Services Focus |  | Urbanists | Corporate Services (1950) |

"From" is when groups can first gain the trait. A tech there is a suggestion. The nine categories still without a trait are Officer Composition, Foreign Direct Investment, Personal Taxation, Financial System, Regulatory Structure, Research System, Insolvency Law, Financial Regulations and Commodity Regulations.

The old view traits acted on the axes. Nationalist, Internationalist, Federalist, Centralist, Interventionist, Laissez-Faire, Militarist and Pacifist are now normal traits that cover several categories.

#### Example starting traits

| Country | Group | Traits |
|---|---|---|
| United States | Landowners | Slaver, Free Trade, Federalist, Republican |
| United States | Liberals | Abolitionist |
| United States | Capitalists | Protectionist |
| United States | Clergy | Free Church |
| Britain | Laborists | Free Trade |
| Britain | Capitalists | Hard Money |
| Britain | Landowners, Conservatives, Monarchists | Constitutionalist |
| France | Liberals | Republican, Anti-Clerical |
| Prussia | Liberals | Nationalist |
| Prussia | Army | Land Power |
| Russia | Liberals | Land Reformer |
| Brazil | Landowners | Slaver |

### Laws

#### What a group thinks of a law change

```
opinion  = 30 × (view of the new law − view of the current law), traits included, limited to ±100
position = opinion + (amenability − 50) ÷ 2
```

A group supports a law it likes better than the current one, even if it doesn't like either. Position runs from −100 to +100.

| Position | The group |
|---|---|
| +20 or more | Supports |
| Between | Abstains |
| −20 or less | Rejects |

One step of difference is worth 30, which is enough to take a side. Amenability moves a group by 25 points at most, so a very willing group can let a law through that it mildly dislikes. The player can also [negotiate](#negotiation) to move a group one level up, from Rejects to Abstains or from Abstains to Supports.

**Example: Serfdom to Estate Society**

| Group | View of Serfdom | View of Estate Society | Opinion | At amenability 50 | At amenability 100 |
|---|---|---|---|---|---|
| Landowners | +2 | +1 | −30 | Rejects | Abstains (−5) |
| Monarchists | +1 | +2 | +30 | Supports | Supports (+55) |
| Bureaucrats | −1 | 0 | +30 | Supports | Supports (+55) |
| Ruralists | −2 | 0 | +60 | Supports | Supports (+85) |
| Laborists | −2 | −2 | 0 | Abstains | Supports (+25) |

**Changing the form of government.** On a new Governance Principles law, every group's position drops by 1.2 × Political Legitimacy. Nobody questions a government that is widely accepted. Without this rule, 9 of the 29 institutional and ideological groups would want to turn Britain into a republic on the first day. Across the world, 205 of the 331 countries start as monarchies.

| Legitimacy | Groups that want a republic in Britain | Groups that want a monarchy in the United States |
|---|---|---|
| 0 | 9 | 9 |
| 30 | 3 | 3 |
| 50 | 1 | 2 |
| 70 | 0 | 0 |

#### Passing a law

A law passes through three stages of 2 months each, 6 months in all. High Political Rigidity slows it down by up to 25%:

```
length of a stage = 2 months × (1 + 0.25 × rigidity)
```

| Stage | Length at rigidity 0 | At 50 | At 100 | What it is about |
|---|---|---|---|---|
| 1. Sponsorship | 2 months | 2¼ | 2½ | Someone in power has to want it. Most negotiating happens here |
| 2. Passage | 2 months | 2¼ | 2½ | The first vote |
| 3. Assent | 2 months | 2¼ | 2½ | The final vote or signature |
| Whole law | 6 months | 6¾ | 7½ | |

**Two slots.** The player and the government each have their own, so neither has to wait for the other:

- The **player's slot** holds the law the player is sponsoring.
- The **government's slot** holds a law that [the government starts itself](#laws-the-government-starts).
- The only limit is that both can't work on the same law category at once. While one side has a law in a category, the other can't sponsor one there.

Each stage has a **decider**, set by the Role of the Legislature law: either **seats** or the **strength of the head of state**. A stage is judged on its last day, so positions can change until then.

##### Pace of reform

At rigidity 50, a game from 1857 has time for about 76 laws from the player by 1900, 140 by 1936 and 343 by 2050, setbacks aside. The government can add up to 21, 39 and 96. There are 54 law categories, so there is plenty of time to change laws and to fail.

##### Who decides each stage

| Role of the Legislature | 1. Sponsorship | 2. Passage | 3. Assent |
|---|---|---|---|
| Executive Legislation | Head of state | Head of state | Head of state |
| Consultative Assembly | Head of state | Head of state, advised by seats | Head of state |
| Crown in Council | Head of state | Seats | Head of state |
| Separation of Powers | Seats | Seats | Head of state |
| Parliamentary Government | Seats | Seats | Seats |
| Rationalized Parliament | Head of state | Seats, passes unless over half of all seats reject it | Head of state |
| Directoral Government | Seats | Seats, needs 60% | Seats, needs 60% |
| Party-State Assembly | Head of state | Seats of the ruling party only | Head of state |

- **Advised by seats:** the assembly can't stop the law, but going against it costs 5 legitimacy.
- **Veto:** under Separation of Powers, a head of state who refuses stops the law. There is no override in the first version.

##### When seats decide

- **Sponsorship** looks only at the governing coalition. At least one of its groups has to support the law, and more of the coalition's seats have to support it than reject it.
- **Passage and Assent** look at the whole legislature. More seats have to support the law than reject it. Abstaining groups don't count, and a tie or a vote where everyone abstains is a rejection.
- **Without elections, seats are appointed.** Each group's seats equal its strength, updated on 1 January. 265 of the 331 countries in the 1857 setup start without elections, and 127 of those have a Consultative Assembly.

##### When the head of state decides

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

##### Setbacks

When a stage is rejected, because of the vote, a change of government or anything else, the player is asked to **cancel** the law or **continue** despite the setback.

- A law survives one setback. A second one cancels it.
- A change of government does not stop a law by itself. The new government judges the stage it is in.

**Details:**

- Continuing repeats the rejected stage at its full length.
- If no one in a new coalition supports a law that is still in Sponsorship, that counts as a rejection at once.
- A law cancelled in Passage or Assent costs 2 legitimacy, and can't be proposed again for 24 months.

##### After it passes

Groups that rejected the law lose a quarter of their position in approval of the government, as with executive orders. They don't lose amenability, because the player followed the rules.

##### Laws the government starts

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

**How often it would happen.** Tested on seven countries in 1857, with example populations, legitimacy 70 and the example traits:

| Country | Laws that qualify | Laws in a row before it runs out | First one it would start |
|---|---|---|---|
| USA | 2 | 1 | Public Schools to Religious Schools (80% of seats) |
| Britain | 1 | 1 | Intellectual Property Protections to Property Rights (70%) |
| France | 4 | 2 | Public Schools to Elite Schools (81%) |
| Austria | 3 | 1 | No Colonial Affairs to Frontier Colonization (83%) |
| Prussia | 0 | 0 | None |
| Russia | 0 | 0 | None |
| Brazil | 0 | 0 | None |

With the old axes, up to 33 laws qualified and Britain's government would have given up Parliamentary Government. Now most groups abstain on most laws, so 67% is a high bar. New laws come up when elections, traits or techs change what the government wants.

#### Negotiation

The player can talk to an interest group to move it to the next level on the law in progress: Rejects to Abstains, or Abstains to Supports. The player always has to give something up for it.

On a law the government started, it works in both directions: the player can also move a group one level down, from Supports to Abstains or from Abstains to Rejects, at the same kind of cost.

1. **Talking costs Negotiation Power**, paid up front.
2. **An event fires** with up to four choices.
3. **The player picks one.** If the group gets something, it moves up a level.

| Choice | What it means | Offered when |
|---|---|---|
| Money | Pay the group | Always |
| Promise a law | Pass a law the group wants within 5 years | There is a law it is interested in |
| Policy or cabinet post | Change a policy the way it wants, or give it a post | It wants one |
| Never mind | Half of the Negotiation Power comes back, and nothing changes | Always |

If the group is interested in several laws, or several policies and posts, the one it asks for is picked at random. Breaking a promise costs amenability and approval.

**Cost.** It depends on how strong the group is and how far it is from the next level, and Negotiation Efficiency scales it. Earlier notes and code call Negotiation Power "Debate Leverage". Formula:

```
cost = strength × points to the next level ÷ 10 × (0.5 + rigidity) ÷ (1 + negotiation efficiency)
```

| Group | Strength | Position | Next level | Points | Cost at rigidity 50 |
|---|---|---|---|---|---|
| Landowners | 26 | −60 | Abstains | 40 | 104 |
| Landowners | 26 | −30 | Abstains | 10 | 26 |
| Monarchists | 25 | 0 | Supports | 20 | 50 |
| Army | 14 | −30 | Abstains | 10 | 14 |
| Capitalists | 4 | 0 | Supports | 20 | 8 |

A strong group that strongly dislikes a law costs more than one law's whole budget, so it has to be won over in other ways.

An amenable group is already closer to the next level, so it is cheaper to win over.

**The head of state** can be negotiated with in the same way. They always belong to one interest group, and that group's strength sets the cost.

**Details**

- *Budget:* each law starts with its own 30 Negotiation Power and gains 10 × (0.5 + cohesion) every month until it ends, a repeated stage included. At cohesion 50 that is about 50 by the end of Sponsorship and 90 in all. The gain was 5 when laws took 12 months, so a law's total stays the same. What is left over is lost.
- *Level:* a group can be moved one level per law, up or down, and stays there until the law ends.
- *Interested in* a law or policy means its position on it would be +20 or more. The law has to be unlocked.
- *Money* comes from the country's treasury and grows with the group's strength and the country's GDP. It goes to the treasury of the group's party and raises corruption.
- *Cabinet post:* the group counts as part of the governing coalition, so it can sponsor laws, gains approval and is less militant. Its party stays where it is. Taking the post away before the government ends breaks the deal.
- *Policy:* changing it back within 24 months breaks the deal.
- *Promises:* one open promise per group. A broken one costs 30 amenability and 20 approval, or half of that if the player tried and the law was rejected. A kept one gives 10 amenability.

### Policies

Policies are what the government sets without a vote. They are the four budget doctrines from `Planning/economy_rework/ui_planning.md` §4.5: fiscal management, economic development, sociopolitical policy and military readiness.

Interest groups have views on policies as well as laws, on the same scale from −2 to +2. They are listed with each [group's views](#views-of-each-group), marked "(policy)".

| Doctrine | Options |
|---|---|
| Fiscal Management | Austerity, Debt Reduction, Balanced Budget, Steady Deficit, Expansionary |
| Economic Development | Laissez-Faire, Infrastructure First, Industrial Promotion, Developmental State |
| Sociopolitical Policy | Night-Watchman State, Order First, Paternalist, Welfare State |
| Military Readiness | Demobilised, Peacetime, Armed Peace, Rearmament, Total War |

## Actions

### Executive Orders

An executive order passes a law without a vote, where the structure of government allows it. It costs legitimacy, and the approval and amenability of every group that dislikes the direction it takes.

**Rules:**

- Orders are allowed where the head of state decides Sponsorship, and under Separation of Powers at double the legitimacy cost. Parliamentary and Directoral Governments can't use them.
- The head of state must not reject the law. So a change the government will never accept still needs a [movement](#revolutions).
- An order uses the player's slot: it can't be given while the player has a law running, and the player's next law or order has to wait 6 months, about as long as a law takes. It can't touch a category where the government has a law running.

**Costs:** 5 legitimacy, plus 1 for every 5% of power held by groups that reject it. Each of those groups loses a quarter of its position in approval and a fifth in amenability. Landowners at −60 would lose 15 approval and 12 amenability.

### Debates

See [Passing a law](#passing-a-law) and [Negotiation](#negotiation). 

### Elections

Elections turn popularity, weighed by who can vote, into seats. Seats stay fixed until the next election.

**Votes**

```
votes = followers × right to vote × turnout × campaign × Political Parties law
```

- *Right to vote* comes from Distribution of Power, for each pop class.
- *Turnout* rises with the class's consciousness.
- *Campaign* is between 0.9 and 1.1, set by how much of its treasury the party spends compared with the others.
- Seats are shared out in proportion to votes. They are held by each group, and a party's seats are the sum of its groups'.

**What the Political Parties law does**

| Law | Effect on elections |
|---|---|
| Only Underground | Parties that don't fit with the head of state's party (under 55) are banned and marginalized |
| Harassment | Parties outside the government get 40% fewer votes |
| Patronage Politics | Parties in the government get 25% more votes |
| Non-Secret Ballots | Institutional groups get 25% more votes, since landlords and employers are watching |
| Secret Ballots | None: votes count as they are |
| Non-Partisan Commissions | None, and every election raises legitimacy |

The Political Parties law only acts on election results, except for the ban under Only Underground, which also applies without elections. Other laws, such as Governance Principles, Distribution of Power and Anticorruption, change how much strength and money interest groups have. Money is kept by parties, so in practice these laws change how much each group brings in for its party.

**Why Only Underground bans only unfriendly parties.** The first version banned every party outside the government. Marginalized parties can't join a government, so in the 261 countries that start with this law the government could never change except by revolution. A ruler tolerates factions that suit them.

**When elections happen (for playtesting)**

Every country that holds elections has a 4-year term for now. The Election Cycles law decides whether there can be an early one:

| Election Cycles law | Early elections |
|---|---|
| No Elections | No elections at all. Seats equal strength |
| Snap Elections | When the player calls one or a government collapses |
| Term and Snap Elections | When the player calls one or a government collapses |
| Term Elections | Never |

A snap election restarts the 4 years. One that the player calls gives no legitimacy, or the player could call one every three months to gain 10 each time. Snap Elections and Term and Snap Elections are the same until terms get their own lengths.

**Laws per term.** At rigidity 50, a 4-year term fits seven laws from the player if nothing goes wrong, or five if each has a setback. The government can add up to two.

**Pushing players to switch parties.** There is no timer. A government that has passed what its groups wanted has no one left to sponsor new laws, so the player needs a different coalition to change anything else. Meanwhile the government can also start [laws the player didn't ask for](#laws-the-government-starts).

### Revolutions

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

#### How a movement forms

Militant groups outside the government that want the same thing join a movement. It has one demand, taken from what its groups want most.

| Demand | When |
|---|---|
| A law | The groups all want the same law |
| A new government | They want several different laws, and to be in power to pass them |
| A new form of government | They want a different Governance Principles law. Legitimacy protects it, so this needs legitimacy below about 70 |
| Independence | Separatists or Independence Supporters lead it |

**Details:**

- A group joins at 50 militancy and leaves below 40.
- *Weight* is the average of a group's strength and popularity, because the street counts in a revolution. In an autocracy in upheaval, ideological groups hold 15% of the power but have 29% of the people. On strength alone, an autocracy would almost never face a revolution.
- A movement needs at least 10% weight. It ends when it falls below that.
- A country has one movement at a time, plus one for independence.

#### Pressure

Pressure runs from 0 to 100. It grows with the movement's strength and militancy, and slower when legitimacy is high. Formula:

```
pressure per month = weight × average militancy ÷ 200 × (1.2 − legitimacy ÷ 100), at most 8
```

| Weight | Militancy | Legitimacy | Per month | Months to 100 |
|---|---|---|---|---|
| 15 | 60 | 70 | 2.2 | 44 |
| 20 | 60 | 60 | 3.6 | 28 |
| 30 | 70 | 50 | 7.3 | 14 |
| 45 | 80 | 20 | 8 | 13 |

The limit of 8 means the player always has at least a year. The player gets an alert when a movement forms, and again at 50 and 75.

#### What the player can do

| Answer | What happens | Cost |
|---|---|---|
| Concede | The demand is met at once and the movement ends. Its groups lose 30 militancy | 10 legitimacy, and the approval of every group that rejects the demand |
| Negotiate | One group leaves the movement, drops to 40 militancy, and can't rejoin this movement. It uses the normal negotiation event, so the player also gives something up | Negotiation Power |
| Repress | Pressure falls by 25, times 0.5 to 1.5 depending on the Internal Security law. Possible every 3 months | 5 legitimacy, and 5 militancy more for its groups |
| Ignore | Nothing | None |

- A movement brings its own Negotiation Power: 30 at the start, then 5 × (0.5 + cohesion) a month. That is half of what a law gains, because movements last longer. The cost of talking uses militancy above 40 in place of points to the next level. A group with 15 strength and 70 militancy costs 45 at rigidity 50.
- Repression mostly buys time. Without real security services a large movement still breaks out. With average ones it is held back while legitimacy drains to nothing. Only a police state can crush one, and it comes out with much less legitimacy.

**Backing a movement.** The player can support a movement on purpose, at a heavy cost in legitimacy. It is the only way to force a change that the government will never pass. It costs 20 legitimacy, and 25 approval and amenability with every group in the government. Pressure then grows by 3 more a month, even above the limit of 8, and the player can't repress the movement.

#### When pressure reaches 100

The result depends on how strong the movement is against the government, and on which side the Army takes.

| Army | Movement | Result |
|---|---|---|
| Joins the movement | Any | Coup, with little fighting |
| Loyal | Strong | Civil war |
| Loyal | Weak | Unrest and strikes |

**Details:**

- **The Army joins** if it supports the demand (+20 or more) or its approval of the government is below 25. Otherwise it is loyal.
- **A movement is strong** at 40% or more of the two sides together: its weight ÷ (its weight + the ruling coalition's weight). The Army is left out of both. A movement of 30 against a government of 50 has 38% and causes unrest. One of 35 against 45 has 44% and starts a civil war.
- **Unrest and strikes** last 12 months, with lower stability and output. Pressure goes back to 50, so the problem isn't solved.
- **Independence** follows the same rules. Separatists fight for the states where their culture is the majority, and a subject fights its overlord.
- **Tribes and very small countries** have no civil wars. A strong movement replaces the chief or ruler instead.

#### Afterwards

If the revolution wins, the player carries on as the new government, because the player is the soul of the state. In a civil war the player chooses a side.

**Details:**

- **The movement wins:** its demand is met, its groups form the government, any laws in progress are cancelled, legitimacy is set to 40 and rigidity falls by 20.
- **The government wins:** the movement's groups lose 40 militancy and half their strength, which returns over 5 years. Legitimacy rises by 10.
- No new movement forms for 3 years after an outbreak or a concession, except one for independence.
- **The AI** concedes if its own groups don't reject the demand, represses if its Internal Security law is harsh, and negotiates otherwise. It never backs a movement.

If the player's side loses a civil war, it is a normal HOI4 defeat. Otherwise choosing a side wouldn't matter.

## Build order

Design is finished first. Then:

1. Interest groups, calculated for display only.
2. Parties, coalitions and elections. The link to HOI4's own ideologies is decided at this step, and ignored until then.
3. Opinions on laws, and debates.
4. National values, executive orders and revolutions.
5. The AI, then every country.

**How the AI picks laws.** When its own slot is free, it looks at the laws its coalition or head of state would sponsor, drops the ones that would fail a later stage as things stand, and picks the one with the most support in the government. It keeps promises first. The government's slot works for it as it does for the player.

Each step is tried on the USA, Britain, Prussia and Russia before the rest.

## Open questions

None. Everything needed for build step 1 is agreed, and the design is ready for a final review.

## Left for later

- Another pass over the [views of each group](#views-of-each-group), and traits for the nine categories without one.
- Overriding a head of state's veto with two thirds of the seats.
- Parties merging.
- Asking a group not to change parties during the three-month alert, at a cost in amenability.

## Decision log

| Date | Decision |
|---|---|
| 2026-12-27 | The new system stays separate from the old one, with its country setup in `_eoanbr_history_1857.txt` |
| 2026-12-27 | Institutional and ideological groups share one pool of people |
| 2026-12-27 | Political Rigidity decides whether people and power gather in institutional or ideological groups |
| 2026-12-27 | Seats and strength are separate. Seats are set at elections, strength changes monthly |
| 2026-12-27 | Government type comes from three laws, with no separate value |
| 2026-12-27 | Laws are scored on axes, and interest traits cover the exceptions (replaced: groups have views on specific laws) |
| 2026-12-27 | Interest groups also have a willingness to work with the player beyond their views |
| 2026-12-27 | Executive orders cost legitimacy, approval and amenability |
| 2026-12-27 | Policies are the four budget doctrines |
| 2026-12-27 | The player is the soul of the state, needs a sponsor in the coalition, and carries on after losing an election |
| 2026-12-27 | Tribes and very small countries have two to four groups and no debates (replaced: they use all three stages) |
| 2026-12-27 | A law takes 18 months by default (replaced: 12 months) |
| 2026-12-27 | Approval is of the government, amenability is to the player, and they stay separate |
| 2026-12-27 | Consciousness is kept per pop class. Attraction is worked out monthly and not saved |
| 2026-12-27 | Particularist groups join the two normal types and appear only in the right context |
| 2026-12-27 | Laws pass through three stages of 12, 3 and 3 months (replaced: 4 months each), each decided by seats or by the head of state's strength |
| 2026-12-27 | In an autocracy the head of state is the sponsor, and laws take as long as anywhere else |
| 2026-12-27 | Deals can offer a promised law, a cabinet post, money or a policy change. Breaking one costs amenability and approval |
| 2026-12-27 | The deciders for all eight legislature laws are set. No veto override in the first version |
| 2026-12-27 | Negotiation Power (was Debate Leverage) moves a group one level. Its cost depends on strength and distance, scaled by Negotiation Efficiency |
| 2026-12-27 | The conditions for the six contextual groups are set |
| 2026-12-27 | Tribes use all three stages |
| 2026-12-27 | Each stage takes 4 months, 12 in all. This replaces the 18 months above. No second law slot (replaced: 2 months each, and two slots) |
| 2026-12-27 | Negotiating always costs something: pay Negotiation Power, then choose money, a promised law, a policy or post, or never mind for half back |
| 2026-12-27 | The head of state belongs to one interest group and can be negotiated with |
| 2026-12-27 | A law survives one setback. The player chooses to cancel or continue |
| 2026-12-27 | Legitimacy, rigidity and cohesion each have one job in passing laws |
| 2026-12-27 | A group is in one party at a time. It joins at 60 fit and leaves below 45, adjusted by party type |
| 2026-12-27 | The player is alerted three months before groups change parties |
| 2026-12-27 | A group without a party founds one with 15% of all strength, or together with another group without a party |
| 2026-12-27 | Parties pull their groups 25%, 50% or 75% toward the party line |
| 2026-12-27 | The player chooses the government. Its share of the seats above or below 55% gives (10 at most) or costs legitimacy |
| 2026-12-27 | Governments have no time limit. Below 20 cohesion the worst-fitting partner leaves, which can trigger a snap election |
| 2026-12-27 | The eight axes are the baseline, and Equality means rank, not money (replaced: no axes) |
| 2026-12-27 | Groups have the same base values in every country. Traits, leaders and events change them, and techs and events add traits over time |
| 2026-12-27 | Traits either act on specific laws or shift views on an axis (replaced: all act on laws). No limit per group, but used sparingly |
| 2026-12-27 | Traits come from the 1857 setup, techs, events and leaders. A leader's trait leaves with them |
| 2026-12-27 | The first list has 31 issue traits and 10 view traits. An issue trait always beats a group's general views on its own subject (replaced: one kind of trait, worth 30 a point) |
| 2026-12-27 | Political Legitimacy protects the form of government: positions on a new Governance Principles law drop by 1.2 × legitimacy |
| 2026-12-27 | In a monarchy with Separation of Powers, the monarch's party leads |
| 2026-12-27 | Militant groups outside the government form a movement with one demand. The player can concede, negotiate, repress or ignore it, or back it at a heavy cost |
| 2026-12-27 | At full pressure a movement ends in unrest, a civil war or a coup, depending on its strength and the Army. Civil wars should be rare |
| 2026-12-27 | If a revolution wins, the player carries on as the new government. In a civil war the player chooses a side |
| 2026-12-27 | Revolutions count popularity as well as strength. Losing a civil war is a normal HOI4 defeat |
| 2026-12-27 | All remaining proposals are signed off, including the law scores as a baseline (replaced: no axes) and the changes to the default parties |
| 2026-12-27 | Every interest group is unlocked by a Socio-Economics or Humanities tech, except Tribalists. Urbanists and Ruralists are unlocked together |
| 2026-12-27 | HOI4's own ideologies are ignored until build step 2 |
| 2026-12-27 | Every election term is 4 years for playtesting, which fits four laws (replaced: seven, plus two from the government) |
| 2026-12-27 | A snap election is held three months after it is called and restarts the term |
| 2026-12-27 | At most three coalitions are offered, and none under 20 cohesion unless it is the only one |
| 2026-12-27 | Minority governments are allowed. Countries without elections use the same coalition rules |
| 2026-12-27 | The coalition can start a law without the player if at least 60% of seats (replaced: 67%), and the head of state where they have a say, support it |
| 2026-12-27 | Government laws start at most every 2 years, with 3 months' warning, and the one with the most seats behind it goes first |
| 2026-12-27 | The player can't cancel a government law, but can negotiate groups down, and can cancel it after a setback |
| 2026-12-27 | Laws take 6 months, 2 per stage, and up to 25% longer at full rigidity |
| 2026-12-27 | The player and the government have separate law slots. They can't both work on the same law category |
| 2026-12-27 | No more political axes. Interest groups have views from −2 to +2 on specific laws, as in Victoria 3, and don't care about every category |
| 2026-12-27 | Traits add views from −2 to +2 (replaced: −4 to +4), worth 30 a point, and can cover laws a group had no view on |
| 2026-12-27 | Approval starts lower and follows what each group thinks of the current laws |
| 2026-12-27 | The first version of the group views and the new traits is accepted for now, with another pass later |
| 2026-12-27 | Full rigidity makes a law take 25% longer: 7½ months instead of 6 |
| 2026-12-27 | The three-month warning of a government law reserves its category |
| 2026-12-27 | Traits run from −4 to +4, so they have the last word on their main subject |
| 2026-12-27 | A law the government starts needs 67% of all seats instead of 60% |
| 2026-12-27 | A law the government starts is never dropped automatically during the three-month warning |
| 2026-12-27 | The approval and fit formulas based on views are agreed |

## Scripted Effects

## Scripted Triggers

## Scripted Localisation

## Modifiers
