# Creating content

For anyone writing events, decisions, missions, focus trees or scripted wars for EoaNBR, people and agents alike.

- **Why these rules exist:** `vision_and_ground_rules.html`
- **How the shared systems will work:** `world_systems_design.md`
- **How finished content gets checked:** `content_review_guide.md`

## The short version

1. Start things from **causes**. Use dates only near a bookmark's start.
2. Ask about **roles**, not tags or people.
3. Give everything an **ending** that needs nobody in particular.
4. Make history the **best** road, not the only one.
5. **Clean up** on every ending, in one place.
6. **Test it wrong**: with the country gone, the leader dead, the war lost.

---

## Before you write: the one-page plan

Answer these first. If you can't answer one, that's the part that will break.

| Question | Example: a crisis over Crete |
|---|---|
| What **causes** it? List at least two ways in | Unrest among Greeks under foreign rule, or a weak ruler and an ambitious Greece |
| Who has which **role**? | Holder: whoever owns Crete. Claimant: whoever leads the Greeks. Patrons: Great Powers with an interest |
| What can **happen**? List every result, the dull ones too | Autonomy, union, crushed, a war, nothing changes |
| What does each result **leave behind**? | A grievance, a flag for later content, land |
| How does it end if **nobody acts**? | After a year it lapses, and the unrest stays |
| Why would a sensible player follow **history** here? | Autonomy is cheap and keeps the patrons happy |
| What if it **already happened**, or can't? | Crete is Greek already: never starts |

---

## Rules

### 1. Causes

- Write the trigger as the reason: unrest, debt, a claim, a lost war, a weak government.
- Give important events **at least two ways in**, and let the causes add up. One missing cause makes it later or smaller, not impossible.
- **Dates are allowed** in the first years after a bookmark's start (up to about 1870 for the 1857 start), for things already under way. Even then, give it an ending.
- Elsewhere a date can be a **floor** ("not before 1880") or raise the odds. It can't be the reason, and there's no upper limit: `date < 1882.1.1` means it never happens if someone is late.

```
# Avoid
trigger = { tag = RUS  date > 1877.4.1  date < 1878.1.1 }

# Better: whoever protects the Balkan Slavs, when the Ottomans are weak and unrest is high
trigger = {
	is_great_power = yes
	NOT = { tag = OTO }
	OTO = { has_stability < 0.35  has_war = no }
	has_global_flag = balkan_uprising_ongoing
}
```

### 2. Roles

- Use what the role *is*: `owner` or `controller` of the state, `is_great_power`, an alias (`toi/common/country_tag_aliases/tag_aliases.txt`), a flag set by whoever unified the country.
- A tag can be right (a country's own focus tree). Then use `original_tag` so civil wars and cosmetic names don't break it, and say what happens if another country takes over the role.
- Before you act on a country, check that it exists, is independent, and is not already at war or allied with the other side.

### 3. People, parties and government

- **People are a bonus.** "A capable chancellor" can be Bismarck at good odds or someone else at worse ones.
- **Never check a leader's displayed name.** Use the character's id, and give a result for when that character isn't in charge.
- Ask what kind of government it is, not which ideology group. Until the shared triggers exist, put your check in a scripted trigger with a clear name, so it can be changed in one place.
- Every branch works under any government, even if it's worse. If a branch truly can't, hide it with `allow_branch` and give that country something else to do.

### 4. Wars

**Every war you start needs all five:**

1. **A cause** the player can see.
2. **Aims**: what each side wants. Avoid `annex_everything` unless a country really is meant to disappear.
3. **A timed ending**: a mission with `days_mission_timeout`, whose timeout makes peace on terms that fit the situation.
4. **A stalemate result**: what happens if nobody moves.
5. **An ending for allies**: a white peace between two countries doesn't free the others (tested). Go through the `enemies` array on both sides.

Copy the Seven Weeks War: `PRS_mission_german_war` in `toi/common/decisions/eoanb_PRS_decisions.txt`. Each side has its own goal, 365 days on the clock, and a timeout that makes peace and clears flags, ideas and missions.

```
example_war_mission = {
	allowed = { always = no }            # Started by script
	available = { example_side_is_winning = yes }
	is_good = yes
	days_mission_timeout = 365
	complete_effect = { example_war_won = yes }
	timeout_effect = { example_war_stalemate = yes }   # Always makes peace
	cancel_trigger = { example_war_is_over = yes }     # Capitulation, or a side is gone
	cancel_effect = { example_war_cleanup = yes }
}
```

- **Never give a winning side a white peace.** Give it what it has won so far.
- Expeditions overseas get dearer every year and always have a "bring them home" option, also after a change of government.
- Call `example_war_cleanup` from **every** ending.
- **Negotiated peace is the norm**, in big wars too. HOI4's peace conference is only for the complete destruction of an enemy.
- When the war system exists (`world_systems_design.md`, section 7), use `war_start_limited` instead. It does points 3 to 5 for you.

### 5. Focus trees

- **Every focus that can become impossible needs a `bypass`** for when its goal is met or gone, or `bypass_if_unavailable = yes`. This covers focuses that need a certain owner, war, country, government or date.
- **No dead ends.** From any result, the player must have something useful to do. Check both sides of each exclusive choice.
- **Write broad branches**: "reform or repress", "army or navy", "who gets the land". A branch about one person's plan ages badly.
- **Don't gate a trunk on luck or on another country's choice.** Put that on a side branch.
- When a tree is replaced, decide what happens to focuses already done, and to the country that isn't ready for the new one.
- A tree should not simply end. The last focuses should lead into decisions or a new tree.

### 6. AI

- The historical choice gets a higher weight (2 to 4 times), and with Historical AI more (about 10 times).
- **Never set the other choices to zero because history is on.** If the historical choice isn't available, the AI freezes.
- React to the situation first: is it winning, broke, threatened?

```
ai_will_do = {
	base = 10
	modifier = { factor = 3  is_historical_focus_on = yes }
	modifier = { factor = 0.2  has_stability < 0.3 }
	modifier = { factor = 0  has_war = yes }        # Zero only for "makes no sense now"
}
```

### 7. Economy

- Change real things: laws, treasury, investor confidence, sector capital, shipping, through the documented wrappers in `toi/documentation/economy_docs.md`.
- Don't fake the economy with an idea named after a crisis. Don't set a bubble or a bank's status. To cause a crisis, use `economy_mania_start` and `economic_crisis_shock` (`world_systems_design.md`, section 10).
- A payment between countries leaves one treasury and enters another.

### 8. Diplomacy and rewards

- A country that gains a lot, or arms fast, should make others uneasy. Getting rich shouldn't. Until the Balance of Power exists, do it with opinion, guarantees and wargoals.
- No free annexations. A union needs a reason that would hold in that game, a check that the target exists and agrees or has lost, and a way to refuse.
- Every guarantee, access, faction and AI strategy you add needs a moment when it's removed.

### 9. Military content

- Don't give a weapon by date. Give demand (experience, breakthrough progress) or a bonus to research it.
- Never require an MIO. They need a DLC. Special Projects don't.
- Don't gate on `has_dlc` unless there's a version for players without it.

### 10. Text

- Event texts mustn't state things that may be false in this game. Use the scripted names (`[FROM.GetNameDefCap]`), or write variants for the main cases.
- Tell the player the reason it happened and what each option leads to.

---

## Recipes for common situations

| Situation | Do |
|---|---|
| Germany or Italy unifies | It always happens in the end, so never write a result that rules it out for good. Change its popular support, its opponents or its leader. One formation effect used by every route and leader (`world_systems_design.md`, section 18) |
| Another nation unifies | Give the lead to whoever controls enough of the nation and has beaten or won over the main opponent. This one can fail |
| A crisis is settled | Say if it was fair or a humiliation. A fair one calms the world for a while, a humiliation comes back |
| A claim inland in Africa | Check for medicine, river transport and weapons, not a year. Coasts are always open |
| A colony or client is set up | A cost that grows, three exits (leave, hand over, take over), and what a new government at home does |
| A conference | Hosts and guests by role. A result for each question, even if a guest is missing. A country that isn't invited can react |
| A revolution | Builds from legitimacy, hunger, defeat. Success, defeat and compromise. The new country inherits what the old one owed and wanted |
| A dynasty or succession | A list of candidates that skips missing ones, and always ends with someone |
| A technology or weapon | Civilian technology makes it possible, need makes it wanted |
| A gold rush or discovery | A place with a known or potential deposit, someone there to find it, and an ending when it runs out |

---

## Before you call it done

- [ ] Two ways in, and no date as the only reason.
- [ ] No tag, name or party that a successor could replace.
- [ ] Every start has a timed end. Every end runs the same cleanup.
- [ ] Every flag you check is set somewhere, spelled the same. Every flag you set is read somewhere, and cleared if the situation can return.
- [ ] Every event that needs a caller has one. Every event you call exists.
- [ ] Every focus that can become impossible has a bypass.
- [ ] The AI has a choice in every situation, with history on and off.
- [ ] `redux-eco-sim/bin/ecosim_cli.exe check --parse-only --mod-dir toi` is clean, and so is `error.log` after a test.
- [ ] **Tried in-game with the console**: the historical case, a country missing, the war lost, the war stuck, a different government.

If one of the last can't be done, say so when you hand it over.
