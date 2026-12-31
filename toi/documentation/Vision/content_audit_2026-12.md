# Content audit, December 2026

What breaks when a game leaves history, found by reading the mod's files on 2026-12-29. Nothing was fixed, and nothing here was tested in-game.

- **confirmed**: a second reviewer tried to disprove it, followed the code and couldn't.
- **needs a test**: it depends on how the engine behaves, or the second reviewer didn't follow every line. Treat it as a lead, not a bug.
- 28 first-draft findings turned out to be wrong and aren't listed.
- Most high findings were checked a third time, which changed several. Expect a few mistakes among the medium and low ones, and check before you fix.
- Line numbers are from commit `1ec078ec8` or shortly before it, so they may move by a few lines.
- Rules: `vision_and_ground_rules.html`. How to review: `content_review_guide.md`. When you fix one, delete its entry.

| | Critical | High | Medium | Low |
|---|---|---|---|---|
| Confirmed | 0 | 23 | 136 | 95 |
| Needs a test | 0 | 4 | 37 | 21 |


## Mexico and France

### 01-10 · Spain's Er Rif and Casablanca mission timeouts test the Cochinchina flag, so the Spanish-Moroccan war is never made peace by them

**High** · `forever-war` · confirmed

- **Scenario:** Spain invades Morocco. If the Er Rif or Casablanca mission times out, the every_country loop in timeout_effect sends white_peace to Morocco's side only when Spain (or its overlord) has SPR_cochinchina_intervention_flag. Spain's Moroccan war sets SPR_morocco_intervention_flag instead, so the peace does not run and the Spanish-Moroccan war stays on.
- **Why:** The timeout blocks were copied from the Cochinchina file, and the flag name was not changed.
- **Fix:** Replace SPR_cochinchina_intervention_flag with SPR_morocco_intervention_flag in the four timeout checks, then test a timeout with Spain as a subject and as an overlord.
- **Where:** `toi/common/decisions/eoanb_expedition_morocco.txt:260-305`, `toi/common/decisions/eoanb_expedition_morocco.txt:275`, `toi/common/decisions/eoanb_expedition_morocco.txt:292`, `toi/common/decisions/eoanb_expedition_morocco.txt:432-476`, `toi/common/decisions/eoanb_expedition_morocco.txt:446`, `toi/common/decisions/eoanb_expedition_morocco.txt:463`

### 01-12 · Cochinchina's leave events have their direct peace calls commented out and use a helper whose ROOT may not be the pair

**High** · `forever-war` · needs a test

- **Scenario:** A Spanish or French pull-out from Cochinchina runs nested every_country loops over Spain and its subjects, then Vietnam (VIN) and its subjects, and calls generic_effect_give_me_peace. That effect loops over the enemies of the current scope and calls white_peace = ROOT. The direct white_peace = PREV lines that would make the Spain-Vietnam peace are commented out. If ROOT is Spain, the loop never makes peace between Spain and Vietnam, because Spain is not its own enemy.
- **Why:** The helper's scope and ROOT do not match the nested loops, and the direct calls were replaced by the helper without the pair being passed in.
- **Fix:** Restore the direct white_peace = PREV calls inside the nested loops, or rewrite the helper to take explicit FROM and PREV parameters. Test with a Vietnamese subject and an ally.
- **What was checked:** Confirmed the commented-out direct calls and the helper's body. Whether the enemies array behaves as the code assumes, and what ROOT is in each event, could only be settled in game.
- **Where:** `toi/events/eoanbr_cochinchina_events.txt:387-390`, `toi/events/eoanbr_cochinchina_events.txt:405-408`, `toi/events/eoanbr_cochinchina_events.txt:488-491`, `toi/events/eoanbr_cochinchina_events.txt:503-506`, `toi/events/eoanbr_cochinchina_events.txt:538-541`, `toi/events/eoanbr_cochinchina_events.txt:573-576`, `toi/events/eoanbr_cochinchina_events.txt:922-925`, `toi/common/scripted_effects/eoanbr_generic_effects.txt:3-8`

### 01-1 · Spain's Veracruz invasion timeout drops Mexico intervention flags but leaves Spain at war with Mexico, and the way out disappears

**Medium** · `forever-war` · confirmed

- **Scenario:** Spain invades Mexico (event SPR_mexican_expedition.18 declares annex_everything wars on MEX). The Veracruz port mission (365 days) is not finished in time, so its timeout fires SPR_mexican_expedition.23 on Spain. Event 23 clears the Spanish intervention flag and the debt globals. It does not call white_peace, so the war with MEX stays on. The cancel decision SPR_mexican_expedition_cancel_invasion needs one of the intervention flags, which event 23 has just cleared, so the decision disappears. Nothing else starts the 364-366 chain on this path, because that chain only runs once Veracruz is taken.
- **Why:** Event 23 only clears flags. The mission timeout gives no peace, and the cancel decision's visibility depends on flags the timeout has cleared. The war ends only if Mexico capitulates through HOI4's own peace conference.
- **Fix:** Make the Veracruz timeout call white_peace against MEX for the intervener, then clear the flags. Keep one permanent exit decision whose visibility does not depend on the intervention flags.
- **Where:** `toi/common/decisions/eoanb_expedition_mexican.txt:591-640`, `toi/events/eoanbr_mexican_expedition_events.txt:1103-1142`, `toi/common/decisions/eoanb_expedition_mexican.txt:37-73`

### 01-11 · Spain's Moroccan Er Rif and Casablanca timeouts give no peace in the stalemate branch, and the city branch only moves cities

**Medium** · `forever-war` · confirmed

- **Scenario:** Spain declares annex_everything on Morocco when the invasion begins. When Er Rif or Casablanca times out, the timeout_effect first runs white peace only if the Cochinchina flag is set (see 01-10). If Morocco holds both Ceuta (1029) and Melilla (1030), the cities go to Morocco through event 13 (Spain side) and event 14 (Morocco side), and no peace is made. Otherwise the stalemate branch runs event 12 for each side, which has no white_peace. Morocco still holds other states, so the war never ends by script.
- **Why:** The timeout is written as a territory outcome, and only the gated first block makes peace, so a stalemate or a city outcome does not end the war.
- **Fix:** Make every timeout branch end the war with white peace (or a surrender check on state count) and keep the city transfer as an effect. Fix the flag as in 01-10.
- **Where:** `toi/common/decisions/eoanb_expedition_morocco.txt:306-336`, `toi/events/eoanbr_moroccan_expedition_events.txt:424-443`, `toi/events/eoanbr_moroccan_expedition_events.txt:444-491`

### 01-14 · Napoleon III falls only if Prussia, Baden, Wurttemberg or Bavaria takes state 18, so a Germany formed another way never ends the Empire

**Medium** · `tag-dependency` · confirmed

- **Scenario:** France starts on the Empire focus tree (france.txt). When state 18 changes control, the on_state_control_changed action fires nap_france.397 only if the new owner's tag is PRS, BAD, WUR or BAV. If Germany is unified as GER, or any other power takes state 18, Napoleon is never captured. The chain to third_rep_france.1 and load_focus_tree france_republic never runs, and France stays an Empire for the whole game.
- **Why:** The on_action lists German tags by name instead of testing whether the new owner is a German power.
- **Fix:** Test for any enemy of France in this war, or for whoever leads the Germans, instead of four tags.
- **Where:** `toi/common/on_actions/00_on_actions.txt:976-992`, `toi/events/eoanbr_napoleon_france_events.txt:4740-4766`, `toi/events/eoanbr_napoleon_france_events.txt:4794`, `toi/events/eoanbr_napoleon_france_events.txt:4811-4826`

### 01-15 · If France wins or survives the Franco-Prussian War with Napoleon III alive, nothing moves France from the Empire to the Republic

**Medium** · `soft-lock` · confirmed

- **Scenario:** France wins the Franco-Prussian War and FRA_Winner_of_FPW is set. Napoleon is not captured, so nap_france.397 never fires. The Republic is reached only through third_rep_france.1, which is called from the capture chain (line 4794) or from the Republic tree's FRA_end_french_empire, which is available = always no and sits inside that same tree. The Empire therefore runs to the end of the game with no route to a republic, monarchy or other government change.
- **Why:** The only route to the Republic tree is the Sedan capture chain, and the Empire tree has no branch that loads the Republic tree after an election or a coup.
- **Fix:** Add an Empire-end route that does not need Napoleon's capture, such as a focus or decision that fires third_rep_france.1 when the regime is weak or after a lost election. Say in the focus text whether a surviving Empire is intended.
- **Where:** `toi/events/eoanbr_napoleon_france_events.txt:4740-4766`, `toi/common/national_focus/france_republic.txt:32-50`, `toi/common/national_focus/france.txt:1-10`, `toi/common/decisions/eoanb_FRA_decisions.txt:2621-2661`

### 01-16 · The Franco-Prussian War has no timeout that ends it: if neither side meets its state goals, the war runs on with no scripted peace

**Medium** · `forever-war` · confirmed

- **Scenario:** Prussia declares the Franco-Prussian war (fraprswar.5). France's win mission needs Prussia to lose state 42 or 8 (or both) and has a 720-day timeout, which only sends a news item (fraprswar.21). Prussia's win mission has a 720-day timer and no timeout_effect at all. If neither side meets its conditions, no white peace is made, and the armistice (third_rep_france.11) and white peace (fraprswar.20) never fire. Only capitulation through HOI4's peace conference can end the war.
- **Why:** The 720-day timers were written as news, not as a war end, and the Prussian win mission has no timer effect.
- **Fix:** Give both missions a timeout_effect that makes white peace (or a state-based peace) so the war always ends. Keep the news as a warning.
- **Where:** `toi/common/decisions/eoanb_FRA_decisions.txt:2621-2666`, `toi/common/decisions/eoanb_FRA_decisions.txt:2651`, `toi/common/decisions/eoanb_FRA_decisions.txt:2667-2701`, `toi/common/decisions/eoanb_FRA_decisions.txt:2702`, `toi/events/eoanbr_franco_prussian_war_events.txt:265`, `toi/events/eoanbr_franco_prussian_war_events.txt:888-898`, `toi/events/eoanbr_franco_prussian_war_events.txt:969`

### 01-17 · Franco-Prussian War start: a Spanish succession event calls fraprswar.1 on Prussia, and the 1870 history call is bookmark-only

**Medium** · `tag-dependency` · confirmed

- **Scenario:** A campaign started in 1857 does not get the SPR 1870.1.1 history block, so that call only happens in games that start on or after 1870. For a campaign that reaches 1870, the Spanish succession event spain.52 (called from eoanbr_spain_events.txt:3825) runs PRS = { country_event = fraprswar.1 days = 12 }. If PRS does not exist (Germany unified under another tag), the call does nothing. fraprswar.1's trigger is commented out, so nothing else checks Prussia's state.
- **Why:** The 1870 history block is applied only at a 1870 start (dated history blocks do not fire in a running campaign), and the in-campaign entry point is the Spanish succession event, whose call also depends on PRS existing.
- **Fix:** Move the start to a flag set by German unification or by Prussia's government, and restore a real trigger on fraprswar.1. Keep the 1870 history call only for the bookmark.
- **Where:** `toi/history/countries/SPR - Spain.txt:452-545`, `toi/events/eoanbr_spain_events.txt:3825`, `toi/events/eoanbr_spain_events.txt:3868-3884`, `toi/events/eoanbr_franco_prussian_war_events.txt:12-31`

### 01-2 · If Mexico refuses the Veracruz offer, the intervening power has no visible exit unless the US has joined

**Medium** · `forever-war` · confirmed

- **Scenario:** Veracruz is taken, so event 366 fires on Mexico. A human Mexican player picks Refuse (366.b). Event 20 runs on each intervener and has only an OK option. SPR_mexican_expedition_final_yes is set only by the option at line 1790, which this path never reaches, and USA_mexican_intervention_flag is set only if the US joins. The cancel decision therefore stays hidden, and the war goes on until Mexico capitulates.
- **Why:** The cancel decision's visible block requires final_yes or the US global flag together with an intervention flag. Refuse sets neither of the first two.
- **Fix:** Set a flag that opens the cancel decision on Refuse, or give Refuse the same exit as the accept path. Drop the requirement that the US must have joined for cancel to show.
- **Where:** `toi/events/eoanbr_mexican_expedition_events.txt:1278-1309`, `toi/events/eoanbr_mexican_expedition_events.txt:1311-1329`, `toi/common/decisions/eoanb_expedition_mexican.txt:40-50`, `toi/events/eoanbr_mexican_expedition_events.txt:1790`

### 01-3 · Mexican intervention is keyed to tags MEX and MEC, so a Mexico run by the Empire (MXE) never gets the debt flags or missions

**Medium** · `tag-dependency` · confirmed

- **Scenario:** Event SPR_mexican_expedition.18 declares war on MEX only if country_exists MEX at the moment the expedition starts, and it sets MEX_Debt_Intervention_Flag only on MEX and MEC. The port and capital missions depend on that flag. If MEX no longer exists when the expedition starts (for example after the Empire has taken all its states), the wars are never declared and the missions never activate. Event 365 calls only MEX or MEC for event 366, with no branch for MXE.
- **Why:** The declaration and the flags are written for two tags, and they run at the start of the expedition, before the Empire is proclaimed. The trouble is a Mexico that has already lost its tag, not an Empire that holds Mexico City later.
- **Fix:** Set the debt flag and the declaration on whichever tag holds Mexico's capital at the time, using a shared flag or the owner of state 277. Add an MXE branch to events 365 and 366.
- **Where:** `toi/events/eoanbr_mexican_expedition_events.txt:999-1040`, `toi/events/eoanbr_mexican_expedition_events.txt:1177-1231`, `toi/common/decisions/eoanb_expedition_mexican.txt:525-535`, `toi/common/decisions/eoanb_expedition_mexican.txt:1139-1152`

### 01-4 · A Conservative (MEC) win in Mexico City leaves the wars with the Republic running, since the peace needs the US in the war

**Medium** · `tag-dependency` · confirmed

- **Scenario:** The capital mission completes for MEC (the else_if branch), which fires SPR_mexican_expedition.3634 on MEC. Inside that event, the MEX-only block (annex of MXE, event 31, clearing state flags) runs only when TAG = MEX. The white_peace loop against MEX runs only if the US has USA_mexican_intervention_flag. Without the US, nothing makes peace with MEX, and the interveners' wars with MEX stay on. The intervention flags are cleared, so the leftover war has no exit decision.
- **Why:** The MEX-only guard is in the immediate block, and the peace that would end the wars with MEX depends on the US flag, so an MEC win without the US leaves the wars running.
- **Fix:** Make the peace with MEX (and any Mexican holder) run on every Mexican win, not only when the US is in the war. Replace TAG = MEX in event 3634 with a shared Mexican-government test.
- **Where:** `toi/common/decisions/eoanb_expedition_mexican.txt:1139-1152`, `toi/events/eoanbr_mexican_expedition_events.txt:5192-5214`, `toi/events/eoanbr_mexican_expedition_events.txt:5271-5304`

### 01-5 · The Mexican Empire (MXE) has no state at the 1857 start, so it exists only after a later transfer of state 277

**Medium** · `unguarded-assumption` · confirmed

- **Scenario:** The MXE history file sets capital 277 at 1857.1.1, but state 277 is owned by MEX in history, so MXE owns no state at the start and does not exist (country_exists = no). The Empire can appear only when event 3613 gives state 277 to MXE (if an intervener controls it), and the proclamation event 3615 then runs MXE = { ... } and adds the core. If 3613 has not fired first, the proclamation's MXE blocks do nothing.
- **Why:** The history file gives MXE a capital but no state, so the Empire is not a country at the start. The ##REMOVE comment on its tag line is only a marker and does not change how the tag works.
- **Fix:** Create MXE from an explicit event when the Empire is proclaimed, and make the proclamation chain transfer state 277 before it runs MXE blocks. Remove the ##REMOVE marker or the stub history file once the design is settled.
- **Where:** `toi/common/country_tags/00_countries.txt:264`, `toi/history/countries/MXE - Mexican Empire.txt:1`, `toi/history/states/277-Mexico.txt:16`, `toi/events/eoanbr_mexican_expedition_events.txt:3323-3357`, `toi/events/eoanbr_mexican_expedition_events.txt:3439-3453`

### 01-6 · The US guarantee of Mexico set by the Mexican intervention is not cleared on the Republic-wins and Conservative-wins exits

**Medium** · `cleanup` · confirmed

- **Scenario:** The US sets a guarantee on Mexico when it joins (event 32.a at line 2227) or when the expedition starts (line 579). Pull-out and war-end events clear it (lines 633, 667, 2269, 2708, 2749, 2846, 2887), but the Republic and Conservative win path (event 3634 and the block at 5296-5302) clears only the US intervention flags. The guarantee on Mexico stays on afterwards, so the US can be drawn into later Mexican wars.
- **Why:** The guarantee clear was written into each exit separately, and the newer win path does not repeat it.
- **Fix:** Move the guarantee clear into one shared effect and call it from every exit, including event 3634.
- **Where:** `toi/events/eoanbr_mexican_expedition_events.txt:579`, `toi/events/eoanbr_mexican_expedition_events.txt:2227`, `toi/events/eoanbr_mexican_expedition_events.txt:633`, `toi/events/eoanbr_mexican_expedition_events.txt:2887`, `toi/events/eoanbr_mexican_expedition_events.txt:5296-5302`

### 01-7 · The Soledad pull-out counter is one SPR variable shared by the Mexican and Cochinchinese expeditions

**Medium** · `cleanup` · confirmed

- **Scenario:** SPR.SPR_soledad_conv_participants@SPR counts the pull-out votes. Mexico and Cochinchina both add to it. Mexico clears it only on its leave path (line 1894), and Cochinchina clears it on its own path (line 1242). A Cochinchinese vote that is never cleared leaves a stale count, so the next Mexican pull-out can end the war at once.
- **Why:** The variable has no per-expedition key, and only one user clears it on each path.
- **Fix:** Give each expedition its own counter, reset it when the expedition starts, and clear it at every leave.
- **Where:** `toi/events/eoanbr_mexican_expedition_events.txt:1622-1648`, `toi/events/eoanbr_mexican_expedition_events.txt:1894`, `toi/events/eoanbr_cochinchina_events.txt:966`, `toi/events/eoanbr_cochinchina_events.txt:1087`, `toi/events/eoanbr_cochinchina_events.txt:1242`

### 01-13 · Cochinchina's begin-invasion mission has an empty timeout, so a stalled invasion leaves its flags set

**Low** · `soft-lock` · confirmed

- **Scenario:** SPR_cochinchina_expedition_begin_invasion has days_mission_timeout 1180, and its timeout_effect contains only an empty hidden_effect. After 1180 days the intervention, ready and initial-yes flags stay set. The mission cannot be repeated (fire_only_once), so nothing clears them.
- **Why:** Only the Mexican and Moroccan timeouts were written to clean up, and this one was left as a placeholder.
- **Fix:** Copy the cleanup from the Mexican begin-invasion timeout (clear the flags, then fire the no-invasion event).
- **Where:** `toi/common/decisions/eoanb_expedition_cochinchina.txt:204-213`, `toi/common/decisions/eoanb_expedition_cochinchina.txt:167`

### 01-18 · Paris Commune events for France are never called, and one of them calls an event that does not exist

**Low** · `dead-trigger` · confirmed

- **Scenario:** CPR_event.1 (Cluseret returns) and paris_commune.1 (Republicans seize the cannons) have no callers anywhere in the mod. paris_commune.1 option 1 calls third_rep_france.02, which is not defined, so the call does nothing if the event is ever fired.
- **Why:** The commune file was written ahead of the Republic chain and was never connected to it.
- **Fix:** Connect paris_commune.1 to a commune trigger (Paris Republic declared, Napoleon captured, siege lost) and point it at an existing third_rep_france event, or move its text into the flavour news and delete the file.
- **Where:** `toi/events/eoanbr_paris_commune_events.txt:12-47`, `toi/events/eoanbr_paris_commune_events.txt:49-77`, `toi/events/eoanbr_paris_commune_events.txt:67`

### 01-19 · The France focus-tree weights would load the Republic tree for a game that starts after June 1870, though an 1857 start is safe

**Low** · `tag-dependency` · confirmed

- **Scenario:** The Empire tree weights FRA at 10, and the Republic tree weights FRA at 1, plus another 10 after 1870.6.1. A game that starts after 1870.6.1 therefore picks the Republic tree (11 against 10) while France is still an Empire. A game that starts in 1857 gets the Empire tree and is unaffected.
- **Why:** Tree selection by weight at start is not tied to the government that actually runs France at that date.
- **Fix:** Remove the date modifier from france_republic.txt, or make it depend on the Republic flag, so the tree chosen at start matches the government.
- **Where:** `toi/common/national_focus/france.txt:1-10`, `toi/common/national_focus/france_republic.txt:1-16`, `toi/events/eoanbr_napoleon_france_events.txt:4826`

### 01-9 · The global flag SPR_mexican_expedition_capital_defended is set on the capital mission timeouts and never read

**Low** · `cleanup` · confirmed

- **Scenario:** Each capital mission timeout branch sets the global flag. Nothing reads it, so it stays on for the rest of the game.
- **Why:** The capital branches set the flag four times, and the only checks in the mod are the ones that gate those same branches on it being unset.
- **Fix:** Delete the set calls, or add the branch that reads the flag.
- **Where:** `toi/common/decisions/eoanb_expedition_mexican.txt:759-812`

### Works well here

- **Cochinchina's ready-for-invasion step has a 1000-day timeout that sets the ready flags, so a stalled partner cannot block it:** A timeout that sets the gating flag is a clean bypass for a prerequisite that a player or AI never finishes. `toi/common/decisions/eoanb_expedition_cochinchina.txt:45-84`
- **The US join option in the Mexican intervention follows live war state, so it works with or without the US Civil War:** The triggers check current wars and power status, which keeps a third-party join from depending on the calendar. `toi/events/eoanbr_mexican_expedition_events.txt:2188-2205`


## Italy

### 02-1 · If the Two Sicilies reform or win against Garibaldi, Piedmont's road to Italy closes for good

**High** · `soft-lock` · confirmed

- **Scenario:** The Expedition of the Thousand can only be completed while the Two Sicilies are an autocracy. If they get a constitution first, it can't be, and it has no bypass. If the expedition starts and the Two Sicilies win, they annex Garibaldi's state and live on. Piedmont's next focus needs them not to exist, and there's no second try. Everything after it, Form Italy included, stays locked.
- **Why:** PIE_Expedition_of_The_Thousand checks NSC = { has_government = autocracy }. PIE_Negociate_with_Garibaldi checks NOT = { country_exists = NSC }. The historical road works: the expedition's war mission annexes the Two Sicilies when it's won or when it times out in 1862.
- **Fix:** Open the expedition for any government that resists union, at different odds. Give a lost expedition a follow-up: another war, a deal, or a north Italian state that counts as Italy. Let Form Italy need enough of Italy, not the end of one country.
- **Where:** `toi/common/national_focus/italy_sardiniapiedmont.txt:195`, `toi/common/national_focus/italy_sardiniapiedmont.txt:265`, `toi/common/decisions/eoanb_ITA_decisions.txt:2530-2610`

### 02-5 · The Papal Roman route (PAP_ave_roma) needs five other Italian tags gone, which a Piedmont-led unification never allows

**Medium** · `dead-trigger` · confirmed

- **Scenario:** PAP_ave_roma has two available blocks. The first only checks PAP_gave_up_unification. The second requires PIE, CBI, TUS, MOD and PRM to not exist (NSC is also in the list). In a Piedmont-led unification the PIE tag stays as the cosmetic tag holder, so the second block never passes and the Roman route cannot open.
- **Why:** The second available block depends on other countries' existence, which fails in the main Piedmont history. Two available blocks in one focus is a question for the engine.
- **Fix:** Replace the exists = no list with a check on the Italian formation flag (any country with is_literally_italy, and the Papal path not chosen). Merge the two available blocks into one.
- **Where:** `toi/common/national_focus/italy_papal.txt:2144`, `toi/common/national_focus/italy_papal.txt:2166`, `toi/common/national_focus/italy_papal.txt:1590`, `toi/common/national_focus/italy_papal.txt:2096`

### 02-6 · Tuscany's Italian formation does not bring Piedmont in: Piedmont stays a separate country with its own tree

**Medium** · `unguarded-assumption` · confirmed

- **Scenario:** TUS_focus_unification_of_italy completes by annexing CBI and calling ITA_Formation_of_Italy. That effect sets the Italian flag on Tuscany and clears Piedmont's flags, but does not annex Piedmont or make it a puppet. Piedmont stays a separate country with its own focus tree and no flag, so the new Italy has two Italian states, unless an event later annexes Piedmont (TUS_focus_diplomacy_with_sard does this, under an event condition).
- **Why:** Only the Piedmont branch annexes the other Italian states; the Tuscan branch does not.
- **Fix:** Have the Tuscan branch annex PIE with transfer_troops when Tuscany wins, or state in the focus text that Piedmont stays separate.
- **Where:** `toi/common/scripted_effects/eoanbr_italy_effects.txt:24`, `toi/common/scripted_effects/eoanbr_italy_effects.txt:180`, `toi/common/national_focus/italy_tuscany.txt:2263`, `toi/common/national_focus/italy_tuscany.txt:2088`

### 02-7 · The German Triple Alliance adds Piedmont by tag, so with Italy led by Tuscany or the Papacy no Italian member joins

**Medium** · `tag-dependency` · confirmed

- **Scenario:** Germany asks Italy to join. If Italy agrees, germany.11 creates faction_triple_alliance, adds AUS and then PIE, through PRS = { add_to_faction = PIE }. If Italy is led by Tuscany or the Papacy (or Piedmont has been renamed or annexed), the add quietly does nothing, and the faction has no Italian member. The Italian opinion modifiers still point at PIE.
- **Why:** Membership is written as the PIE tag, so any other Italian leader is missed.
- **Fix:** Find the Italian leader with the ITA alias (or any country with has_country_flag = is_literally_italy) and add that country to the faction.
- **Where:** `toi/events/eoanbr_germany_events.txt:455`, `toi/events/eoanbr_germany_events.txt:477`, `toi/events/eoanbr_germany_events.txt:500`, `toi/events/eoanbr_germany_events.txt:402`

### 02-8 · Italian decision categories require the Piedmont tag, so they stay hidden when Tuscany or the Papacy unifies Italy

**Medium** · `tag-dependency` · confirmed

- **Scenario:** The culture, referendum, Piedmont legislative, Piedmont diplomacy and minor-state influence categories require original_tag = PIE and has_cosmetic_tag = PIE_focus_ITA. The Zone C file has ten original_tag = PIE checks. If Tuscany or the Papacy unifies Italy, the cosmetic tag is never set on Piedmont, and these categories stay hidden for the rest of the game. The Monaco decisions run PIE = { country_event = monaco.1 }, so they do nothing for any other country.
- **Why:** The categories were written for the Piedmont route, and the Monaco decisions hard-code the PIE scope.
- **Fix:** Replace original_tag = PIE with the ITA alias and has_country_flag = is_literally_italy. Move the Monaco effect to the decision's own scope when the caller is Italian.
- **Where:** `toi/common/decisions/categories/_eoanb_Zone_C_decision_categories.txt:775`, `toi/common/decisions/categories/_eoanb_Zone_C_decision_categories.txt:850`, `toi/common/decisions/categories/_eoanb_Zone_C_decision_categories.txt:906`, `toi/common/decisions/categories/_eoanb_Zone_C_decision_categories.txt:935`, `toi/common/decisions/eoanb_ITA_decisions.txt:50`, `toi/common/decisions/eoanb_ITA_decisions.txt:60`

### 02-9 · Piedmont's Mazzini (republican) focus is available = always no, so Piedmont cannot unify as a republic

**Medium** · `politics-assumption` · confirmed

- **Scenario:** PIE_Work_With_Mazzinni is mutually exclusive with PIE_Napoleon3_Help and has available = { always = no }, so the republican branch is never open. The formation branch requires has_completed_focus = PIE_Napoleon3_Help. A Piedmont that wants a republic cannot reach the formation branch through its own tree.
- **Why:** The republic option is a placeholder, and the formation test keys on the monarchist focus.
- **Fix:** Decide whether Piedmont can unify as a republic. If yes, give the Mazzini focus an availability and let the formation test accept either focus. If no, say so in the focus text.
- **Where:** `toi/common/national_focus/italy_sardiniapiedmont.txt:52`, `toi/common/national_focus/italy_sardiniapiedmont.txt:40`, `toi/common/scripted_effects/eoanbr_italy_effects.txt:46`, `toi/common/national_focus/italy_sardiniapiedmont.txt:1820`

### 02-10 · Two Sicilies has a large focus tree but nothing in it forms Italy, so if it survives its gates stay shut

**Medium** · `ai-rail` · needs a test

- **Scenario:** The Two Sicilies tree has state-of-Italy and confederation focuses, but none of them forms Italy, and several AI weights are factor 0. If NSC survives with states, the NOT country_exists = NSC gates in 02-1 stay shut, so a country that cannot unify anything blocks the others.
- **Why:** The tree has no scripted end, and only a loss can remove the gate.
- **Fix:** Give the Bourbon tree a scripted end (its confederation focus, or a capitulation-linked exit), or relax the gate to a state-count test (see 02-1).
- **What was checked:** Read the tree's head and the cited lines only. Whether the Bourbon tree can ever end a game, and what the AI does with its factor-0 weights, was not traced.
- **Where:** `toi/common/national_focus/italy_two_sicilies.txt:7`, `toi/common/national_focus/italy_two_sicilies.txt:655`, `toi/common/national_focus/italy_two_sicilies.txt:1486`, `toi/common/national_focus/italy_two_sicilies.txt:1828`

### 02-11 · France's partition-of-Italy focuses call events in an ita_confederation namespace that no file defines

**Low** · `dead-trigger` · confirmed

- **Scenario:** France's Division of Italy focuses and the on_capitulation counter call ita_confederation.1, .4 and .5. No file in the mod defines that namespace or those events, so the notifications to Austria, Modena and France are silently skipped.
- **Why:** The events were removed or renamed without the callers being updated.
- **Fix:** Write the events, or remove the calls and replace the counter's France event with a flag or news item.
- **Where:** `toi/common/national_focus/france.txt:3014`, `toi/common/national_focus/france.txt:3088`, `toi/common/national_focus/france.txt:3098`, `toi/common/national_focus/france.txt:3108`, `toi/common/national_focus/france.txt:3118`, `toi/common/scripted_effects/eoanbr_italy_effects.txt:17`

### 02-12 · The Piedmont tree's penalty for being an Austrian puppet checks a cosmetic tag that nothing sets

**Low** · `cleanup` · confirmed

- **Scenario:** The Piedmont tree's second modifier subtracts 11 when has_cosmetic_tag = PIE_Austrian_Puppet. No set_cosmetic_tag for that tag exists in the mod, so the line never applies.
- **Why:** A tag that only appears in a factor check.
- **Fix:** Set the cosmetic tag where Austria makes Piedmont its puppet, or delete the modifier.
- **Where:** `toi/common/national_focus/italy_sardiniapiedmont.txt:12`

### 02-13 · The Italian (Fascist-era) balance of power file is never started, so the balance-of-power set in it is unused

**Low** · `cleanup` · confirmed

- **Scenario:** ITA_power_balance is defined in common/bop/ITA.txt. No history file, event or decision sets it; its only mentions are in its own file. The Papal balance is set in history, so it is live.
- **Why:** A Fascist-era balance copied into the 1857 mod and not connected to any start.
- **Fix:** Delete ITA.txt, or move its use to the later bookmarks and define or remove its decision category.
- **Where:** `toi/common/bop/ITA.txt:2`, `toi/history/countries/PAP - PapalS.txt:124`, `toi/common/bop/PAP.txt:1`

### 02-14 · The Second Italian War starts from Austria's ultimatum, and an older Piedmont mobilisation mission is left in place with no caller

**Low** · `cleanup` · confirmed

- **Scenario:** The live route is PIE_War_Preperations_Second_War, which fires austria.205 in Austria's scope. The older route, ITA_2IP_Mobilization_War_Imiment, has its activation commented out in the focus, and no other caller, so it and the sardinia.115 chain it reached are now dead.
- **Why:** The live route is the only one that runs, and the earlier route was disabled but not deleted.
- **Fix:** Guard austria.205 with an Austria check, and delete the disabled mission and the sardinia.115 to sardinia2iw.1 chain if nothing else calls them.
- **Where:** `toi/common/national_focus/italy_sardiniapiedmont.txt:959`, `toi/common/national_focus/italy_sardiniapiedmont.txt:972`, `toi/common/decisions/eoanb_ITA_decisions.txt:2999`, `toi/events/eoanbr_austrian_events.txt:2769`

### 02-3 · The Second Italian War ends after 300 days by stalemate, but white peace covers only Austria and LVN, not France

**Low** · `forever-war` · confirmed

- **Scenario:** Austria declares the 2IW. If no victory is reached, PIE_End_SWOI_Mission's 300-day timeout fires sardinia2iw.10, which runs white_peace = AUS and white_peace = LVN from Piedmont. France gets its own peace event (sardinia2iw.11) only if Piedmont completed PIE_Plan_for_Plombieres and military access is off. Otherwise France, and any other ally that joined, stays at war with Austria with no scripted end.
- **Why:** The timeout ends the war for Piedmont's direct pairs only. It does not loop over the allies Piedmont brought in.
- **Fix:** Replace the two white_peace lines with a loop over Piedmont's enemies (or its war participants), so every pair ends. Keep the sardinia2iw.11 call as a French message.
- **Where:** `toi/common/decisions/eoanb_ITA_decisions.txt:2306-2344`, `toi/events/eoanbr_italy_risorgimento_events.txt:1324-1360`, `toi/events/eoanbr_austrian_events.txt:2846`, `toi/events/eoanbr_italy_risorgimento_events.txt:9053`

### 02-x1 · The Italian escalation mission for the Second Italian War is defined but never started, so its time-based escalation does nothing

**Low** · `cleanup` · confirmed

- **Scenario:** ITA_time_based_war_escalation_mission is defined in the Italian decisions file, but no activate_mission or country_event calls it anywhere in the mod, so it never runs.
- **Why:** A mission left from an earlier version of the war timers. The stalemate timer that replaced it is PIE_End_SWOI_Mission (see 02-2).
- **Fix:** Delete the mission, or activate it if an escalation step is still wanted.
- **Where:** `toi/common/decisions/eoanb_ITA_decisions.txt:145`

### Works well here

- **Italian unification uses one alias and one flag, so all three formation branches reach the same Italian checks:** The check is by flag, not tag, so content written with the ITA alias works for any formation. `toi/common/country_tag_aliases/tag_aliases.txt:84`
- **Villafranca and the Piedmont victory decisions both end the Second Italian War through one shared flag:** Two outcome paths set one global flag, so later content reads one state. `toi/events/eoanbr_austrian_events.txt:2937`
- **Papal unification annexes only those Italian tags that are puppets of the Papacy, and leaves independent ones alone:** The annex is conditioned on is_puppet_of, so an independent Piedmont or Tuscany is not taken by accident. `toi/common/national_focus/italy_papal.txt:1650`


## German unification

### 03-1 · Prussia can form Germany only through three unify decisions that need specific wars, six named states and Alsace or Luxembourg

**High** · `dead-trigger` · confirmed

- **Scenario:** Each unify decision needs three OR blocks: a Schleswig outcome flag, a Seven Weeks War outcome flag (won or tied), and a flag for Luxembourg or the Franco-Prussian war. It also needs Prussia (or a Prussian subject) to own states 951, 1003, 59, 869, 50 and 52, and either 28 or 8. A Germany that was not formed by Prussia's own wars (or an Austrian win in 1866) has no route, and the Bismarck decision also needs the Prussian focus gates.
- **Why:** The gate is a list of named wars, states and flags rather than a measure of German dominance, so the only formed-Germany route is the narrow one.
- **Fix:** Replace the three OR blocks with one German-dominance test: a Germany-ready flag set by an event that ends a war Prussia won or tied, or an accumulated score. Replace the named state ids with a share of German population and core states, and keep Alsace or Luxembourg as an optional bonus.
- **Where:** `toi/common/decisions/eoanb_GER_decisions.txt:10-47`, `toi/common/decisions/eoanb_GER_decisions.txt:116-145`, `toi/common/decisions/eoanb_GER_decisions.txt:221-250`, `toi/common/scripted_triggers/GER_scripted_triggers.txt:30-60`, `toi/events/eoanbr_seven_weeks_war_events.txt:2606-2628`, `toi/events/eoanbr_franco_prussian_war_events.txt:652-660`, `toi/events/eoanbr_second_schleswig_war_events.txt:1475`

### 03-10 · Bavaria's Staatenbund option puts Prussia, Thuringia and Hesse under Austria's puppet control at once, with no war or status check

**High** · `balance-break` · confirmed

- **Scenario:** Bavaria gets the German question (bavariaevent.7). If it agrees, Austria is sent bavariaevent.10 three days later, and the same event runs in Bavaria's scope. Its option (50 AI chance) creates BAV_german_schutzbund, makes Austria puppet Thuringia, Hesse and Prussia each with add_to_faction, and puts the Prussian and Austrian allies from the 7W under Austrian puppet control. No war, peace, great power or annexation check is made.
- **Why:** The Confederation is built by puppeting a great power directly, inside Austria's scope, so Prussia's puppet status then feeds the unify gates in 03-1 and the annexations in 03-9.
- **Fix:** Make the Prussian part an offer with a real price, gated on Austria's war or influence results. Keep the Confederation under Austria as a faction, and add status checks before each puppet.
- **Where:** `toi/events/eoanbr_bavaria_events.txt:320-355`, `toi/events/eoanbr_bavaria_events.txt:430-450`, `toi/events/eoanbr_bavaria_events.txt:540-562`, `toi/events/eoanbr_bavaria_events.txt:612-666`

### 03-15 · The second Schleswig war starts only if Denmark has the DEN_Frederick_VII idea, so another Danish ruler cuts off the 1866 war

**High** · `dead-trigger` · confirmed

- **Scenario:** The second Schleswig war needs tag DEN with the idea DEN_Frederick_VII, and is started once from the calendar effect. If Denmark has another ruler or a civil war at that point, the chain never reaches the ultimatum and the Schleswig flags are never set. The Seven Weeks War needs one of those flags or PRS_gastein_convetion, so it can't start, and without it the decisions that form Germany stay closed.
- **Why:** The start of the 1866 war depends on a Danish idea and on a chain that runs only for Denmark.
- **Fix:** Let sevenweekswar.1 fire on a Prussia-Austria cause that does not depend on Denmark (a German crisis or Prussian mobilisation), with the Danish outcome as one of several reasons.
- **Where:** `toi/events/eoanbr_second_schleswig_war_events.txt:5-37`, `toi/common/scripted_effects/__eoanbr_KDE_effects.txt:595-598`, `toi/events/eoanbr_seven_weeks_war_events.txt:4-40`, `toi/events/eoanbr_seven_weeks_war_events.txt:58-68`

### 03-5 · The alternative German unification (GER_alt_form) needs Prussia gone and about fifty states, and has no tree

**High** · `dead-trigger` · confirmed

- **Scenario:** The only non-Prussian route, eoanb_decision_GER_unify_germany_alternative, needs PRS to not exist, a date after 1870.1.1, Berlin and Luxembourg or Alsace, and about fifty listed states. If all that holds, it sets GER_alt_form, a cosmetic tag that no trigger, tree or decision checks. The Bavarian variant needs has_country_flag = BAV_AUS_allows_unification, which no file sets.
- **Why:** The alternative is a conquest-only fallback whose requirements are close to impossible in play, and even when met, the state has no focus tree or German trigger.
- **Fix:** If a non-Prussian Germany is wanted, give it its own tree and the GER_ trigger family, and gate it on a real event outcome (for example a Bavaria-Austria agreement that sets BAV_AUS_allows_unification). Otherwise remove the dead check and say Prussia is the only formed-Germany route.
- **Where:** `toi/common/decisions/eoanb_GER_decisions.txt:780-937`, `toi/common/decisions/eoanb_GER_decisions.txt:883`, `toi/common/countries/cosmetic.txt:85-87`, `toi/events/eoanbr_bavaria_events.txt:320-355`

### 03-9 · Prussian wins annex German states with no checks: Bavaria, Baden, Wurttemberg and Hesse-Darmstadt after 1870, more after 1866

**High** · `balance-break` · confirmed

- **Scenario:** After the Franco-Prussian armistice, the fraprswar.13 option runs PRS = { annex_country = { target = BAV }, BAD, WUR and HSD } with transfer_troops, with no check on whether those states are independent, at war with Prussia, or puppets of another power. In the Seven Weeks War, the peace and North German treaty events annex further states the same way.
- **Why:** The annexations are written as results of the wars, but they are not tied to any condition on each target.
- **Fix:** Before each annex_country, check the target is independent and at war with Prussia (or in its faction), and is not another power's puppet. Otherwise offer the annexation as a choice the target can refuse.
- **Where:** `toi/events/eoanbr_franco_prussian_war_events.txt:652-660`, `toi/events/eoanbr_napoleon_france_events.txt:5438-5450`, `toi/events/eoanbr_seven_weeks_war_events.txt:2536-2600`, `toi/events/eoanbr_seven_weeks_war_events.txt:2667-2676`, `toi/events/eoanbr_seven_weeks_war_events.txt:2881-2906`

### 03-18 · Each German unification route needs a specific Prussian politics path, so a socialist or parliamentary Prussia may have none

**High** · `politics-assumption` · needs a test

- **Scenario:** The liberal republic route needs PRS_focus_king_deposed. The liberal monarchy route needs PRS_focus_embrace_liberal_monarchy and then a conservative focus. The Bismarck route needs convenient_alliance. A socialist Prussia has no route, because the socialist decision is commented out at lines 366-367.
- **Why:** The routes are a tree of Prussian reform choices, so each Germany route is also a politics route.
- **Fix:** Let the Germany decisions be reached through several politics paths, make the socialist route real or remove it, and mark which routes are historical and which are alternatives.
- **What was checked:** Confirmed the commented socialist decision and the prerequisite lines at the top of the decision block. The focus chains in prussia.txt were not traced, so the exact prerequisites are as stated in the original, not checked here.
- **Where:** `toi/common/decisions/eoanb_GER_decisions.txt:4-47`, `toi/common/decisions/eoanb_GER_decisions.txt:107-158`, `toi/common/decisions/eoanb_GER_decisions.txt:217-258`, `toi/common/national_focus/prussia.txt:3291-3330`, `toi/common/national_focus/prussia.txt:4333-4480`, `toi/common/decisions/eoanb_GER_decisions.txt:366-367`

### 03-11 · Any outside attack on a German state pulls in every member of the German Confederation at once, with no say and no ending

**Medium** · `balance-break` · confirmed

- **Scenario:** A small country goes to war with one minor German state. Prussia, Austria and all the others join the war automatically, and nothing scripted ends it.
- **Why:** The pact was written as one trigger that adds German states to a war against the attacker, and it does not check whether members want the war, are at peace or allied with the attacker, or are subjects of another power.
- **Fix:** The duty to help is right for the Confederation. Let each member answer (as the federal diet did), let refusing cost something, and register the war so it can end.
- **Where:** `toi/common/on_actions/00_GER_CONF_defensive_on_actions.txt:3-54`, `toi/events/eoanbr_ger_conf_def_events.txt:42-92`, `toi/common/factions/templates/german_factions.txt:89-110`, `toi/common/scripted_triggers/GER_scripted_triggers.txt:117-165`

### 03-12 · The German Confederation's defensive wars have no scripted exit: the AI peace rule is commented out and the strategies stay

**Medium** · `forever-war` · confirmed

- **Scenario:** The AI peace rule that would let the attacker give up is commented out, so the default AI peace choices decide. The invade strategies added to each member are never removed (no remove_ai_strategy in the mod), and the faction goal stays for the life of the faction. The defender counter is incremented for every member, but nothing reads it outside the commented rule.
- **Why:** The counter, flag and AI rule were built to end the war when the defender is paid back, but the code that would do that is commented out.
- **Fix:** Restore the AI peace rule and read the counter in it, or end each defensive war on a stated condition with a cleanup effect that removes the invade strategies and dismantles the faction.
- **Where:** `toi/common/ai_peace/eoanbr_german_conf_peace.txt:1-43`, `toi/common/on_actions/00_GER_CONF_defensive_on_actions.txt:56-93`, `toi/events/eoanbr_ger_conf_def_events.txt:60-90`, `toi/common/factions/templates/german_factions.txt:89-110`

### 03-14 · The Luxembourg escalation flag is set when the French ultimatum fails and never cleared, switching off the German pact for good

**Medium** · `cleanup` · confirmed

- **Scenario:** When lux_crisis.27 fires, eoanb_flag_luxembourg_crisis_escalated is set in its immediate block, whether or not the war is fought or ended. Nothing clears it. From then on, on_declare_war skips every German target (no German defensive pact), and the French revenge chain fraprswar.14 is blocked.
- **Why:** The flag was used as a historical marker for the crisis, but the on_action reads it as a wartime guard.
- **Fix:** Clear the flag when the Luxembourg war ends (white peace or timeout), or use an ongoing flag like the other two wars.
- **Where:** `toi/events/eoanbr_luxembourg_crisis_events.txt:1245-1256`, `toi/common/on_actions/00_GER_CONF_defensive_on_actions.txt:25-28`, `toi/events/eoanbr_franco_prussian_war_events.txt:757-765`

### 03-16 · Prussia's invade-Schleswig decision declares war on Denmark when its timer runs out, whatever Prussia's war support

**Medium** · `unguarded-assumption` · confirmed

- **Scenario:** PRS_decision_invade_schleswig has days_remove = 16 and war_with_on_remove = DEN. Its available block needs the Danish ultimatum to have expired, but the availability is checked only when the player takes it. If the decision expires untaken, the engine declares war on Denmark, so a Prussia with low war support can be drawn into a war it did not choose.
- **Why:** war_with_on_remove runs on expiry, and the war-support check gates only the complete path.
- **Fix:** Move the declaration into the complete path only, or re-check war support in remove_effect. Tell the player that expiry means war.
- **Where:** `toi/common/decisions/eoanb_PRS_decisions.txt:7378-7408`, `toi/common/decisions/eoanb_PRS_decisions.txt:7019-7090`, `toi/events/eoanbr_second_schleswig_war_events.txt:2088-2104`

### 03-17 · Denmark keeps hidden_idea_never_surrender after three of its peace endings, so it is harder to make it surrender later

**Medium** · `cleanup` · confirmed

- **Scenario:** The idea is added at the start of each war (secschwar.30 and .49). It is removed in the endings for secschwar.36, .37, .38, .42, .52, .71, .84 and .92, but not in .41 ('Denmark sues for peace'), .51 or .79. Denmark keeps the idea after those endings.
- **Why:** The removal was added to each ending by hand, and three endings were missed.
- **Fix:** Move the removal into one shared ending effect, or add it to .41, .51 and .79.
- **Where:** `toi/events/eoanbr_second_schleswig_war_events.txt:1119`, `toi/events/eoanbr_second_schleswig_war_events.txt:2105`, `toi/events/eoanbr_second_schleswig_war_events.txt:1479`, `toi/events/eoanbr_second_schleswig_war_events.txt:1824`, `toi/events/eoanbr_second_schleswig_war_events.txt:4075`

### 03-19 · The unification routes do not remove the German Confederation idea, so the defensive pact can still fire inside a unified Germany

**Medium** · `cleanup` · needs a test

- **Scenario:** Prussia forms Germany by a unify route. The complete effects remove a list of Prussian ideas, but not GER_general_idea_ger_confed. The idea is removed by some Seven Weeks War and Confederation events, but not by the unify routes, and the Confederation has no dissolution event.
- **Why:** The idea marks membership, and nothing ends membership when the Confederation is replaced by a unified state.
- **Fix:** On unification, remove the idea from the unified state and from absorbed members, and add a dissolution event for the Confederation that removes the idea from anyone still holding it.
- **What was checked:** Searched the mod for remove_ideas of the idea: the removals are in Seven Weeks War and Schleswig events, not in the unify routes. Did not open each unify route's complete block to confirm the list, so unsure.
- **Where:** `toi/common/ideas/eoanbr_german_confederation_ideas.txt:38-52`, `toi/common/decisions/eoanb_GER_decisions.txt:48-106`, `toi/common/decisions/eoanb_GER_decisions.txt:706-737`, `toi/common/decisions/eoanb_GER_decisions.txt:911-937`, `toi/common/scripted_triggers/GER_scripted_triggers.txt:117-135`

### 03-20 · A Prussian civil war starts with an empty state list and ideology ROOT, so the PRS tag may end up with the losing side

**Medium** · `tag-dependency` · needs a test

- **Scenario:** prussiarevolution.2 starts a civil war for PRS with an empty states list (only comments inside 'states = { }'), size 0.8 and ideology = ROOT, then loads the revolution focus tree. The unify decisions require allowed = tag PRS. Whether the winner keeps the PRS tag, and whether the decisions are open to it, depends on how the engine assigns the tag.
- **Why:** A civil war in HOI4 creates a second country for the rebels, and the mod assumes PRS keeps Prussia's Germany decisions afterwards without saying so.
- **Fix:** Verify the civil-war outcome in game. If the rebel side can win, give the Germany decisions an allowed block that accepts the winning tag, or make the civil war's states explicit.
- **What was checked:** Confirmed the states list is empty. The tag assignment in a civil war is an engine behaviour that the files cannot settle.
- **Where:** `toi/events/eoanbr_prussia_revolution_events.txt:60-105`, `toi/common/decisions/eoanb_GER_decisions.txt:4-14`, `toi/common/decisions/eoanb_GER_decisions.txt:217-222`

### 03-8 · The Luxembourg crisis stalemate makes peace between Prussia and France only, so allies pulled in may stay at war with France

**Medium** · `forever-war` · needs a test

- **Scenario:** France fails its ultimatum (lux_crisis.27) and declares war on Prussia. Prussia's allies join through add_to_war. The stalemate timeout makes Prussia accept white peace (lux_crisis.68), which is white_peace with France only. Whether the allies stay at war depends on how HOI4 handles white peace for a pair inside an alliance.
- **Why:** White peace ends one pair of countries. The Franco-Prussian ending loops over the allies explicitly (fraprswar.20), and the Luxembourg stalemate does not.
- **Fix:** Apply the same allies loop to lux_crisis.68 and to the French-win end (lux_crisis.32, which lists its white peace partners by hand). Check in game that no third party stays at war.
- **What was checked:** Did not open lux_crisis.68 itself; the white_peace lines read are in the French-win end. Engine behaviour for an allied pair is the open question.
- **Where:** `toi/events/eoanbr_luxembourg_crisis_events.txt:1245-1270`, `toi/events/eoanbr_luxembourg_crisis_events.txt:1396`, `toi/events/eoanbr_luxembourg_crisis_events.txt:1456`, `toi/events/eoanbr_luxembourg_crisis_events.txt:4280-4300`, `toi/common/decisions/eoanb_FRA_decisions.txt:2445-2475`

### Works well here

- **The Seven Weeks War has a 365-day timeout that ends the war by white peace and clears its flags, ideas and missions:** The mission is the war's exit, with its cleanup written in one place, and the same effects run whichever side wins. `toi/common/decisions/eoanb_PRS_decisions.txt:8500-8530`
- **Bismarck is flavour, not a gate: no unify decision needs him as ruling leader, and the liberal pair is complementary:** Trait swaps are guarded with has_country_leader, and no decision checks for a named character. `toi/common/decisions/eoanb_GER_decisions.txt:217-260`


## Germany, Austria, Poland

### 04-1 · WW1 outbreak is a placeholder: the only scenario event starts no war and every option is a no-op

**High** · `dead-trigger` · confirmed

- **Scenario:** Any game where AUS is the player or AI and date passes 1914.06.27 with SER and RUS existing. G_filler_WWI.1 fires once (AUS only). Option a (blank check to PRS) needs PRS_trigger_formed_germany; the chain then runs G_filler_WWI.2 to .4, which only shows text. Options b and c do nothing. No declare_war, no faction, no alliance, no state change anywhere in the file. Nothing in the rest of the mod fires G_filler_WWI.2 to .4 or reads GERMAN_BLANK_CHECK.
- **Why:** The file is named a filler. Its only effects are news and ai_chance weights. The option labelled A Tragedy (line 65) is gated on NOT tag = AUS, but the event itself is restricted to original_tag = AUS, so that option can never show. Nothing else in the mod references G_filler_WWI.
- **Fix:** Decide the WW1 entry design first (Balance of Power and crisis systems per the brief). Then replace the filler with a crisis-driven trigger: an ultimatum or mobilisation event for AUS and SER that declares war through a wargoal with an exit (white peace, capitulation, or a Balkan settlement). Until then, remove the dead options so the file does not read as working content.
- **Where:** `toi/events/eoanbr_ww1_scenario_events.txt:3`, `toi/events/eoanbr_ww1_scenario_events.txt:15`, `toi/events/eoanbr_ww1_scenario_events.txt:44`, `toi/events/eoanbr_ww1_scenario_events.txt:55`

### 04-11 · Liberal republic unification leaves Germany with a one-focus tree and no route to the later Germany trees

**High** · `soft-lock` · confirmed

- **Scenario:** The player picks the unite_liberal_republic decision (cost 500 PP, visible after King Deposed). It sets PRS_GER_liberal_republic and prussia.txt loads germany_united_focus_liberal_republic. That tree has one focus (GER_focus_liberal_unity_rep, +150 PP) and nothing after it. The second-phase loader in germany_historical.txt (lines 4256 to 4267) only runs from the Bismarck tree's focus chain, which this path never reaches. The Germany player has no focus content for the rest of the game.
- **Why:** The unified-Germany trees are selected by cosmetic tag and loaded once at a completion. The liberal and socialist trees were written as placeholders (one focus each), and the liberal republic is the only non-Bismarck tag the decision can actually set.
- **Fix:** Write the liberal republic tree (or point its decision at a tree that exists, for example the shared historical tree with the government check). Make sure the second-phase trigger can also be reached through a non-Bismarck tag, or give each cosmetic tag its own completion chain that loads the next tree.
- **Where:** `toi/common/national_focus/germany_liberal_republic.txt:1`, `toi/common/decisions/eoanb_GER_decisions.txt:53`, `toi/common/national_focus/prussia.txt:5155`, `toi/common/national_focus/germany_historical.txt:4256`, `toi/common/national_focus/germany_historical.txt:4262`

### 04-12 · Communist unification is switched off and the socialist tree is a single focus, so a communist Germany has no content after unification

**High** · `soft-lock` · confirmed

- **Scenario:** A player or AI in a socialist or vanguard-communist government tries the socialist unification. The decision is commented out, so PRS_GER_socialist is never set and germany_united_focus_socialist never loads from prussia.txt. Germany reaches unity through the Bismarck tree instead. Then at the second-phase focus, a socialist government loads germany_united_focus_second_socialist, which holds one focus (GER_focus_socialist_two_start, +150 PP). A communist Germany is therefore left with one focus and nothing else.
- **Why:** The socialist branch was turned off (comment: no tree yet) and its second-phase tree was never filled in. The second-phase loader covers the socialist governments, so the gap is content, not logic.
- **Fix:** Write the socialist and communist Germany trees, or give them the historical tree's later focuses with socialist variants. Re-enable the socialist decision once the tree is ready. Check that the second-phase trigger runs when the government changes after the Bismarck phase has already loaded (see 04-13).
- **Where:** `toi/common/decisions/eoanb_GER_decisions.txt:367`, `toi/common/national_focus/prussia.txt:5167`, `toi/common/national_focus/germany_historical.txt:4267`, `toi/common/national_focus/germany_second_united_focus_socialist.txt:1`, `toi/common/national_focus/germany_united_focus_socialist.txt:11`, `toi/common/national_focus/germany_united_focus_socialist.txt:27`

### 04-13 · Focus trees load once at a completion, so a later government change does not swap the German tree

**Medium** · `politics-assumption` · confirmed

- **Scenario:** Germany completes the Bismarck chain under a conservative government, so the historical second tree loads. Later the government becomes vanguard communism (or a liberal form). The second tree stays, and the socialist tree is never loaded. Equally, a player who unifies under one government and then changes it keeps the first government's tree for the rest of the game.
- **Why:** load_focus_tree is only called inside a completion_reward and nothing reloads the tree on a government change. The government check is made once, at the time of the focus.
- **Fix:** Add an on-government-change hook (an on_actions entry or a monthly check against a stored flag) that swaps the tree when the government's family changes, or give each government family its own focus at the transition so the choice is visible to the player.
- **Where:** `toi/common/national_focus/germany_historical.txt:4248`, `toi/common/national_focus/germany_historical.txt:4256`, `toi/common/national_focus/prussia.txt:5151`

### 04-19 · An independent Poland only comes from the coalition victory or a pre-1866 Russian surrender; a solo uprising win has no route after 1866

**Medium** · `date-window` · confirmed

- **Scenario:** The uprising succeeds in one of three ways. (a) The coalition victory (poland.49) transfers states 10, 87, 90, 92, 98, 939, 940, 1313 and 1314 to POL and makes white peace. (b) Russia's pre-1866 auto-surrender (poland.56, option OK) gives the same states to POL. (c) poland.101 (Russia returns to 1815) makes Russia the overlord of POL via puppet = POL, from the rus_vic focus. Poland's own tag is not a puppet at start (no puppet line in history/countries/POL), so in (a) and (b) it is simply independent again. After 1866 with no coalition, a Polish victory has no route to independence except capitulation by Russia.
- **Why:** The independence routes are all either coalition-gated or dated. poland.101 sets the opposite outcome (a Russian-puppet Kingdom) from the Russian focus with no check on the uprising's state.
- **Fix:** Add a solo-victory outcome for Poland that does not depend on the coalition or on 1866 (for example when POL holds the capital and surrender_progress is high). Make poland.101 check that the uprising has not already succeeded, and that POL is not already independent.
- **Where:** `toi/events/eoanbr_poland_events.txt:1238`, `toi/events/eoanbr_poland_events.txt:1276`, `toi/events/eoanbr_poland_events.txt:2382`, `toi/events/eoanbr_poland_events.txt:2445`, `toi/events/eoanbr_poland_events.txt:591`, `toi/common/national_focus/rus_vic_ft.txt:3269`

### 04-2 · Alliance events call create_faction and add_to_faction with no guard, so they can fail silently while the message says the deal was made

**Medium** · `unguarded-assumption` · confirmed

- **Scenario:** Prussia (Germany) completes GER_focus_historical_dual_alliance. AUS is already in another faction (for example the anti-Russian coalition built by ENG in the Polish events, or an earlier alliance). germany.8 runs in PRS scope, calls create_faction = faction_dual_alliance and PRS add_to_faction = AUS. The add fails, and the event has already said AUS agreed. The Triple Alliance branch works the same way: germany.11 calls dismantle_faction on whatever faction PRS leads, then recreates it and adds AUS and PIE. Italy is not checked for being at war or already in a faction.
- **Why:** None of the faction calls test the faction state first (is the actor already a faction leader, is the target free). Germany's Triple Alliance focus checks is_in_faction_with = AUS, but germany.11 does not check the same thing for PIE. dismantle_faction at line 474 removes any faction PRS leads, not only the Dual Alliance.
- **Fix:** Before create_faction, check that PRS does not lead another faction and that AUS is free (not in any faction, not at war with PRS). Make germany.8 and germany.11 check for a successful join and fall back to a failure event (with the opinion hit from germany.9) when it does not. Replace the blanket dismantle_faction with a test that the faction is faction_dual_alliance.
- **Where:** `toi/events/eoanbr_germany_events.txt:295`, `toi/events/eoanbr_germany_events.txt:346`, `toi/events/eoanbr_germany_events.txt:361`, `toi/events/eoanbr_germany_events.txt:457`, `toi/events/eoanbr_germany_events.txt:474`, `toi/events/eoanbr_germany_events.txt:475`, `toi/common/national_focus/germany_historical.txt:3142`, `toi/common/national_focus/germany_historical.txt:3229`

### 04-20 · Polish outcome events test TAG = RUS and hard-code POL, so a successor Russian tag or a missing POL breaks the outcomes

**Medium** · `tag-dependency` · confirmed

- **Scenario:** Russia is reformed or renamed (Green Russia, RUG, exists in history). poland.8, .49, .50, .56 and .57 check TAG = RUS, so they stop firing once Russia is another tag, and the uprising has no outcome. The POL-side checks (surrender_progress on POL) are fine only while POL exists. If POL is annexed or changes tag, poland.8 never resolves and the RUS flag POL_January stays on.
- **Why:** Each outcome event is limited to one country tag and uses a flag on RUS for its state, so a tag change or annexation strands the flag and its states.
- **Fix:** Use ROOT-based checks (the owner of the uprising flag) rather than TAG = RUS, and clear POL_January on any tag change. Check POL exists before reading its surrender value.
- **Where:** `toi/events/eoanbr_poland_events.txt:1238`, `toi/events/eoanbr_poland_events.txt:1354`, `toi/events/eoanbr_poland_events.txt:1771`, `toi/events/eoanbr_poland_events.txt:2382`, `toi/events/eoanbr_poland_events.txt:2445`, `toi/history/countries/RUG - Green Russia.txt:1`

### 04-3 · No Reinsurance treaty exists, and the League of Three Emperors is only an opinion bonus with no faction or treaty

**Medium** · `ai-rail` · confirmed

- **Scenario:** Germany completes the Radowitz mission and repairs Austrian relations, then GER_focus_historical_the_three_emperors. It adds eoanb_om_GER_three_emperors opinion modifiers with AUS and RUS in both directions. Nothing else changes: no faction, no guarantee, no treaty, no effect on RUS's Balkan or Eastern policy. Russia cannot reinsure against Austria or ask Germany for support, so the Balance of Power system has no way to see the pact.
- **Why:** The only Three Emperors code is one focus completion_reward with opinion modifiers. A grep for reinsurance finds nothing in common, events or localisation.
- **Fix:** Give the Three Emperors league a real treaty object once the Balance of Power work starts: a faction or a bilateral treaty with a set of rights (neutrality if one partner is attacked, no wars between members) and an exit that fires if a member goes to war with another member. Reinsurance could be a separate RUS-GER treaty that the Three Emperors league replaces when Austria and Russia clash in the Balkans. The Berlin Congress and the Balance of Power work should read these treaties rather than opinion values.
- **Where:** `toi/common/national_focus/germany_historical.txt:3069`, `toi/common/national_focus/germany_historical.txt:3085`, `toi/common/opinion_modifiers/00_opinion_modifiers.txt:808`

### 04-4 · The Ausgleich chain only starts after Austria loses the Prague treaty; an Austrian victory in 1866 never leads to a compromise

**Medium** · `dead-trigger` · confirmed

- **Scenario:** Prussia wins 1866. sevenweekswar.71 (Prussian Prague treaty) fires sevenweekswar.72 for AUS, which fires austria2.201 thirty days later, and the compromise runs from there. If Austria wins instead, sevenweekswar.63 leads to the Breslau treaty (sevenweekswar.73), which never fires austria2.201. Hungary stays a question with no compromise, and the only other exit is the revolt chain.
- **Why:** The only caller of austria2.201 is sevenweekswar.72. Its trigger is the Prussian side of the war, not a flag such as Hungarian grievances or the Austrian treasury. Austria's victory therefore leaves the Hungarian and federal questions with no resolution and no alternative event.
- **Fix:** Give the compromise its own trigger: Hungarian nationalism or revolt risk above a threshold, plus date and Austrian government conditions, and a fire chance on the Austrian side (for example a Habsburg decision or a Hungarian landtag demand). Keep the 1866 defeat as one entry point, not the only one. Add a short Austrian-victory version of the Ausgleich (a concession on the throne's terms) so an Austrian win does not freeze the question.
- **Where:** `toi/events/eoanbr_seven_weeks_war_events.txt:2606`, `toi/events/eoanbr_seven_weeks_war_events.txt:2658`, `toi/events/eoanbr_seven_weeks_war_events.txt:2676`, `toi/events/eoanbr_seven_weeks_war_events.txt:2699`, `toi/events/eoanbr_seven_weeks_war_events.txt:2357`, `toi/events/eoanbr_seven_weeks_war_events.txt:2706`, `toi/events/eoanbr_austrian_events.txt:11493`

### 04-5 · The federalization branch is unreachable: austria2.141 has no caller and its flag is never set

**Medium** · `dead-trigger` · confirmed

- **Scenario:** A player or AI Austria looks for federalization after any Hungarian crisis. The choice event austria2.141 (Dual Monarchy vs Federalization) never fires: nothing in the mod calls it. The decision category eoanb_category_aus_federalization_1 needs AUS_flag_federalization_begin, which only austria2.142 sets, and that event is only called from austria2.141. The federalization decisions (Negotiate with the Hungarians, which calls austria2.144) and its whole 1867 settlement (austria2.143 to .151) are unreachable as a result.
- **Why:** A grep for the event id and the flag finds definitions only. The 1867 federal options (Transylvania, Galicia, Bohemia, Venice, Dalmatia) are fully written but unused.
- **Fix:** Either restore the caller (for example an Austrian decision or a fork of the compromise chain at 1866 when the Ausgleich is refused) or delete the dead block. If federalization is kept as a route for Austria without a Hungarian compromise, it needs the same trigger rework as the Ausgleich (see 04-4) and its own exit when the Hungarian diet refuses.
- **Where:** `toi/events/eoanbr_austrian_events.txt:10864`, `toi/events/eoanbr_austrian_events.txt:10903`, `toi/events/eoanbr_austrian_events.txt:10911`, `toi/events/eoanbr_austrian_events.txt:10929`, `toi/common/decisions/categories/_eoanb_Zone_C_decision_categories.txt:470`, `toi/common/decisions/categories/_eoanb_Zone_C_decision_categories.txt:482`, `toi/common/decisions/eoanb_AUS_decisions.txt:9396`

### 04-6 · Ausgleich and Hungarian revolt can both happen, because the revolt chain does not recheck Austria's compromise or Hungary's status

**Medium** · `unguarded-assumption` · confirmed

- **Scenario:** HUN_REVOLT_RISK reaches 0.6. austria2.101 fires and queues austria2.102 thirty-five days later. Meanwhile the Ausgleich (austria2.201 to .205) runs, and austria2.205 clears HUN_REVOLT_RISK and sets AUS_HUN_dual. austria2.102 still fires after that, transfers the base Hungarian states to HUN, creates Kossuth and Deak, and austria2.104 declares war on HUN. Austria then has a dual monarchy with a separate Hungarian state at war with it. The reverse order (revolt first, then the Ausgleich) is also possible: austria2.205 does not check whether HUN exists or holds Hungarian states.
- **Why:** austria2.101 and .102 test only tag = AUS and the risk value, and austria2.102 has no trigger at all after the option. austria2.205 changes cores and cultures for every owned state without asking where Hungary's states are.
- **Fix:** Give austria2.102 a trigger that the Ausgleich flag is not set and that HUN does not already exist. Make austria2.205 test whether HUN holds Hungarian states, and if so either transfer them back or skip the cosmetic and culture changes. Both chains should check the other's flags at each step.
- **Where:** `toi/events/eoanbr_austrian_events.txt:8922`, `toi/events/eoanbr_austrian_events.txt:8954`, `toi/events/eoanbr_austrian_events.txt:9208`, `toi/events/eoanbr_austrian_events.txt:11607`, `toi/events/eoanbr_austrian_events.txt:11632`

### 04-8 · The Hungarian revolt takes five states by number, whoever owns them, and before the player has chosen anything

**Medium** · `unguarded-assumption` · confirmed

- **Scenario:** austria2.102 moves the Hungarian states to HUN in its immediate block, before any option is shown. Remain Austria and Play as Hungary both send austria2.104 to AUS, which declares war on HUN. The only difference is Play as Hungary: it runs HUN = { change_tag_from = ROOT } and removes units by template name. The effect copies an AUS tag to HUN. Whether the player then plays the Hungarian country, the Austrian one, or a duplicate is not clear from the file.
- **Why:** austria2.102's immediate block transfers the states to HUN and loads the revolt army. Remain Austria does not restore them. Play as Hungary runs HUN = { change_tag_from = ROOT }, which copies the AUS tag onto HUN; what the player then controls is not settled by the file.
- **Fix:** Move the transfers into the option that needs them, and make Remain Austria an honest choice (the revolt stays unresolved, or autonomy). Confirm the Play as Hungary handover in-game.
- **Where:** `toi/events/eoanbr_austrian_events.txt:9158`, `toi/events/eoanbr_austrian_events.txt:9164`, `toi/events/eoanbr_austrian_events.txt:9171`, `toi/events/eoanbr_austrian_events.txt:9179`

### 04-9 · The historical Austrian AI plan runs on the historical list regardless of the situation

**Medium** · `ai-rail` · confirmed

- **Scenario:** A 1857 Austria, an AI or a player who is not following history, gets the Austrian_Empire_historical plan. Its enable block ignores is_historical_focus_on (commented out). The plan keeps forcing the historical focus order (for example AUS_focus_hungarian_situation and AUS_focus_croatian_situation) until the abort: has_country_flag AUS_triumph_in_italy_flag or has_cosmetic_tag AUS_HUN_dual. Austria that lost 1866 and never got the Ausgleich keeps trying to fix Hungary the historical way.
- **Why:** The plan's only off switch is the Hungarian compromise, which the mod only sets through austria2.205. The plan does not look at Austria's wars or territory. The commented-out historical check removes the usual safeguard that stops AI plans in an ahistorical game.
- **Fix:** Restore is_historical_focus_on = yes in the enable block, or gate each focus on the situation (for example the Hungarian focus only while HUN_REVOLT_RISK is high). Add aborts for a lost or won 1866 war and for a Hungarian state that has already split off.
- **Where:** `toi/common/ai_strategy_plans/eoanbr_austria_historical_strategy_plan.txt:11`, `toi/common/ai_strategy_plans/eoanbr_austria_historical_strategy_plan.txt:14`, `toi/common/ai_strategy_plans/eoanbr_austria_historical_strategy_plan.txt:17`, `toi/common/ai_strategy_plans/eoanbr_austria_historical_strategy_plan.txt:21`

### 04-10 · AUS_HUN_dual cosmetic tag is set at the 1870 bookmark without the Ausgleich flag, so the two signals disagree

**Low** · `unguarded-assumption` · confirmed

- **Scenario:** A game starting at 1870 gets AUS_HUN_dual from the history block 1870.5.19, not from the Ausgleich. austria.24 (the 1870s Habsburg event) checks AUS_flag_hun_dual_monarchy and takes the non-dual branch, while the focus tree aus_hun_focus_1, the historical AI plan abort and the Hungarian ideas (NOT has_cosmetic_tag AUS_HUN_dual) read the cosmetic and take the dual branch. A 1857 start only gets the cosmetic from austria2.205.
- **Why:** The cosmetic is used as an Ausgleich test in about five places but is also set by history and by startup. The flag only comes from austria2.205. A grep shows no place where the two are kept in step.
- **Fix:** Use one signal. The flag is the more honest one (it is set only by the compromise). Either set AUS_flag_hun_dual_monarchy in the 1870 history block, or test the cosmetic everywhere and drop the flag from austria.24. Note the choice in economy-facing tooltips so the dual branch is not shown before the compromise.
- **Where:** `toi/history/countries/AUS - Austria.txt:534`, `toi/history/countries/AUS - Austria.txt:553`, `toi/common/on_actions/_on_startup_events.txt:438`, `toi/common/on_actions/_on_startup_events.txt:443`, `toi/events/eoanbr_austrian_events.txt:306`, `toi/events/eoanbr_austrian_events.txt:11615`, `toi/events/eoanbr_austrian_events.txt:11632`

### 04-14 · Liberal monarchy unification sets the Bismarck cosmetic tag, so it gets the Bismarck tree while the liberal tree is unused

**Low** · `politics-assumption` · confirmed

- **Scenario:** The unite_liberal_monarchy decision sets PRS_GER_bismarck, with the comment Switch once the tree is ready. A liberal-monarchy Germany therefore plays the Bismarck tree, and the one-focus liberal monarchy tree (GER_focus_liberal_unity_mon) is never loaded. The decision's visible check still lists PRS_GER_liberal_monarchy.
- **Why:** The Bismarck tree is used as a stand-in. Several other checks (the Bismarck-only focus in prussia.txt 5144 and the visible list in the unified decisions) rely on the tag, so the stand-in changes what the player sees.
- **Fix:** Decide whether a liberal monarchy Germany should keep the Bismarck tree (then delete the unused liberal monarchy tree and its localisation) or get its own tree (then set PRS_GER_liberal_monarchy and write the tree). Either way, remove the stale tag from visible lists if it is not used.
- **Where:** `toi/common/decisions/eoanb_GER_decisions.txt:159`, `toi/common/decisions/eoanb_GER_decisions.txt:160`, `toi/common/national_focus/germany_liberal_monarchy.txt:1`

### 04-15 · A focus block with only id = GER_ (no definition) sits in the socialist tree

**Low** · `crash-risk` · confirmed

- **Scenario:** The socialist unified tree is loaded only if PRS_GER_socialist is set, which the decision now prevents (see 04-12). If the tree is ever loaded, the parser meets a focus with no position, cost or icon and only an id that matches no definition. The effect could be a logged error or a broken tree, which the file does not show.
- **Why:** The file looks like a paste left over from the first focus. Nothing else uses GER_ as a focus id.
- **Fix:** Delete the block. If the tree is rebuilt (04-12), write its focuses in full.
- **Where:** `toi/common/national_focus/germany_united_focus_socialist.txt:26`, `toi/common/national_focus/germany_united_focus_socialist.txt:27`

### 04-16 · Two Rome focuses have empty completion rewards but gate the Triple Alliance

**Low** · `cleanup` · confirmed

- **Scenario:** GER_focus_Congratulate_Rome and GER_focus_Prepare_Berlin_Rome_Alliance take time and political cost but do nothing. The Triple Alliance focus requires the second of them as a prerequisite, so the player must spend those focuses before the alliance can be offered.
- **Why:** Both completion_reward blocks contain only a comment (#). They are placeholders kept for the tree shape.
- **Fix:** Give them a real effect (an opinion change toward Italy, for example, or a modifier the Triple Alliance check can read) or remove them and their prerequisites. Either way, state the reason in a comment.
- **Where:** `toi/common/national_focus/germany_historical.txt:3187`, `toi/common/national_focus/germany_historical.txt:3208`, `toi/common/national_focus/germany_historical.txt:3229`

### 04-17 · The 1866 German war faction templates are never created, so their goals never match; the alliance factions have no template either

**Low** · `cleanup` · confirmed

- **Scenario:** A Prussia-Austria war creates no faction from the war templates, so the goal files that test has_faction_template = faction_template_german_war_* are never offered. faction_dual_alliance and faction_triple_alliance are created by name only, so they get no manifest or goals.
- **Why:** The war templates are referenced only by goal files; no event calls create_faction_from_template for a German war. The Confederation template is used by on_actions, so the earlier claim that it is unused is wrong.
- **Fix:** Create the war factions from their templates when the war starts, or delete the unused templates and goals. Give the alliance factions a template.
- **Where:** `toi/common/factions/templates/german_factions.txt:60`, `toi/common/factions/templates/german_factions.txt:89`, `toi/common/factions/goals/faction_goals_medium_term.txt:241`, `toi/common/factions/goals/faction_goals_short_term.txt:52`, `toi/events/eoanbr_germany_events.txt:361`

### 04-18 · After 1866 the January uprising has no scripted exit if neither side capitulates

**Low** · `forever-war` · confirmed

- **Scenario:** Russia declares an annex_everything war on Poland when the uprising starts (poland.1, both options). Exits in the events: poland.8 (Russian victory) needs POL surrender_progress above 0.95 and runs only after 1863.1.26. poland.56 (Russian auto-surrender offer) and poland.57 need dates before 1866.01.01, so they never fire later. poland.49 and poland.50 need the anti-Russian coalition flag, which needs France or Austria to join. If Poland holds out, no coalition forms, and Russia is not offered peace, the war has no scripted end and runs until the base game's peace conference ends it on capitulation. Stalemate is possible but not certain, given the uneven strength of the two sides.
- **Why:** The exits are gated on date, on coalition flags and on Poland's surrender value. There is no scripted timeout or stalemate outcome. The events that do offer peace fire only before 1866, which is a window, not a cause.
- **Fix:** Add a stalemate exit after a fixed period (for example three years of war with no state changes), with the outcome set by the two sides' control of the uprising states. Let the auto-surrender offer (poland.56) fire from the war's own state (surrender and war score), not from a date.
- **Where:** `toi/events/eoanbr_poland_events.txt:1619`, `toi/events/eoanbr_poland_events.txt:1703`, `toi/events/eoanbr_poland_events.txt:1771`, `toi/events/eoanbr_poland_events.txt:1787`, `toi/events/eoanbr_poland_events.txt:2382`, `toi/events/eoanbr_poland_events.txt:2445`

### 04-21 · Baltic awakening events have fixed date windows and long mean times that can pass unfired

**Low** · `date-window` · confirmed

- **Scenario:** baltic.1 (Lithuanian revival) needs 1883 to 1899 and fires with mean time 1000 days. If the random roll is slow, it may not fire before 1900, and the Lithuanian compliance and resistance effects never happen. baltic.2 and baltic.3 have windows from 1868 and 1869 to 1900 and fire only once.
- **Why:** The awakenings are historical moments but are gated on dates rather than on national sentiment. The long mean time for Lithuania means the window may close first.
- **Fix:** Gate the awakenings on a national-culture variable or on the Baltic states' nationalism, with a date only as a soft minimum. If the date window stays, shorten the mean time or add a fallback at the window's end.
- **Where:** `toi/events/eoanbr_baltic_events.txt:3`, `toi/events/eoanbr_baltic_events.txt:17`, `toi/events/eoanbr_baltic_events.txt:30`, `toi/events/eoanbr_baltic_events.txt:61`

### 04-22 · The Frankfurt Reforms decision is visible only after 1863.9.1, so a Confederation reform cannot be started earlier

**Low** · `date-window` · confirmed

- **Scenario:** A 1857 Austria that wants to lead the German Confederation cannot propose the Frankfurter Reforms until the Fürstentag date. The decision is fire_only_once. The Confederation votes come only through gerconfed.1 to .2, and no other AUS decision starts a Confederation vote.
- **Why:** The date is historical (the 1863 Fürstentag) and is used as the visibility test. There is no cause, such as Prussian or Austrian pressure, that could bring the reform forward.
- **Fix:** Keep the date as a soft minimum, and add a trigger for the Confederation's own grievances (for example the Schleswig crisis or a failed vote) so the reform can come earlier, or later, in other games.
- **Where:** `toi/common/decisions/eoanb_AUS_decisions.txt:8954`, `toi/common/decisions/eoanb_AUS_decisions.txt:8963`, `toi/common/decisions/eoanb_AUS_decisions.txt:8966`

### 04-7 · Hungarian revolt has no scripted exit when HUN war score stays between 0 and 20; only the base game capitulation ends it

**Low** · `forever-war` · confirmed

- **Scenario:** The war from austria2.104 runs with HUN holding some Hungarian states. AUS can offer peace (eoanb_decision_AUS_peace_with_HUN_1) only when HUN's war score is above 20 and HUN controls state 43. If HUN's war score stays between 0 and 20, the offer is never visible, and the AI never makes it. If Austria refuses the first offer, the second needs HUN war score above 30, control of 43, 956 and 109, and the flag HUN_AUS_war_denied_peace_1. If HUN's score stays at 30 or below, nothing else in the mod ends the war. Each decision is fire_only_once. The base game still ends the war if one side capitulates, and Austria is much the stronger side, so a stall is a risk rather than a certain trap.
- **Why:** Both peace offers depend on the rebel side's score, so Austria can only seek peace when it is losing badly. No scripted timeout or stalemate outcome exists in the revolt chain; the base game's peace conference is the only exit if neither side capitulates.
- **Fix:** Add a time-based offer (for example two years of war with no capture of states) and make the offer available to either side. Give the revolt a stalemate outcome that gives Hungary its autonomy or a personal union (the existing autonomy_personal_union_2 or autonomy_puppet states can be used) rather than requiring a state-control threshold. Make the decisions repeatable after a cooldown rather than fire_only_once.
- **Where:** `toi/common/decisions/eoanb_AUS_decisions.txt:9351`, `toi/common/decisions/eoanb_AUS_decisions.txt:9360`, `toi/common/decisions/eoanb_AUS_decisions.txt:9386`, `toi/events/eoanbr_austrian_events.txt:9284`, `toi/events/eoanbr_austrian_events.txt:9333`

### Works well here

- **Good pattern: the revolt's states and peace offers use graded bands, and Polish outcome events clean up their own flags and cores:** Graded outcomes avoid a single switch and let the revolt grow from the same risk variable that the decisions drive. The cleanup in the Polish outcomes stops old flags and cores from outliving the event. `toi/events/eoanbr_austrian_events.txt:9020`
- **Good pattern: cosmetic tags keep AUS, PIE and PRS as stable scope tags while their names change:** Changing the displayed name keeps the scope valid, so the alliance and focus chains keep working across unification. The German Confederation idea is removed in several places when the confederation ends, which avoids stale ideas. `toi/common/on_actions/_on_startup_events.txt:438`


## United States

### 05-3 · Breckinridge and Bell reconstruction trees are never loaded outside the debug menu; a victorious USA always gets the Lincoln tree

**High** · `dead-trigger` · confirmed

- **Scenario:** A Breckinridge or Bell USA wins the war. acw_peace_deal.1 loads usa_lincoln_reconstruction_ft unconditionally, so the player gets Lincoln's reconstruction tree with Lincoln-era focuses. The Breckinridge and Bell trees, with their own ideas and focuses, are reachable only from the debug events usa_debug.4 and never by play.
- **Why:** The only non-debug load_focus_tree for a reconstruction tree is the Lincoln one in acw_peace_deal.1. usa_debug.4 is is_triggered_only with no event firing it. The Lincoln tree's own availability checks use USA_LincolnElected, so the rest of the tree is inert for other presidents.
- **Fix:** In acw_peace_deal.1 choose the tree by flag: USA_LincolnElected loads usa_lincoln_reconstruction_ft, USA_BreckinridgeElected loads usa_breckinridge_reconstruction_ft, USA_BellElected loads usa_bell_reconstruction_ft, and any other case loads a neutral tree or the Lincoln one with a note. Check that the Breckinridge and Bell trees have their own begin focus (USA_begin_reconstruction is shared).
- **Where:** `toi/events/eoanbr_acw_events.txt:13275`, `toi/events/eoanbr_usa_events.txt:25523`, `toi/events/eoanbr_usa_events.txt:25532`, `toi/common/national_focus/usa_acw_breckinridge_recon.txt:2`, `toi/common/national_focus/usa_acw_bell_recon.txt:2`

### 05-5 · The 1860 election event has four options and no fallback, so a pro-slavery majority with neither PACW focus leaves no valid choice

**High** · `soft-lock` · confirmed

- **Scenario:** The slavery debate is ongoing, Leaning is 25 or more, and neither USA_Focus_PACW_Pro_Slavery nor USA_Focus_PACW_The_Unionists is complete. Lincoln needs Leaning below 25. Douglas needs The_Unionists. Bell needs either focus. Breckinridge needs Pro_Slavery. None passes, and the event has no default option.
- **Why:** The event is reached from the 1860 mission timeout under a democratic government. Four options each carry a trigger and none is a catch-all. How HOI4 handles an event with no valid option (hang, or close silently) was not verified.
- **Fix:** Add a default option with no trigger that resolves the election (for example Breckinridge with a pro-slavery outcome), and keep the focus-gated options as better outcomes.
- **Where:** `toi/events/eoanbr_acw_events.txt:719`, `toi/events/eoanbr_acw_events.txt:757`, `toi/events/eoanbr_acw_events.txt:779`, `toi/events/eoanbr_acw_events.txt:816`, `toi/events/eoanbr_acw_events.txt:848`

### 05-6 · If the slavery law idea goes, the debate ends with no war and no Avoided flag

**High** · `cleanup` · confirmed

- **Scenario:** The USA abolishes or loses usa_slavery_law early. The next timeout of USA_Slavery_Debate_Rising_Tensions runs its else branch and calls USA_Slavery_Debate_Remove, which clears the variables and the flag. The mission is not re-activated and its complete_effect never runs. No global flag is set: neither ACW_American_Civil_War_Start nor ACW_American_Civil_War_Avoided. Every gilded-age and election check on Avoided then reads the world as if there was a war. The law can go by a player choice: usa.23 option a removes usa_slavery_law (eoanbr_usa_events.txt:8081).
- **Why:** The Avoided flag is set only in complete_effect (decision line 80). The timeout path does not set it. The mission's timeout_effect tests has_idea usa_slavery_law and otherwise removes the debate.
- **Fix:** In the else branch of timeout_effect, set ACW_American_Civil_War_Avoided before removing the debate (or set it in USA_Slavery_Debate_Remove when no war has started). Check that the flag is set on every path that ends the debate.
- **Where:** `toi/common/decisions/eoanb_USA_acw_decisions.txt:25`, `toi/common/decisions/eoanb_USA_acw_decisions.txt:56`, `toi/common/decisions/eoanb_USA_acw_decisions.txt:65`, `toi/common/decisions/eoanb_USA_acw_decisions.txt:80`, `toi/events/eoanbr_usa_events.txt:8081`, `toi/common/scripted_effects/eoanbr_united_states_effects.txt:3071`

### 05-7 · usa.18 sets ACW_Civil_War_Avoided, a flag nothing reads; every reader checks ACW_American_Civil_War_Avoided

**High** · `cleanup` · confirmed

- **Scenario:** The player picks the compromise option in usa.17 (usa.18 path) and the war is avoided. The game sets ACW_Civil_War_Avoided. The gilded-age focuses, the 1868 election, Norway, the RYU decisions and the acw events all test ACW_American_Civil_War_Avoided, which is not set, so they behave as if the war happened.
- **Why:** Two spellings are in use. grep finds ACW_Civil_War_Avoided once (usa.18) and ACW_American_Civil_War_Avoided in more than 20 places. Both names come from the same design idea.
- **Fix:** Change usa_events.txt:7988 to set_global_flag = ACW_American_Civil_War_Avoided. Then grep the repo for both spellings and for USA_Civil_War_Avoided (see 05-8).
- **Where:** `toi/events/eoanbr_usa_events.txt:7988`, `toi/events/eoanbr_usa_events.txt:7950`, `toi/common/national_focus/usa_gilded_age_base_ft.txt:462`, `toi/common/national_focus/usa_gilded_age_base_ft.txt:685`, `toi/common/national_focus/norway.txt:2176`, `toi/common/decisions/eoanb_RYU_decisions.txt:95`

### 05-8 · In a world with no war, the Republicans cannot win in 1868 and the election is not scheduled at all

**High** · `politics-assumption` · confirmed

- **Scenario:** No war happens. Grant's option needs NOT ACW_American_Civil_War_Avoided, so it is never available. Colfax needs the country flag USA_Civil_War_Avoided, which nothing sets, or USABroken_Eagle, which needs the war tree. Seymour's option has no trigger, so the 1868 result is always Seymour. Also, usa_election.1 is scheduled only by usa.36, which runs only when at war with CSA, so in a peaceful world the 1868 election never happens.
- **Why:** usa_election.1 trigger conditions: Grant tests NOT ACW_Avoided and social_egalitarianism above 0.25. Colfax tests USA_Civil_War_Avoided (a country flag that is set nowhere). usa_event_check.2 calls usa.36 only with has_war_with CSA and usa.38 (the 1864 no-war result) otherwise.
- **Fix:** Use one flag for both checks, set it where the war is avoided (see 05-7), and use it for Colfax. Schedule usa_election.1 from the peaceful branch as well, or let usa.38 call it with the same delay, so the 1868 election happens in both worlds.
- **Where:** `toi/events/eoanbr_usa_election_events.txt:46`, `toi/events/eoanbr_usa_election_events.txt:112`, `toi/events/eoanbr_usa_election_events.txt:78`, `toi/events/eoanbr_usa_events.txt:8641`, `toi/events/eoanbr_usa_events.txt:8691`

### 05-9 · All US elections after 1862 hang on one fixed-date calendar slot, and autocratic, communist and vanguard USA get no election

**High** · `date-window` · confirmed

- **Scenario:** The 1864 election (usa.36 or usa.38) and, through usa.36, the 1868 election are started by usa_event_check.2, which has one caller: KDE_bi_yearly_event_fire_1864, fired from the January two-year counter in on_yearly. A game that starts at 1870 never runs it, so there is no 1864 or 1868 election. Under autocracy, vanguard_communism, collectivist_socialism or anarchism, neither usa.36 nor usa.38 fires, so there is no election at all.
- **Why:** The KDE system is a list of absolute dates; each bi-yearly January runs one. Nothing checks whether the election already happened, and the usa_event_check.2 conditions are the only gate.
- **Fix:** Trigger the election from the date itself with a guard (year is 1864 and not yet held, for example by a global flag), and let an election also run when the government has no elections (a succession or appointment event). Use the same guard for 1868 and later.
- **Where:** `toi/common/scripted_effects/__eoanbr_KDE_effects.txt:653`, `toi/common/scripted_effects/__eoanbr_KDE_effects.txt:754`, `toi/common/on_actions/on_yearly.txt:16`, `toi/events/eoanbr_usa_events.txt:8619`, `toi/events/eoanbr_usa_events.txt:8655`

### 05-1 · USA-CSA surrender missions need time plus a few occupied states; a war where neither side holds the listed states has no scripted end

**Medium** · `forever-war` · confirmed

- **Scenario:** The four USA-CSA surrender missions each need 17 of their conditions. Dates count toward that total: by 1869 about 11 to 13 of them are true on their own, so the mission then needs only a handful of listed states to be owned by one side and occupied by the other. The USA-to-CSA missions also need a traditional conservative USA. If neither side occupies any listed state, nothing completes and the war runs until HOI4's own capitulation ends it.
- **Why:** The missions re-arm every 365 days while the war goes on, so they are not one-shot. Their complete effects end the war with white_peace (acw_peace_deal.1 or .2). The gap is a stalemate where the listed states never change hands; the scripted exits never resolve it.
- **Fix:** Make the threshold a share of each side's core states, or add a dated fallback that compares war score, states held and manpower and calls white_peace.
- **Where:** `toi/common/decisions/eoanb_USA_acw_decisions.txt:344`, `toi/common/decisions/eoanb_USA_acw_decisions.txt:534`, `toi/common/decisions/eoanb_USA_acw_decisions.txt:1650`, `toi/common/decisions/eoanb_USA_acw_decisions.txt:1958`, `toi/common/decisions/eoanb_USA_acw_decisions.txt:1967`, `toi/common/decisions/eoanb_USA_acw_decisions.txt:2266`

### 05-11 · The 1864 National Union Party event has a three-month date window

**Medium** · `date-window` · confirmed

- **Scenario:** usa.190 needs the war to be running, USA_LincolnElected, and a date between 1864.1.1 and 1864.4.1. If the war starts later, the flag is set late, or the player is not at war with the CSA in that quarter, the National Union Party is never formed. The event is fire_only_once.
- **Why:** The trigger is a date window of three months, with no retry.
- **Fix:** Drop the upper date bound, or require the date to be after 1864.1.1 and the event to be unfired, so it fires whenever the other conditions are met.
- **Where:** `toi/events/eoanbr_usa_events.txt:17483`, `toi/events/eoanbr_usa_events.txt:17496`

### 05-12 · The CSA independence settlement moves states and territory without owner checks and assumes CAN exists

**Medium** · `unguarded-assumption` · confirmed

- **Scenario:** The CSA wins and acw_peace_deal.2 runs. Its unguarded transfer_state lines (369, 373, 1285, 377, 374, 382) move those states to the CSA whoever owns them now, including a third party that took them in the war. State 961 goes to BRK if BRK exists and otherwise to CAN with no existence check.
- **Why:** Only the 746 transfer and the 483, 482, 1286 and later transfers are guarded by owns_state. The 961 fallback assumes CAN exists.
- **Fix:** Guard each transfer with the same owner check used for 483 and 482, and test country_exists before the CAN transfer. Log a fallback if neither BRK nor CAN exists.
- **Where:** `toi/events/eoanbr_acw_events.txt:13694`, `toi/events/eoanbr_acw_events.txt:13700`, `toi/events/eoanbr_acw_events.txt:13729`

### 05-13 · Norton's USA focus tree is chosen only at game start, and only if Norton already rules the USA; no event loads it later

**Medium** · `dead-trigger` · confirmed

- **Scenario:** A USA starts with Joshua Norton as ruling leader, so the usa_norton tree (factor 16) is picked at start. Otherwise acw_norton.1 is scheduled 100 to 250 days after start for centrist, traditional conservative, radical democratic, social egalitarian or anarchist USA governments that own state 1341 or 1343. If Norton does not rule, the ISA focuses never open. The later Norton path runs through California (CAL), not the USA tree.
- **Why:** The tree's only gate is the start-time factor. No load_focus_tree for usa_norton exists in the mod. Whether HOI4 re-picks trees later was not verified.
- **Fix:** Add a later load of usa_norton (for example from acw_norton.1 or a leader event), or retire the tree and keep the California route only.
- **Where:** `toi/common/on_actions/_on_startup_events.txt:51`, `toi/events/eoanbr_acw_events.txt:12720`, `toi/events/eoanbr_acw_events.txt:12725`, `toi/common/national_focus/usa_vic_isa_ft.txt:1`, `toi/events/eoanbr_acw_events.txt:13195`

### 05-15 · acw_peace_deal.3 annexes NEG for the USA and acw_peace_deal.4 is never called

**Medium** · `balance-break` · confirmed

- **Scenario:** The USA wins against the FSA (fsa_surrender_to_usa_union, tag = USA) and acw_peace_deal.3 annexes NEG with no check that NEG exists or is at war with the USA. acw_peace_deal.4 (NEG annexes the USA) has no caller outside commented blocks.
- **Why:** annex_country runs in the USA scope with no existence or war guard, and peace.4 is unreachable.
- **Fix:** Guard the annex with country_exists and a war or puppet check, or replace it with a state transfer. Delete peace.4 or add its caller with a real trigger.
- **Where:** `toi/events/eoanbr_acw_events.txt:13949`, `toi/events/eoanbr_acw_events.txt:14002`, `toi/events/eoanbr_acw_events.txt:13989`, `toi/common/decisions/eoanb_USA_acw_decisions.txt:1439`

### 05-2 · Free States war: the surrender missions have no peace effects, so the USA-FSA war has no scripted exit (the engine may still end it)

**Medium** · `forever-war` · needs a test

- **Scenario:** Stevens Revolt (acw_breckinridge.10) starts a civil war with start_civil_war for the FSA. The FSA then takes the Southern-leaning states. Its surrender missions (usa_surrender_to_fsa_union, usa_surrender_to_fsa_yankee) complete with only a tooltip: the complete_national_focus and the acw_peace_deal.3 calls are commented out. fsa_surrender_to_usa_yankee also completes with a tooltip only. The war stays on until something outside these decisions ends it.
- **Why:** The complete_effect blocks of the USA-to-FSA missions contain only custom_effect_tooltip and comments. Only fsa_surrender_to_usa_union reaches news_event acw_peace_deal.3, and only if the mission runs with tag = USA. No file in the mod calls white_peace on the FSA. eoanbr_fsa_events.txt holds two events and neither ends a war.
- **Fix:** Write real end effects for each FSA mission: white_peace or an acw_peace_deal variant for the FSA pair, the same state transfers as the CSA case, and clearing of ACW_American_Civil_War and the FSA-specific flags. Uncomment or replace the commented blocks in eoanb_USA_acw_decisions.txt:979-986 and 1207-1213.
- **What was checked:** Read all four FSA mission complete effects. usa_surrender_to_fsa_union and _yankee and fsa_surrender_to_usa_yankee complete with tooltips and comments only. fsa_surrender_to_usa_union calls acw_peace_deal.3, which annexes NEG and sets no peace. Nothing else ends the war, so only capitulation can.
- **Where:** `toi/common/decisions/eoanb_USA_acw_decisions.txt:977`, `toi/common/decisions/eoanb_USA_acw_decisions.txt:1205`, `toi/common/decisions/eoanb_USA_acw_decisions.txt:1644`, `toi/common/decisions/eoanb_USA_acw_decisions.txt:1433`, `toi/events/eoanbr_acw_events.txt:10955`

### 05-14 · A mixed-case flag name in the Norton surrender and two decision categories may never match

**Low** · `cleanup` · confirmed

- **Scenario:** ACW_American_Civil_war (lowercase w) is tested in three places. The flag is set with ACW_American_Civil_War. If HOI4 flags are case-sensitive, the three tests are always false, so the USA may not surrender to CAL under the war-flag clause and two decision categories stay hidden.
- **Why:** The repo sets the flag with the capital W in 8 places and reads the lowercase spelling in 3.
- **Fix:** Use one spelling throughout. Check in-game with the error log or a test flag whether these three tests pass.
- **Where:** `toi/common/decisions/eoanb_USA_acw_decisions.txt:2330`, `toi/common/decisions/categories/_eoanb_Zone_A_decision_categories.txt:604`, `toi/common/decisions/categories/_eoanb_Zone_A_decision_categories.txt:874`

### 05-19 · Debug events for reconstruction trees and the Lincoln flag ship in the USA events file

**Low** · `cleanup` · confirmed

- **Scenario:** usa_debug.3 to usa_debug.6 are is_triggered_only, so a player only reaches them from the console. usa_debug.4 loads the Breckinridge and Bell trees and sets USA_LincolnElected. usa_debug.5 reloads the base tree, and it does so with no check of the country or the leader.
- **Why:** The events are debug switches that sit in the shipping file.
- **Fix:** Move them behind a debug flag or into a debug-only file, or remove them before release (ask Strat first, as new files are restricted).
- **Where:** `toi/events/eoanbr_usa_events.txt:25480`, `toi/events/eoanbr_usa_events.txt:25500`, `toi/events/eoanbr_usa_events.txt:25554`

### Works well here

- **The USA-CAL war ends on a timer, but the timer annexes California rather than making peace:** Each mission's timeout_effect and complete_effect call acw_peace_deal.5 while the war is still on. The war never stays open, but the outcome at the timer is annexation, not a white peace. `toi/common/decisions/eoanb_USA_acw_decisions.txt:2273`
- **The slavery debate is a clean state machine with two revolt events that cover every leaning:** Tension and Leaning are variables clamped to fixed ranges, and USA_Slavery_Debate_Remove clears all of them and the flags on every exit. `toi/common/decisions/eoanb_USA_acw_decisions.txt:27`
- **Seymour's 1868 option has no trigger, so the election always has a valid result:** usa_election.1.b has no trigger block, only ai_chance modifiers. `toi/events/eoanbr_usa_election_events.txt:78`


## North America

### 06-1 · Norton's 16-focus Imperial States tree only loads for tag USA, so a Norton win (CAL tag with a USA cosmetic name) never gets it

**Medium** · `tag-dependency` · confirmed

- **Scenario:** CAL (California) wins the ACW under Norton. acw_peace_deal.7 (CAL option) sets the cosmetic tag USA_imperial_states_of_america and ACW_Norton_Win, but the real tag stays CAL. usa_norton (ISA) needs tag = USA and Norton as ruling leader, so it never loads. California is left with its 4-focus tree (CAL_norton_rise to CAL_popular_speaches), which ends with nothing after it.
- **Why:** The ISA tree's factor modifier tests tag = USA and has_country_leader Norton. The CAL tree's modifier tests only tag = CAL, and its Norton leader check is commented out. Neither tree handles the cosmetic-tag case that acw_peace_deal.7 creates.
- **Fix:** Give the CAL tree the ISA policy focuses for the cosmetic-tag case (test has_cosmetic_tag = USA_imperial_states_of_america OR tag = USA, with Norton as ruler), or make acw_peace_deal.7 load usa_norton for CAL. Either way the tree should last past its 4 focuses.
- **Where:** `toi/common/national_focus/usa_vic_isa_ft.txt:3-11`, `toi/common/national_focus/NA_B_vic_norton_ft.txt:2-9`, `toi/common/national_focus/NA_B_vic_norton_ft.txt:15-57`, `toi/events/eoanbr_acw_events.txt:14169-14172`, `toi/common/countries/cosmetic.txt:144`

### 06-11 · Reunification ends only with a cosmetic USA tag, and its two plans need every fragment core state owned by force

**Medium** · `soft-lock` · confirmed

- **Scenario:** ASA chooses the 50% or 10% plan through asa_ga_domestic_affairs_committee.2. The matching reunification focus needs is_core_of = ROOT and is_owned_by = ROOT for about 50 listed states (1091, 361, 360 and others). If any one is held by another fragment (for example a CSA or FSA state), the focus stays locked. Once both plans are closed, the only route is conquest. Hail_Columbia then just sets the cosmetic tag USA, with no state, country or war effect.
- **Why:** The reintegration tests are all-or-nothing and only offer conquest as a way to meet them. The final focus changes the display name, not the map or the country.
- **Fix:** Let an accepted reunification act on the owned cores (for example a peace or annex option that transfers the remaining cores), let it end with a real annexation or puppet, and add a fallback when a core state is lost to a third party.
- **Where:** `toi/common/national_focus/NA_B_asa_dept_of_reunifcation_ft.txt:667-690`, `toi/common/national_focus/NA_B_asa_dept_of_reunifcation_ft.txt:1004-1030`, `toi/common/national_focus/NA_B_asa_dept_of_reunifcation_ft.txt:1341-1355`, `toi/events/NA_B_ASA_Events.txt:8355-8375`

### 06-15 · The confederation mission annexes BRK and NVS and sets ENG's dominion autonomy with no check that Canada is still a British subject or that the minors exist

**Medium** · `unguarded-assumption` · confirmed

- **Scenario:** CAN reaches britishcanada.53 with the Charlottetown and Quebec counters done. The mission (hidden, visible = always no, days_remove 120) fires in CAN's scope. It annexes BRK and NVS, sets ENG's autonomy for CAN to autonomy_british_dominion, and gives 465 a core and buildings. If CAN has already been annexed or is independent, the ENG autonomy call does nothing and the rest of the effect still runs. If CAN is an ally or has left ENG, the outcome is unclear.
- **Why:** The effect runs in remove_effect with no existence or subject test. The only guard is the fire-once flag.
- **Fix:** Add a guard for CAN being a subject of ENG and for BRK and NVS existing, and decide what happens if Canada is already independent or annexed (for example, skip the autonomy change and keep the cosmetic tag).
- **Where:** `toi/common/decisions/eoanb_CAN_decisions.txt:79-108`, `toi/common/decisions/eoanb_CAN_decisions.txt:203-240`, `toi/events/eoanbr_british_colonies_events.txt:2060-2092`, `toi/common/countries/cosmetic.txt:152`

### 06-16 · The Mexican expedition's US reaction and guarantee assume a USA tag exists, so without USA the expedition loses them silently

**Medium** · `tag-dependency` · confirmed

- **Scenario:** France or Spain intervenes in Mexico after the USA has split. The option calls USA = { country_event = SPR_mexican_expedition.14 } and USA = { diplomatic_relation = { country = MEX relation = guarantee } }. With no USA tag these do nothing. The USA reaction and the US guarantee of Mexico are skipped, and nothing else replaces them.
- **Why:** The USA scope is written without an exists guard, so the expedition's US side depends on one tag.
- **Fix:** Pick the US successor that holds the Monroe role (for example the largest fragment by states) in one place, and send the reaction and the guarantee there. This is outside this audit's scope; it belongs with the Mexican intervention audit.
- **Where:** `toi/events/eoanbr_mexican_expedition_events.txt:427`, `toi/events/eoanbr_mexican_expedition_events.txt:441`, `toi/events/eoanbr_mexican_expedition_events.txt:579`

### 06-2 · Norton's California war ends by a state or surrender condition or a timer; the third win clause has a misspelt flag and a likely inverted army test

**Medium** · `dead-trigger` · confirmed

- **Scenario:** CAL declares war on the USA (acw_norton.9). Two missions are activated in CAL's scope. CAL wins when the USA-to-CAL mission completes, which needs one of: USA controls fewer than 20 states (the USA starts with about 94 in history, so this needs a collapse); USA surrender_progress above 0.4; or the flag ACW_American_Civil_war is set and USA army manpower is above 30000. The third clause fires at once in a game where the civil war has started and the USA has a big army, if the flag matches. The USA wins when CAL's surrender_progress passes 0.4. Otherwise the CAL-side mission times out at 1500 days and acw_peace_deal.5 lets the USA annex CAL. The USA-side 1530-day timer is never reached first.
- **Why:** The available block does the completing, so the win is not unreachable. The flag is set everywhere as ACW_American_Civil_War but read as ACW_American_Civil_war (decision line 2330). If HOI4 flags are case-sensitive, that clause never fires. If they are not, the clause fires on the first day of a war in a civil-war game when USA manpower in units is above 30000, which rewards a strong USA with a CAL win. The comparison looks backwards.
- **Fix:** Spell the flag as set. Decide the intent of the army clause (a USA army below a threshold after a real defeat is the likely meaning) and test it in-game. Consider replacing the 1500-day timer with a comparison of states held and war score.
- **Where:** `toi/events/eoanbr_acw_events.txt:13193-13242`, `toi/common/decisions/eoanb_USA_acw_decisions.txt:2273-2316`, `toi/common/decisions/eoanb_USA_acw_decisions.txt:2317-2370`, `toi/common/decisions/eoanb_USA_acw_decisions.txt:2289`, `toi/common/decisions/eoanb_USA_acw_decisions.txt:2342`, `toi/common/decisions/eoanb_USA_acw_decisions.txt:2350-2368`, `toi/events/eoanbr_acw_events.txt:14043-14080`, `toi/events/eoanbr_acw_events.txt:14169-14172`

### 06-3 · The last Norton government branch needs has_war = no, so a USA at war (CAL, CSA or others) freezes the whole tree

**Medium** · `soft-lock` · confirmed

- **Scenario:** Norton rules USA and completes most of his tree. USA then fights CAL (06-2) or CSA. USA_norton_end_temporary_government stays unavailable until peace, so the three government forms (absolute, constitutional, parliamentary) and their USA_csadiplo gates never open. If the war runs to the 1530-day timer, the gate reopens only then.
- **Why:** end_temporary_government has available = { has_war = no }. Its prerequisites are four focuses, two of them with multiple paths. The civil-war shared file then needs one of the three government focuses before CSA diplomacy can open.
- **Fix:** Replace has_war = no with a test on a fixed flag set when the war starts, or let the focus complete in war with a reduced reward. Also let the government forms be picked without the timer.
- **Where:** `toi/common/national_focus/usa_vic_isa_ft.txt:601-622`, `toi/common/national_focus/usa_vic_civil_war_shared.txt:26-66`

### 06-4 · For an autocratic USA, CSA diplomacy needs one of Norton's three government focuses, which exist only while Norton rules

**Medium** · `politics-assumption` · confirmed

- **Scenario:** An autocratic USA with a different leader (Douglas, a monarch from another line, or a successor after a coup) never has Norton ruling, so USA_norton_absolute, constitutional or parliamentary government never completes. USA_csadiplo_csa_diplomacy is `available` only if one of those three is completed, so CSA diplomacy stays closed for the whole game.
- **Why:** The shared CSA diplomacy focus requires has_government = autocracy and one of USA_norton_absolute, constitutional or parliamentary government completed. Those focuses exist only in the ISA tree, which needs Norton as ruler. A non-Norton autocracy cannot complete them. Non-autocratic governments are not affected.
- **Fix:** Accept any completed autocratic government focus (or a flag set by the autocracy law) in the autocracy branch of the gate.
- **Where:** `toi/history/countries/USA - USA.txt:176-177`, `toi/events/eoanbr_usa_events.txt:7176-7181`, `toi/common/national_focus/usa_vic_civil_war_shared.txt:26-47`, `toi/common/scripted_effects/_internal_politics_defines.txt:1250-1258`

### 06-5 · The Lunatic Norton chain has a one-off startup gate: a USA government from five ideologies and ownership of state 1341 or 1343 at day 100-250, with no retry

**Medium** · `dead-trigger` · confirmed

- **Scenario:** At 1857 start, acw_norton.1 is scheduled for USA 100 to 250 days later. If USA is then a Social Democrat or Monarchist government, or it no longer owns 1341 or 1343, the event is silently dropped. Norton's uprising then never happens in this game, and no other event tries again.
- **Why:** A scheduled country event re-checks its trigger when it fires. The trigger is an OR of five governments and an OR of two states. Nothing else starts or retries the Norton chain.
- **Fix:** Put the Norton rise into a mean-time-to-happen event or a focus or decision that can fire later, with its own government and state tests, so an early USA government change does not end the branch for good.
- **Where:** `toi/common/on_actions/_on_startup_events.txt:51`, `toi/events/eoanbr_acw_events.txt:12718-12747`, `toi/events/eoanbr_acw_events.txt:12809-12830`

### 06-6 · AI Norton does not seize San Francisco when the historical focus is on

**Medium** · `ai-rail` · confirmed

- **Scenario:** Norton's mutiny rolls into acw_norton.5, which fires acw_norton.6 (the San Francisco seizure) only if is_historical_focus_on = no or is_ai = no. A USA AI with the historical focus on (the default) gets the mutiny and manpower loss but never the seizure. CAL, the state, the war and the surrender missions never happen for that AI.
- **Why:** The condition gates the next step on a historical-focus flag, not on the situation (Norton's strength, the mutiny's result).
- **Fix:** Gate acw_norton.6 on Norton's real state (legitimacy, mutiny outcome, controlled states in San Francisco). Use is_historical_focus_on only for the timing of the step.
- **Where:** `toi/events/eoanbr_acw_events.txt:12975-12999`, `toi/events/eoanbr_acw_events.txt:12956`, `toi/events/eoanbr_acw_events.txt:13005-13070`

### 06-9 · USA Clayton and invitation decisions use a bare decision_days_var as their timer; it is set on one path, and the bare form may not read as a number

**Medium** · `dead-trigger` · confirmed

- **Scenario:** Decisions in eoanb_USA_decisions.txt (for example the Walker extradition mission at line 5314) use days_remove = decision_days_var. Their timers come from the variable set at events 21675, which runs only on the Clayton path. If HOI4 does not read the bare name as a variable, the timers would be zero or fail to load.
- **Why:** The variable is set once (a set_variable on the Clayton path) and read 25 times. Because the read has no var: prefix, the engine may treat the name as a constant. Only an in-game check settles it.
- **Fix:** Write the timers as numbers, or read the variable in the form the engine accepts (check the vanilla examples and the error log after a fresh load), and set the variable before every decision that reads it.
- **Where:** `toi/common/decisions/eoanb_USA_decisions.txt:4713`, `toi/common/decisions/eoanb_USA_decisions.txt:4758`, `toi/common/decisions/eoanb_USA_decisions.txt:5280-5350`, `toi/common/decisions/eoanb_USA_decisions.txt:5346`, `toi/common/decisions/eoanb_USA_decisions.txt:5382`, `toi/common/decisions/eoanb_USA_decisions.txt:5434`, `toi/documentation/error.log:373`

### 06-10 · FSA's Norton negotiation and its peace event use the cosmetic tag USA_imperial_states_of_america, which may not resolve

**Medium** · `tag-dependency` · needs a test

- **Scenario:** FSA's reconstruction tree reaches FSA_negotiate_with_norton. It is available only if country_exists = USA_imperial_states_of_america. If that check does not see a cosmetic tag, the focus never opens, and FSA_russians_and_french (which needs it) is locked. If it opens, neg.120 calls white_peace with tag = USA_imperial_states_of_america, which may not resolve, so FSA stays at war.
- **Why:** country_exists and white_peace take a real tag. A cosmetic tag is a display name on the real tag (CAL under Norton's win), so these tests may not find the country.
- **Fix:** Test the real tag (CAL) with has_cosmetic_tag, and pass the real tag to white_peace. Check this in-game before relying on it.
- **What was checked:** usa_vic_fsa_ft.txt:824-850: FSA_negotiate_with_norton needs country_exists = USA_imperial_states_of_america. neg.120 calls white_peace with that tag. The cosmetic tag is a display name, so the check may not find a country. Only in-game testing settles it.
- **Where:** `toi/common/national_focus/usa_vic_fsa_ft.txt:824-850`, `toi/common/national_focus/usa_vic_fsa_ft.txt:837`, `toi/common/national_focus/usa_vic_fsa_ft.txt:946`, `toi/common/national_focus/usa_vic_fsa_ft.txt:986`, `toi/events/NA_B_NEG_Events.txt:204-219`, `toi/common/countries/cosmetic.txt:144`

### 06-22 · Gilded-age content and its flag are tied to the USA tag only, and no fragment has a post-1880 path

**Medium** · `tag-dependency` · needs a test

- **Scenario:** A USA that has split at 1880 keeps no USA_gilded_age_ft or USA tree. Its fragments (ASA, NEG, FSA, CSA) have no 1880-or-later focus or event gated on their own state; the 1880s and 1890s content is written for the USA tag. Post-1880 play for a fragment rests on its own focus tree alone.
- **Why:** The gilded-age load and flag are set by tag USA, and grep finds no equivalent for the fragments.
- **Fix:** Decide what a fragment does in 1880 (a shared era flag set by the reunification or split event, and a fragment-level gilded branch). Make the USA-only content test the flag, not the tag.
- **What was checked:** usa_vic_ft.txt:1-12 gates the USA tree on tag = USA and no USA_gilded_age_ft flag; the flag is set at usa startup line 436. I did not trace whether fragments get any post-1880 content; the claim is about what is missing, which needs a design decision.
- **Where:** `toi/common/on_actions/_on_startup_events.txt:436`, `toi/common/national_focus/usa_vic_ft.txt:1-12`, `toi/events/eoanbr_usa_events.txt:12033-12082`, `toi/events/eoanbr_usa_events.txt:25516-25557`

### 06-x1 · If the engine ends Norton's war by capitulation or peace, the mod's win and loss effects never run, so the war's result follows the engine's default

**Medium** · `dead-trigger` · needs a test

- **Scenario:** Norton's war is declared by CAL with annex_everything. If one side capitulates, the peace conference ends the war. Both missions then count as complete (their available block sees no war), but their complete effects test that CAL is still at war, so they do nothing. acw_peace_deal.7 (cosmetic tag, ACW_Norton_Win, the state moves and the white peace) never runs. The result is whatever the engine applies for the winner's war goal; CAL's goal is annex_everything, so a CAL win by capitulation would probably annex the USA outright.
- **Why:** Mission complete effects are gated on has_war_with, so they only run when the war is still on at completion. The mod does not handle the capitulation path. The engine's peace-conference result is not visible in the files.
- **Fix:** Handle the capitulation path explicitly: check ACW_Norton_War and the war state from an on_capitulation or peace hook, and run the same state moves and tag changes. Decide whether a capitulation win should annex the USA, as the war goal says, or follow the Norton win rules.
- **What was checked:** New finding from checking the Norton missions. Confirmed the gates in the file; the engine's capitulation result is not verifiable from files, so it needs an in-game test (a short war with one side forced to capitulate).
- **Where:** `toi/common/decisions/eoanb_USA_acw_decisions.txt:2317-2369`, `toi/events/eoanbr_acw_events.txt:14043-14120`, `toi/events/eoanbr_acw_events.txt:14149-14200`

### 06-12 · Walker's failure is only recorded inside on_capitulation, so a white peace or other loss leaves Walker_has_landed and the target set

**Low** · `cleanup` · confirmed

- **Scenario:** Walker lands and the coalition declares war (nic_walker.8, nic_walker.12). The war ends in a white peace. No capitulation happens, so Walker_has_failed is never set. Walker_has_landed and USA_william_walker_target stay set, and the Walker tree stays mounted. Walker can keep taking the victory focus, and the defeat focus stays locked while he is ruler and chauvinist.
- **Why:** The failure flag is set only when a capitulation hits the Walker landing case. The tree's modifier tests event_target:USA_william_walker_target, so it keeps loading after the war has ended.
- **Fix:** Also set the failure flag in on_peaceconference_ended or on the annexation hook when the target country loses its last state. Clear the target when the flag is set.
- **Where:** `toi/common/on_actions/00_on_actions.txt:527`, `toi/common/on_actions/00_on_actions.txt:827-832`, `toi/common/national_focus/nic_vic_walker_ft.txt:182-192`, `toi/common/national_focus/nic_vic_walker_ft.txt:217-222`, `toi/events/eoanbr_nicuragua_events.txt:273-300`

### 06-14 · The confederation focus that Union_time completes (CAN_Prime_Minister) is commented out, so the call goes to nothing

**Low** · `dead-trigger` · confirmed

- **Scenario:** Canada confederates through CAN_mission_Union_time or _with_Newfoundland. Its remove_effect runs complete_national_focus = CAN_Prime_Minister, but that focus is commented out, so the prime-minister step is skipped with no error in the mod.
- **Why:** The focus block is commented out and no other file defines CAN_Prime_Minister.
- **Fix:** Restore the focus or remove the call. Decide which, with the Canadian team.
- **Where:** `toi/common/national_focus/can_vic_ft.txt:2590-2591`, `toi/common/decisions/eoanb_CAN_decisions.txt:106`, `toi/common/decisions/eoanb_CAN_decisions.txt:235`

### 06-17 · The encroachment flag is set on the tribe but cleared on the USA, and nothing reads it

**Low** · `cleanup` · confirmed

- **Scenario:** A US encroachment is set up with FROM (the tribe) gaining US_encroaching_flag. The resolution events clear US_encroaching_flag on ROOT (the USA), so the tribe keeps the flag for good. No event tests the flag.
- **Why:** The set and clear scopes disagree, and the _@FROM variant is a literal flag name, not a per-tribe one.
- **Fix:** Clear the flag on the tribe (FROM), or remove it, since nothing reads it.
- **Where:** `toi/common/decisions/eoanb_USA_decisions.txt:1827-1833`, `toi/events/NA_FN_Events_2.txt:2083`, `toi/events/NA_FN_Events_2.txt:2120`, `toi/events/NA_FN_Events_2.txt:2149`

### 06-18 · A USA-owned transfer inside the encroachment outcome does nothing if the USA has split

**Low** · `unguarded-assumption` · confirmed

- **Scenario:** A tribe defends and loses to the USA (encroachment event .9). The option calls USA = { transfer_state = FROM }. If the USA has split into fragments, the transfer goes to a missing tag, so the tribe keeps its state, but the war exhaustion and state-event effects still apply.
- **Why:** The USA scope is written without an exists or owner test, so the outcome changes with the USA's status.
- **Fix:** Use the owner of the encroaching state (for example the one at the event's ROOT), not the USA tag.
- **Where:** `toi/events/NA_FN_Events_2.txt:2099-2116`

### 06-21 · The 1900 Standard Oil window can never be true: date > 1900.1.1 and date < 1900.1.1

**Low** · `date-window` · confirmed

- **Scenario:** The Standard Oil events for the 1900 election year can never fire, because the window is empty. The other presidential-year windows (1876 to 1896) still work.
- **Why:** The two bounds are the same date, so the AND is always false.
- **Fix:** Use date < 1901.1.1, as the earlier windows do.
- **Where:** `toi/events/eoanbr_usa_events.txt:14229-14230`, `toi/events/eoanbr_usa_events.txt:14298-14299`

### 06-23 · ACW_Norton_War is set at declaration and is cleared only by peace paths, so a timed-out war leaves it on

**Low** · `cleanup` · confirmed

- **Scenario:** CAL declares the Norton war. If the surrender missions time out while CAL is no longer at war with USA, acw_peace_deal.5 never runs, and the global flag stays on. Nothing reads ACW_Norton_War, so the cost is only the flag.
- **Why:** The flag is cleared only in the peace-deal options, not on the timeout path.
- **Fix:** Clear the flag in the timeout effects, or drop it if no reader is planned.
- **Where:** `toi/events/eoanbr_acw_events.txt:13211`, `toi/events/eoanbr_acw_events.txt:14116`, `toi/events/eoanbr_acw_events.txt:14173`

### 06-8 · The 1872 election check names "Joseph Norton", not "Joshua Norton", so its "not Norton" test is always true

**Low** · `dead-trigger` · confirmed

- **Scenario:** A Norton-ruled USA reaches 1872. usa_election.7 should be skipped while Norton is ruler, but the test looks for a leader named Joseph Norton, which does not exist. The test passes and the 1872 candidate event runs, so the election goes ahead under Norton.
- **Why:** The character is defined as Joshua Norton (USA_characters.txt:783), and the ISA tree uses the same name. The election file's name is a typo.
- **Fix:** Change the name in usa_election.7 to "Joshua Norton" (and the commented copies at lines 37, 161, 208, 256, 303) and test it on an in-game save.
- **Where:** `toi/events/eoanbr_usa_election_events.txt:392-402`, `toi/common/characters/USA_characters.txt:782-783`

### Works well here

- **Walker's tree has clean exits: defeat reloads the generic Central American tree and clears the target:** Each branch of the Walker tree ends with load_focus_tree of a generic tree, so it does not stop the country. `toi/common/national_focus/nic_vic_walker_ft.txt:157-196`
- **The Civil War can be avoided, and the later election chain branches on that avoidance flag:** The outcome is kept in a global flag that other events read, so the branch is one decision away. `toi/common/decisions/eoanb_USA_acw_decisions.txt:80`
- **Foreign aid to Yaqui resistance is capped per country and fires once:** Each trigger bounds the per-country count, so there is no loop or unbounded stacking. `toi/events/eoanbr_yaqui_events.txt:17-24`


## Britain and its empire

### 07-1 · Britain's 1859 and 1881 elections set the ruling party by popularity and switch elections off, whatever government Britain has

**Medium** · `politics-assumption` · confirmed

- **Scenario:** A player or AI that has changed Britain's government completes ENG_focus_1859_elections (available after 1859.4.30 once the conspiracy bill is done). The focus fires britain.68, which sets ruling_party to centrism or traditional_conservatism by popularity and sets elections_allowed = no. Separately, the KDE calendar fires britain.122 for ENG on 1881.4.27, and a 1880 election focus does the same through its completion reward.
- **Why:** britain.68 has no government-form check; its options pick the ruling party from ideology popularity. The focus is gated on the ENG tag and its prerequisites only. The 1881 election is scheduled for ENG by KDE_bi_yearly_event_fire_1880. The 1865, 1868 and 1874 elections named in the original finding were not found in the calendar.
- **Fix:** Gate the election focus and britain.122 on the government form, or on Britain still being the original country. Let the player pick the ruling party, and reopen elections after each one.
- **Where:** `toi/events/eoanbr_britain_events.txt:5096`, `toi/common/national_focus/uk.txt:5783`, `toi/common/national_focus/uk.txt:6863`, `toi/common/scripted_effects/__eoanbr_KDE_effects.txt:1321`

### 07-10 · The British Burmese or Welsh revolt (BWR) moves states and declares war on Britain before the player picks any option

**Medium** · `unguarded-assumption` · confirmed

- **Scenario:** britain.114 fires for ENG. Its immediate block moves states 128, 130 and 132 to BWR, sets BWR's capital, loads the BWR revolt army and declares war on ENG. Only after that does the player see the options.
- **Why:** immediate runs when the event fires, so the transfer and war happen before any choice. The options only decide how the ENG players feel about it.
- **Fix:** Move the transfers and war into the option effects, or make an option decide them.
- **Where:** `toi/events/eoanbr_britain_events.txt:3263`, `toi/events/eoanbr_britain_events.txt:3280`, `toi/events/eoanbr_britain_events.txt:3319`

### 07-17 · The KDE calendar fires British events for ENG on fixed dates; the 1881 election sets the ruling party whatever the government

**Medium** · `date-window` · confirmed

- **Scenario:** The calendar runs on each monthly tick and fires its scheduled events on their dates for tag ENG. Most are flavour. britain.122 sets the ruling party and elections on 1881.4.27 whatever Britain's government.
- **Why:** The KDE schedule targets ENG directly. Events with no government-form check fire whatever the country has become.
- **Fix:** Gate the calendar's government-changing events on the government form, or move them to focuses the player chooses.
- **Where:** `toi/common/on_actions/on_yearly.txt:3`, `toi/common/scripted_effects/__eoanbr_KDE_effects.txt:1321`, `toi/common/scripted_effects/__eoanbr_KDE_effects.txt:169`

### 07-2 · The Indian sepoy mutiny has no timeout exit: its victory treaty mission re-activates itself every 180 days, so the war can run on

**Medium** · `forever-war` · confirmed

- **Scenario:** The sepoys hold a few provinces and Britain holds the rest. Neither side reaches the surrender_progress or control thresholds, so the victory treaty mission is never available. At its 180-day timeout its timeout_effect activates the same mission again, so the cycle repeats and the war never ends by script.
- **Why:** The victory mission's available block needs RAJ surrender above 0.5 or RAJ holding none of five named states. Its timeout effect re-activates itself. The defeat mission (line 57) also has a 180-day timeout and was not traced further. Only HOI4's own capitulation can end the war.
- **Fix:** Add a timeout outcome that ends the war with white peace or a ceasefire, or a stalemate test after a set time. Keep the re-activation only for the case where a side can still win.
- **Where:** `toi/common/decisions/eoanb_SRS_decisions.txt:2`, `toi/common/decisions/eoanb_SRS_decisions.txt:24`, `toi/common/decisions/eoanb_SRS_decisions.txt:26`, `toi/events/eoanbr_british_colonies_events.txt:7620`

### 07-3 · Sepoy events 22 to 24 (the Indian reform promises) offer three choices, and none of them has any effect

**Medium** · `dead-trigger` · confirmed

- **Scenario:** A sepoy reform promise fires. The player reads three options (full promise, partial reforms, token) and picks any of them. Nothing changes in the game state.
- **Why:** sepoy.22, sepoy.23 and sepoy.24 each have three option blocks with only a name and ai_chance. No effect, flag or event is attached to any of them.
- **Fix:** Give each option real effects (stability, a reform law or idea, a flag for the later mutiny triggers) or remove the options.
- **Where:** `toi/events/eoanbr_sepoy_events.txt:641`, `toi/events/eoanbr_sepoy_events.txt:673`

### 07-5 · If Britain wins the Indian mutiny, every country at war with India that borders it and has its capital in five regions is annexed

**Medium** · `balance-break` · confirmed

- **Scenario:** The sepoys lose and britishindia.1 fires. Every country at war with RAJ, neighbouring RAJ, with its capital in regions 31, 220, 141, 153 or 190 is annexed into RAJ at once, whatever its size or type.
- **Why:** The annexations sit in the immediate block of britishindia.1 and use annex_country with PREV in a loop. The only checks are war with RAJ, neighbour of RAJ and capital region.
- **Fix:** Limit the annexation to the named sepoy-era targets, or to countries that are subjects or have surrendered, and skip independent great powers.
- **Where:** `toi/events/eoanbr_british_colonies_events.txt:7620`, `toi/events/eoanbr_british_colonies_events.txt:7650`, `toi/events/eoanbr_british_colonies_events.txt:7676`

### 07-9 · Irish independence is forced by a mission timeout, and one option makes Ireland take over the ENG tag

**Medium** · `tag-dependency` · needs a test

- **Scenario:** The Irish rising mission times out and britainirishunrest.14 fires. In britainirishunrest.16 the option 'Play Ireland' runs IRE = { change_tag_from = ENG }, which gives the ENG tag to the Irish side.
- **Why:** The timeout branch is a fallback (see 07-20). The tag switch is ai_chance 0, so only a player can take it. How change_tag_from reassigns tags, and whether the ENG tag is lost, is an engine question.
- **Fix:** Confirm in game what change_tag_from does here. If Ireland takes the ENG tag, check that ENG's content and history follow it.
- **What was checked:** The timeout is safe. The tag switch depends on engine semantics that the files do not settle.
- **Where:** `toi/common/decisions/eoanb_ENG_decisions.txt:4238`, `toi/events/eoanbr_britain_events.txt:4150`, `toi/events/eoanbr_britain_events.txt:4062`

### 07-11 · ENG_RAJ_revolt_risk gates decisions and focuses, but no script turns it into a revolt

**Low** · `dead-trigger` · confirmed

- **Scenario:** The risk value rises and falls, and it blocks or unlocks annex decisions and focuses. Nothing starts a sepoy or other revolt from it, so raising the risk has no visible result.
- **Why:** The readers found were annex decisions, focus gates and a floor event (britishindia.11 at line 8307). No event checks the risk to start a revolt. The reader search was grep-based and may miss a few.
- **Fix:** Add a revolt trigger that reads the risk, or remove the variable and its gates.
- **Where:** `toi/common/decisions/eoanb_ENG_decisions.txt:2014`, `toi/common/national_focus/raj_vic_ft.txt:518`, `toi/events/eoanbr_british_colonies_events.txt:8307`

### 07-12 · ENG_focus_cardwells_reforms is reachable from 1875 by date alone; only its alternative flag from the Franco-Prussian war is dead

**Low** · `dead-trigger` · confirmed

- **Scenario:** After 1875 the focus is available once the Cardwell idea is in place. Before 1875 it needs either PRS's eoanb_flag_won_fra_prs_war (which is set) or FRA's eoanb_flag_frace_won_fra_prs (which nothing sets).
- **Why:** The available block is OR date > 1875.1.1 with two flag alternatives. The PRS flag is set at line 654; the FRA flag has no writer.
- **Fix:** Remove the dead FRA flag alternative, or set it in the Franco-Prussian war outcome.
- **Where:** `toi/common/national_focus/uk.txt:1985`, `toi/common/national_focus/uk.txt:1993`, `toi/events/eoanbr_franco_prussian_war_events.txt:654`

### 07-14 · The New Zealand declaration of war on Britain sits in an event chain that nothing starts

**Low** · `dead-trigger` · confirmed

- **Scenario:** The chain would start in nzl_other.17 (a 7-day timer to nzl_other.18). nzl_other.18.a declares war on ENG. But nzl_other.17 has no caller, so the chain never starts.
- **Why:** nzl_other.17 is is_triggered_only and has no writer. nzl_other.18 is only referenced from nzl_other.17 at line 1649.
- **Fix:** Add a caller to nzl_other.17 with the intended trigger (for example, a dominion date or an independence event), or remove the chain.
- **Where:** `toi/events/eoanbr_new_zealand_events.txt:1635`, `toi/events/eoanbr_new_zealand_events.txt:1649`, `toi/events/eoanbr_new_zealand_events.txt:1660`

### 07-15 · About 70 British event ids are not referenced anywhere: 44 of them can never fire, and 26 fire on their own trigger

**Low** · `dead-trigger` · confirmed

- **Scenario:** Events with no caller and is_triggered_only can never fire. Events without that flag fire on their own trigger and are not dead.
- **Why:** Counted over the five British event files: 70 ids appear nowhere except their definition. Of these, 44 are is_triggered_only (dead) and 26 are not (they fire by themselves). Examples of dead ones: britain.10, britishcanada.3, victoria.1.
- **Fix:** Delete the 44 dead triggered-only events or wire them to a caller. Check the 26 self-firing ones for intent.
- **Where:** `toi/events/eoanbr_britain_events.txt:1`, `toi/events/eoanbr_british_colonies_events.txt:1`, `toi/events/eoanbr_victoria_events.txt:110`

### 07-16 · No British-owned content declares war on a European power or joins a European war

**Low** · `ai-rail` · confirmed

- **Scenario:** Britain's wars in the mod are against Indian states, Ireland, the BWR and Britain itself. No focus, decision or event gives Britain a European war, so a player or AI has no route into a continental conflict through British content.
- **Why:** All declare_war_on targets in the ENG decision, event and focus files are colonial or domestic tags. The trade-treaty focuses are the only European content, and they are not wars.
- **Fix:** Give Britain a European war route, for example through the Crimean or Schleswig-era alliance triggers, or accept it as a deliberate colonial-power design.
- **Where:** `toi/common/decisions/eoanb_ENG_decisions.txt:2147`, `toi/events/eoanbr_britain_events.txt:3285`, `toi/common/national_focus/uk.txt:3456`

### 07-4 · The sepoy 'rebellious state diplomacy' flag is cleared only by one option of sepoy.2, and neither mutiny ending clears it

**Low** · `cleanup` · confirmed

- **Scenario:** After the mutiny ends in victory for either side, ENG_sepoy_rebellious_state_diplomacy_flag stays on for ENG, so its diplomacy triggers may keep applying.
- **Why:** The flag is set in several sepoy events and cleared in sepoy.2.b (line 70). britishindia.1 and britishindia.2 do not clear it.
- **Fix:** Clear the flag in the mutiny ending events (britishindia.1 and britishindia.2) and in the mission completion effects.
- **Where:** `toi/events/eoanbr_sepoy_events.txt:70`, `toi/events/eoanbr_british_colonies_events.txt:7621`

### 07-13 · The Irish incident timeout picks a random state and then does nothing with it

**Low** · `cleanup` · needs a test

- **Scenario:** A random Irish state is chosen at timeout and no effect uses it.
- **Why:** Not traced: the timeout effect was not read in full.
- **Fix:** Either use the chosen state or drop the random pick.
- **What was checked:** Not traced. Left as unsure.
- **Where:** `toi/common/decisions/eoanb_ENG_decisions.txt:4268`, `toi/common/decisions/eoanb_ENG_decisions.txt:4316`, `toi/events/_eoanbsys_detrimental_impact.txt:203`

### 07-6 · Sepoy events assume that Britain's India holds particular puppets and that the Sikh and Indian allies are in place

**Low** · `unguarded-assumption` · needs a test

- **Scenario:** A sepoy event that names a puppet or ally fires when that tag does not hold it, so the option does nothing useful or the event runs with no partner.
- **Why:** Not traced in this pass. The cited options were only checked for their names.
- **Fix:** Guard each named-partner effect with exists and is_subject_of checks.
- **What was checked:** Not traced. Left as unsure.
- **Where:** `toi/events/eoanbr_sepoy_events.txt:130`, `toi/events/eoanbr_sepoy_events.txt:298`, `toi/events/eoanbr_sepoy_events.txt:328`

### 07-7 · The Sikh 'bring the sikhs on side' reward fires the sepoy.11 event for each of two tags, KAR and KAS, that exist

**Low** · `unguarded-assumption` · needs a test

- **Scenario:** The focus SRS_bring_the_sikhs_on_side completes and sepoy.11 fires for KAR and KAS if they exist.
- **Why:** The reward uses every_country limited to tags KAR and KAS with exists = yes. The focus is not gated on the Sikh states being in play.
- **Fix:** Confirm what KAR and KAS are meant to be. If they are placeholders, drop the reward.
- **What was checked:** Checked the reward block. Whether KAR and KAS are the intended Sikh tags was not verified.
- **Where:** `toi/common/national_focus/srs_vic_rebellion_ft.txt:158`, `toi/common/national_focus/srs_vic_rebellion_ft.txt:166`, `toi/events/eoanbr_sepoy_events.txt:351`

### Works well here

- **The British focus tree is gated on tag ENG only and does not check government form:** The tree stays out of the government question, so the focuses work for any British government. The election events are the exception (see 07-1). `toi/common/national_focus/uk.txt:3`
- **Mission timeouts give the Irish and BWR chains a fallback outcome:** A missing exit is caught by a timer, so the chain cannot stall. This is the pattern the Mexican and Sepoy chains lack. `toi/common/decisions/eoanb_ENG_decisions.txt:4238`
- **The trade treaty focuses check that the other country exists and is not at war with Britain:** Guards in the available block keep the treaties from being offered to a missing or hostile country. `toi/common/national_focus/uk.txt:3456`


## Russia and Central Asia

### 08-1 · The whole Great Game decision set is hidden: its category needs a global flag nothing sets, and its stage counter can only reach 1

**High** · `dead-trigger` · confirmed

- **Scenario:** A RUS or ENG player never sees the Great Game category, because EDC_great_game_progress is never set. Even if it were, the stage counter global.great_game_stage only goes up by one (in great_game.6.a), so the decisions gated on stage > 2, > 3 and > 4 stay hidden.
- **Why:** EDC_great_game_progress has no writer. great_game_stage has a single writer, add_to_variable by 1 at line 667, and the decisions need more.
- **Fix:** Set EDC_great_game_progress from the first Great Game event, and increase the stage in each step (or set it directly).
- **Where:** `toi/common/decisions/categories/_eoanb_Zone_C_decision_categories.txt:1797`, `toi/common/decisions/eoanb_great_game_decisions.txt:8`, `toi/common/decisions/eoanb_great_game_decisions.txt:365`, `toi/events/eoanbr_great_game_events.txt:667`

### 08-2 · The Great Game start event and the 'Shatter Russia' event have no caller, though the rebellion event great_game.2 does

**Medium** · `dead-trigger` · confirmed

- **Scenario:** The start event never fires, so the Great Game's opening does not happen. great_game.2 does fire, but only from great_game.1.a, which is itself never reached.
- **Why:** great_game.1 and great_game.10 have no writer. great_game.2 is called at line 514 from great_game.1.a.
- **Fix:** Add a caller to great_game.1 (for example, a dated or stage-based trigger) and check the chain from there.
- **Where:** `toi/events/eoanbr_great_game_events.txt:3`, `toi/events/eoanbr_great_game_events.txt:514`, `toi/events/eoanbr_great_game_events.txt:785`

### 08-5 · The Russian reform-question decision checks a flag that nothing sets: the death event sets a differently named flag

**Medium** · `dead-trigger` · confirmed

- **Scenario:** After Alexander II dies, the reform-question decision never appears for Russia, so the reform question is never asked.
- **Why:** The decision needs eoanb_flag_alexander_ii_dead, which has no writer. The death event sets rus_flag_alexander_ii_dead at events/eoanbr_russian_events.txt:3605.
- **Fix:** Set eoanb_flag_alexander_ii_dead in the death event, or change the decision to read rus_flag_alexander_ii_dead.
- **Where:** `toi/common/decisions/eoanb_RUS_decisions.txt:4144`, `toi/common/decisions/eoanb_RUS_decisions.txt:4153`, `toi/events/eoanbr_russian_events.txt:3605`

### 08-13 · Emancipation of Serfs gives political power or swaps an idea; it does not set the emancipation law

**Medium** · `politics-assumption` · needs a test

- **Scenario:** RUS_vic_Emancipation_of_Serfs completes with a swap of lp_serfdom for lp_land_estates if Russia has that idea, else 120 political power. The slavery law law_gradual_emancipation is set in the 1857 history, and nothing in the focus moves Russia's law. So completing the focus changes the ideas, not the legal status of serfs.
- **Why:** The focus is the only reform gate for emancipation. Its completion reward was written for the idea system, while the law is a separate token.
- **Fix:** Confirm with the law system how emancipation is meant to change the law (the law tokens list in law_tokens.txt and the tech unlock in _global_constants.txt:779). Add a law-change step to the focus, and check it works if Russia already has a different slavery law. Unsure whether the idea swap is enough.
- **What was checked:** Emancipation focus swaps an idea and gives political power. Whether it sets the emancipation law was not traced (rus_vic_ft.txt:4277, _global_constants.txt:778).
- **Where:** `toi/common/national_focus/rus_vic_ft.txt:4277`, `toi/common/scripted_effects/_global_constants.txt:778`, `toi/common/scripted_effects/_eoanbr_history_1857.txt:33618`

### 08-3 · The Tashkent siege mission calls an event that does not exist on one branch, and ends with no outcome

**Medium** · `dead-trigger` · needs a test

- **Scenario:** Not traced in full.
- **Why:** Great Game events great_game.11 and great_game.12 were checked: no writers. The siege mission branches were not read.
- **Fix:** Check the missing event id on the branch and give the mission an outcome.
- **What was checked:** Not traced. Left as unsure.
- **Where:** `toi/common/decisions/eoanb_great_game_decisions.txt:118`, `toi/common/decisions/eoanb_great_game_decisions.txt:188`, `toi/events/eoanbr_great_game_events.txt:945`

### 08-4 · Some Russian Alaska and attempt events may have no caller, and the death branch depends on a 1% roll in 1866

**Medium** · `dead-trigger` · needs a test

- **Scenario:** Not fully traced.
- **Why:** xref: russiaalas.1, russiaalas.4 and russiaalas.6 are not is_triggered_only, so they fire on their own triggers. Only russiaalas.3 needs a caller, and it has five. The original's 'six of seven have no caller' does not hold for these ids.
- **Fix:** Recount the attempt events by their real ids and their trigger type.
- **What was checked:** Only partly checked. The 'six of seven' figure is not supported by the three ids traced.
- **Where:** `toi/events/eoanbr_russian_events.txt:3148`, `toi/events/eoanbr_russian_events.txt:3204`, `toi/events/eoanbr_russian_events.txt:3261`

### 08-10 · The Alaska sale's Russian follow-up (russiaforeign.20) has no caller on the USA path

**Low** · `dead-trigger` · confirmed

- **Scenario:** When the USA buys Alaska, the Russian follow-up never fires, so Russia gets no reaction.
- **Why:** russiaforeign.20 is is_triggered_only with no writer. The sale events (russiaforeign.14 to .18) do not call it.
- **Fix:** Call russiaforeign.20 from the USA purchase branch, or remove it.
- **Where:** `toi/events/eoanbr_russian_events.txt:3076`, `toi/events/eoanbr_russian_events.txt:3031`, `toi/events/eoanbr_russian_events.txt:2882`

### 08-6 · The constitution and counter-reform decisions call Alexander III events and flags that may not exist

**Low** · `dead-trigger` · needs a test

- **Scenario:** Not traced: whether the Alexander III event ids exist was not checked.
- **Why:** The decisions were read at their cited lines; the existence of the events was not confirmed.
- **Fix:** Check the event ids and flags, and remove the dead branches.
- **What was checked:** Not traced. Left as unsure.
- **Where:** `toi/common/decisions/eoanb_RUS_decisions.txt:4095`, `toi/common/decisions/eoanb_RUS_decisions.txt:4117`, `toi/common/decisions/eoanb_RUS_decisions.txt:4126`

### Works well here

- **The Alaska focus has a sensible bypass: it closes once the state is no longer Russian:** The focus checks the state's owner, not whether the focus was taken, so it survives the sale's different outcomes. *(not double-checked)* `toi/common/national_focus/rus_vic_ft.txt:470`
- **The reform focus tree does not depend on Alexander II being alive, so reforms still complete after his death:** The reforms are a focus-tree choice, not a live-leader event, so a country that drops Alexander II's line still has a path. *(not double-checked)* `toi/common/national_focus/rus_vic_ft.txt:3844`
- **The influence contest has a sound lead-and-hold rule that can be reused for the Balance of Power:** The test is written as a plain comparison of two counters on the target. It is hysteretic, so it behaves the same for any two rivals. *(not double-checked)* `toi/common/scripted_guis/great_game.txt:76`


## Ottomans and Balkans

### 09-7 · The Ottoman 'Berlin Congress' focus can never open because it needs a flag never set, so its Balkan branch stays locked

**High** · `soft-lock` · confirmed

- **Scenario:** The Ottoman player reaches OTO_mac_great_eastern_crisis, but OTO_mac_berlin_congress (its prerequisite) can never be available, so OTO_mac_stabilize_balkans and what follows it stay locked. The Ottoman Balkan branch ends there.
- **Why:** OTO_mac_berlin_congress is available only with country flag OTO_berlin_congress_complete, which has no setter. OTO_mac_stabilize_balkans requires it as a prerequisite.
- **Fix:** Set OTO_berlin_congress_complete in the Congress result (OTO_russio_turkish_war.13 and .15), or change the availability to the global flag OTO_berlin_congress.
- **Where:** `toi/common/national_focus/oto_mac_ft.txt:1558`, `toi/common/national_focus/oto_mac_ft.txt:1572`, `toi/common/national_focus/oto_mac_ft.txt:1583`

### 09-8 · The Ottoman Sick Man ladder only goes down: OTO_heal_sick_man is defined but never called

**High** · `soft-lock` · confirmed

- **Scenario:** The Ottomans can take the sick-man penalties but never the recovery. Nothing calls OTO_heal_sick_man, so the penalty ladder only goes down.
- **Why:** OTO_heal_sick_man has no caller (prior verdict confirmed). The sick-man ideas and focuses only add to the penalty.
- **Fix:** Call OTO_heal_sick_man from a reform or stability focus, or remove it.
- **Where:** `toi/common/scripted_effects/eoanbr_ottoman_effects.txt:40`, `toi/common/scripted_effects/eoanbr_ottoman_effects.txt:97`, `toi/common/national_focus/oto_mac_ft.txt:1048`

### 09-1 · The Berlin Congress is hosted by Prussia by name: if Prussia is gone when the treaty is disputed, no Congress happens

**Medium** · `dead-trigger` · confirmed

- **Scenario:** France, England or Austria disputes the San Stefano treaty in OTO_russio_turkish_war.11. The flag OTO_berlin_congress is set, and PRS={country_event = OTO_russio_turkish_war.12} runs in the PRS scope. If PRS is not a country, the call does nothing, but the flag is still set. Later disputes see the flag and do nothing, so no Congress happens.
- **Why:** The event sets the flag in the same if block whether or not the PRS scope exists. PRS keeps its tag through German unification: the GER forms are cosmetic (set_cosmetic_tag PRS_GER_*), and the decisions are gated on tag PRS (03 report). Prussia disappears only if the alternative unification route (PRS = exists no, eoanb_GER_decisions.txt:786) is taken, or if Prussia is annexed or collapses.
- **Fix:** Set OTO_berlin_congress only after the PRS call is known to have run (check PRS exists first), or host the Congress with whichever Great Power is strongest and still exists.
- **Where:** `toi/events/eoanbr_ottoman_events.txt:2321`, `toi/events/eoanbr_ottoman_events.txt:2325`, `toi/events/eoanbr_ottoman_events.txt:2326`, `toi/common/decisions/eoanb_OTO_decisions.txt:115`

### 09-10 · The Ottoman war on Bosnia has no scripted peace: the white-peace event needs a flag that is never set

**Medium** · `forever-war` · confirmed

- **Scenario:** The Ottoman war on Bosnia (OTO_events.12, annex_everything) has no scripted end. OTO_events.14, which would give white peace, needs has_country_flag BOS_nevesinje, which nothing sets.
- **Why:** Confirmed by the prior verdict and this pass: no writer for BOS_nevesinje. Capitulation and HOI4's own peace still end the war.
- **Fix:** Set BOS_nevesinje where the Nevesinje revolt starts, or give the war a timeout with white peace.
- **Where:** `toi/events/eoanbr_ottoman_events.txt:935`, `toi/events/eoanbr_ottoman_events.txt:1043`, `toi/events/eoanbr_ottoman_events.txt:1050`, `toi/common/on_actions/00_on_actions.txt:752`

### 09-11 · The Ottoman war on Bulgaria, started by the 1876 revolt, has no scripted peace or timeout

**Medium** · `forever-war` · confirmed

- **Scenario:** OTO_events.22 declares annex_everything war on the new Bulgaria. Nothing gives a timeout, a white peace or a mission, so only capitulation or HOI4's AI peace ends it.
- **Why:** No white_peace on BUL in the Ottoman files. The revolt chain (OTO_events.22 to .25) has no ending.
- **Fix:** Add a mission with a timeout and a white-peace effect, as the Cretan war has.
- **Where:** `toi/events/eoanbr_ottoman_events.txt:1352`, `toi/events/eoanbr_ottoman_events.txt:1383`, `toi/events/eoanbr_ottoman_events.txt:1433`

### 09-15 · The Serbian peace mission does nothing at timeout unless Serbia holds state 107 and a province, so the war can stay open

**Medium** · `forever-war` · confirmed

- **Scenario:** The mission times out after 365 days. If Serbia holds state 107 and province 11586 and is not an Ottoman puppet, both sides get white peace. Otherwise the timeout does nothing and the war stays open.
- **Why:** The white-peace effects sit inside the if on controls_state = 107 and controls_province = 11586. The else branch has no effect.
- **Fix:** Give the timeout a white peace for the else case too, or a surrender-based outcome.
- **Where:** `toi/common/decisions/eoanb_SER_decisions.txt:3158`, `toi/common/decisions/eoanb_SER_decisions.txt:3172`, `toi/events/eoanbr_serbia_events.txt:548`

### 09-19 · The Moldavian union event needs one named ruler, Nicolae Vogoride, to be ruling Moldavia

**Medium** · `tag-dependency` · confirmed

- **Scenario:** The union event walalchian_union.1 fires only while Vogoride rules Moldavia. If he is replaced (by death or event), the union can never be offered.
- **Why:** The trigger has MOL has_country_leader Nicolae Vogoride with ruling_only = yes. The trigger also has original_tag = OTO, which looks wrong for a Romanian union.
- **Fix:** Use a ruler-agnostic trigger (any Moldavian ruler with a union idea), and check the original_tag test.
- **Where:** `toi/events/eoanbr_romanion_union_events.txt:210`, `toi/events/eoanbr_romanion_union_events.txt:241`, `toi/history/countries/MOL - Moldavia.txt:138`

### 09-2 · The Congress result (OTO_russio_turkish_war.13) fires 10 days after the call, without checking the Ottomans still hold the states

**Medium** · `unguarded-assumption` · confirmed

- **Scenario:** The Congress is called. Ten days later OTO_russio_turkish_war.13 runs in the OTO scope. It transfers states 211, 48, 77 and 1273 to BUL, 748 and 1241 to ROM, 1126 to RUS, 108 and 965 to SER and 1204 to MNT, whoever holds them at that time. If OTO no longer exists, the scheduled event never fires.
- **Why:** country_event days = 10 is set up from PRS's hidden effect. The result has fire_only_once and no trigger. transfer_state takes a state from its current owner, so a state that Russia or another country now holds is moved again.
- **Fix:** Check that the states still belong to OTO before each transfer, and check that OTO exists at the time of the result.
- **Where:** `toi/events/eoanbr_ottoman_events.txt:2361`, `toi/events/eoanbr_ottoman_events.txt:2377`, `toi/events/eoanbr_ottoman_events.txt:2398`

### 09-4 · A British guarantee of the Ottomans would block the Russo-Turkish war start, and no history file gives one

**Medium** · `dead-trigger` · confirmed

- **Scenario:** OTO_russio_turkish_war.1 needs OTO not guaranteed by ENG. Only a guarantee given during play blocks it, because the history files give none (the Ottoman guarantees are commented out). If Russia picks option a (ask Austria) and Austria refuses, the war has no route left, because RUS_OTO_preparing_for_war is set only by option b.
- **Why:** is_guaranteed_by = ENG at line 1966 is the only guarantee check. OTO has no give_guarantee in history. The 1882 war decision requires the flag from option b, so the option a route is a dead end when Austria says no.
- **Fix:** Make the 1882 war decision appear whatever Russia chose at option a, or make option a set the flag too.
- **Where:** `toi/events/eoanbr_ottoman_events.txt:1951`, `toi/events/eoanbr_ottoman_events.txt:1966`, `toi/events/eoanbr_ottoman_events.txt:1988`, `toi/common/decisions/eoanb_RUS_decisions.txt:129`

### 09-5 · The 1877 Russo-Turkish war start is limited to 1877.4.1 to 1882.1.1; the fallback needs an option most AIs reject

**Medium** · `date-window` · confirmed

- **Scenario:** If Russia's event OTO_russio_turkish_war.1 does not fire by 1882 and the flag from option b is not set, Russia cannot start the war at all.
- **Why:** Option b (the invasion-preparation option) has ai_chance 5 and is the only way to set RUS_OTO_preparing_for_war, so the 1882 decision only exists if the player chose it. For an AI Russia the window is effectively the only route.
- **Fix:** Let the 1882 decision appear for Russia whenever the Ottoman Eastern Crisis flag is set, or raise option b's AI weight.
- **Where:** `toi/events/eoanbr_ottoman_events.txt:1963`, `toi/events/eoanbr_ottoman_events.txt:1985`, `toi/common/decisions/eoanb_RUS_decisions.txt:137`

### 09-6 · The Russo-Turkish war ends only on surrender-progress thresholds, so a fast Ottoman capitulation skips the San Stefano treaty

**Medium** · `forever-war` · confirmed

- **Scenario:** OTO_russio_turkish_war.8 (Russian victory) needs OTO surrender progress above 0.2 and a 10-day timer. If OTO surrenders outright before the timer fires, HOI4's peace conference takes over and San Stefano never happens. If neither side reaches the thresholds, no script ends the war, and only HOI4's AI peace can.
- **Why:** There is no mission timeout on the war. Its only scripted ends are .8 and .9, which need surrender progress above 0.2 (OTO) or 0.1 (RUS).
- **Fix:** Add a timeout (as the Cretan war mission has at 720 days) that gives white peace and the San Stefano result, so the treaty happens whatever the battlefield does.
- **Where:** `toi/events/eoanbr_ottoman_events.txt:2206`, `toi/events/eoanbr_ottoman_events.txt:2240`, `toi/common/decisions/eoanb_RUS_decisions.txt:129`

### 09-9 · The Ottoman Bulgarian church (BRCC) focus requires Bulgaria not to exist, but Bulgaria exists from the start

**Medium** · `dead-trigger` · confirmed

- **Scenario:** The focus OTO_mac_influtration_BRCC cannot be taken while Bulgaria exists, and Bulgaria exists from 1857 with 11 states in history.
- **Why:** The focus's available block requires BUL exists = no and BUL has OTO_BRCC_founded. BUL owns 11 states at the start, so it exists.
- **Fix:** Make the focus require the Bulgarian state to be a puppet or a successor, or drop the exists = no test.
- **Where:** `toi/common/national_focus/oto_mac_ft.txt:605`, `toi/common/national_focus/oto_mac_ft.txt:620`, `toi/history/states/BUL - Bulgaria.txt:1`

### 09-x2 · If Russia asks Austria first and Austria refuses, the Russo-Turkish war has no route left

**Medium** · `dead-trigger` · confirmed

- **Scenario:** Russia chooses 'get a guarantee from Austria' in OTO_russio_turkish_war.1. Austria refuses in OTO_russio_turkish_war.2.b, and nothing else happens. Russia cannot start the war, because the 1882 war decision needs RUS_OTO_preparing_for_war, which only option b sets.
- **Why:** RUS_OTO_preparing_for_war has one writer, the option b block (line 1988). The decision requires it.
- **Fix:** Set RUS_OTO_preparing_for_war on option a's refusal path too, or let the 1882 decision check the Eastern Crisis flag instead.
- **Where:** `toi/events/eoanbr_ottoman_events.txt:1978`, `toi/events/eoanbr_ottoman_events.txt:2018`, `toi/common/decisions/eoanb_RUS_decisions.txt:143`

### 09-12 · The Montenegrin puppet war and the Albanian war have no white peace anywhere in the mod

**Medium** · `forever-war` · needs a test

- **Scenario:** Grahovac option a (OTO_battleofgrahovac.6) releases Montenegro as a free autonomy and declares a puppet_wargoal war on MNT. OTO_events.31 option b declares annex_everything war on ALB. A grep of the mod finds no white_peace for MNT or ALB, so these wars end only by capitulation. The Ottoman side can be stuck in a long low-level war against a state it has released.
- **Why:** The war is declared in the event, and the matching peace is missing. Other wars in the file (Serbia, Bosnia's peace attempt) do have one.
- **Fix:** Pair each declaration with a timed white peace, and let release (set_autonomy) end the puppet war, the way the Serbian and Trucial cases do.
- **What was checked:** Montenegrin puppet and Albanian wars: no white peace in the cited Ottoman event ranges, but their timeouts were not traced.
- **Where:** `toi/events/eoanbr_ottoman_events.txt:420-460`, `toi/events/eoanbr_ottoman_events.txt:1735-1800`

### 09-17 · Egypt's afr_EGY_vic wars against FROM have no peace and no timeout

**Medium** · `forever-war` · needs a test

- **Scenario:** The colonial dispute events afr_EGY_vic.3 and afr_EGY_vic.5 declare puppet_wargoal war on FROM when Egypt refuses to back down. Neither event sets a mission or a peace. The war runs until one side capitulates, while the rest of the Africa system moves on.
- **Why:** The war is declared by an event without an exit. Egypt's other wars (ETH at egypt_events.txt:644 and 704) do have explicit white peace.
- **Fix:** Add a timeout event that offers white peace, following the ETH pattern, and let the Africa system's outcome set the peace terms.
- **What was checked:** Egypt's afr_EGY_vic wars: no white peace in the Egyptian file for these chains (white_peace ETH sits at lines 644 and 704, for another war). Timeouts not traced.
- **Where:** `toi/events/eoanbr_egypt_events.txt:103-120`, `toi/events/eoanbr_egypt_events.txt:321-340`

### 09-28 · The Ottomans' collapse is one-way and the Balkan states' gains are scripted once, so a strong Ottoman state has no Balkan route back

**Medium** · `balance-break` · needs a test

- **Scenario:** Whatever the Ottomans do after 1878, the Balkan transfers (to BUL, SER, ROM, MNT and RUS) are fixed once. A reforming Ottoman player can rebuild the army and the treasury but cannot win back Rumelia, Bosnia or Bulgaria through any event, and the sick-man level does not change (see 09-8). Each later outcome is a one-off.
- **Why:** The Congress and San Stefano results are one-shot transfers with no revisit, and nothing else in the mod moves states back to OTO.
- **Fix:** Add a revanchist route (a war focus or decision with a casus belli on the lost Balkan states, possibly through the Crete or Bulgarian wars) and let OTO_heal_sick_man reduce the penalty over time.
- **What was checked:** The Ottoman collapse is one-way and the Balkan gains are scripted once, so a strong Ottoman state has no Balkan route back. Plausible from the cited blocks, not traced in full.
- **Where:** `toi/events/eoanbr_ottoman_events.txt:2377-2463`, `toi/events/eoanbr_ottoman_events.txt:2486-2563`, `toi/common/scripted_effects/eoanbr_ottoman_effects.txt:40-96`

### 09-16 · The English Trucial war mission gives white peace at timeout, but its completion effect does not end the war

**Low** · `forever-war` · confirmed

- **Scenario:** When the mission completes (its divisions goal is met), it fires trucial.16 and adds political power, but the war with ENG stays on. The war ends only at timeout (white peace) or by capitulation.
- **Why:** complete_effect has no white_peace. The timeout_effect does set TCS white_peace = ENG.
- **Fix:** Add white peace to the completion effect, or give the completion a clear end.
- **Where:** `toi/common/decisions/eoanb_TCS_decisions.txt:142`, `toi/common/decisions/eoanb_TCS_decisions.txt:176`, `toi/common/decisions/eoanb_TCS_decisions.txt:180`

### 09-18 · The Greek claims event for the Berlin settlement (eoanbr_greece.300) has no caller

**Low** · `dead-trigger` · confirmed

- **Scenario:** Greece never gets its Berlin claims event, so the claims are not offered.
- **Why:** xref: eoanbr_greece.300 has no writer. Its result flags were not traced.
- **Fix:** Add a caller in the Congress result, or remove the event.
- **Where:** `toi/events/eoanbr_greece_events.txt:2855`, `toi/events/eoanbr_greece_events.txt:2856`

### 09-20 · The bankruptcy path is marked #BROKEN, and the debt events for every country sit in a file named for Egypt

**Low** · `cleanup` · confirmed

- **Scenario:** The bankruptcy branch carries a #BROKEN marker, so its state is uncertain. Every country's debt events live in a file named for Egypt, which makes them hard to find.
- **Why:** The marker is at line 798. The debt events in this file are used by all countries.
- **Fix:** Repair or remove the #BROKEN branch and rename the file to a shared debt name.
- **Where:** `toi/events/eoanbr_egypt_debt_system_events.txt:798`, `toi/events/eoanbr_egypt_debt_system_events.txt:761`, `toi/events/eoanbr_egypt_debt_system_events.txt:434`

### 09-22 · berlin_conferance_happened is set by the Africa conference and read only by a deprecated file and a debug decision

**Low** · `cleanup` · confirmed

- **Scenario:** The flag is set but nothing live reads it, so it can be removed.
- **Why:** xref: one writer (line 381) and readers only in the deprecated file and the debug decision.
- **Fix:** Remove the flag and its readers, or use it in the live content.
- **Where:** `toi/events/eoanbr_berlin_conference_events.txt:381`, `toi/common/scripted_guis/DEPRECIATED_colonization.txt:37`, `toi/common/decisions/_debug_decisions.txt:105`

### 09-23 · The French Congress of Berlin focus (FRA_congress_of_berlin) is an empty placeholder with no effect

**Low** · `cleanup` · confirmed

- **Scenario:** A French player can take the focus, but it does nothing.
- **Why:** The focus has no completion_reward and no other effect in its block.
- **Fix:** Give the focus a real effect (a French claim or a Congress vote), or remove it.
- **Where:** `toi/common/national_focus/france_republic.txt:589`, `toi/common/national_focus/france_republic.txt:595`

### 09-25 · Both options of the Congress 'dispute' choice share one localisation key

**Low** · `cleanup` · confirmed

- **Scenario:** The two options of OTO_russio_turkish_war.11 both show the text OTO_russio_turkish_war.11.a, so the player cannot tell them apart.
- **Why:** Both option blocks use name = OTO_russio_turkish_war.11.a.
- **Fix:** Give the second option its own key (.b) and its text.
- **Where:** `toi/events/eoanbr_ottoman_events.txt:2318`, `toi/events/eoanbr_ottoman_events.txt:2330`

### 09-3 · The 1874-1876 Bosnian crop-failure and Nevesinje chain is pinned to dates and almost certain to fire, with no cause behind it

**Low** · `date-window` · confirmed

- **Scenario:** OTO_events.11 fires with a 120-day random timer inside its 13-month window (1874.5.1 to 1875.6.6). OTO_events.12 (the Nevesinje rebellion) then fires with a 50-day timer in its own window (1875.6.1 to 1876.1.1), sets the Eastern Crisis flag and declares war on BOS.
- **Why:** The chance that OTO_events.11 fails to fire in its window is about 4 percent (1 minus exp of -400/120), and the chain then waits on the crop flag. Only OTO's tag is checked, so a successor Turkish tag would never trigger it.
- **Fix:** Give the chain a cause (for example, a bad harvest state) and let the Eastern Crisis start from other triggers too.
- **Where:** `toi/events/eoanbr_ottoman_events.txt:866`, `toi/events/eoanbr_ottoman_events.txt:874`, `toi/events/eoanbr_ottoman_events.txt:935`, `toi/events/eoanbr_ottoman_events.txt:993`

### 09-x1 · A late 'dispute' on the Congress after the San Stefano timeout reruns the Congress results on the Balkan states and Bosnia

**Low** · `unguarded-assumption` · needs a test

- **Scenario:** The timeout (.15) has already moved the San Stefano states, so a late dispute repeats the transfers, sets the Ottoman sick-man flag again, and changes Bosnia's autonomy.
- **Why:** OTO_russio_turkish_war.11 events for France, England and Austria stay pending after the timeout, and the Congress result has no check for the earlier result. Whether pending country events expire in the engine was not checked.
- **Fix:** Clear the pending .11 events when the mission times out, or guard the Congress result on the San Stefano flag.
- **What was checked:** The double run is code-true. Whether the pending events stay open is an engine question to test in game.
- **Where:** `toi/events/eoanbr_ottoman_events.txt:2377`, `toi/events/eoanbr_ottoman_events.txt:2321`, `toi/events/eoanbr_ottoman_events.txt:2487`

### Works well here

- **The Cretan war mission has a 720-day timeout to white peace, the model for other wars:** The mission carries its own timer and exit, so the war cannot run forever, and the cancel trigger covers the tag disappearing. `toi/common/decisions/eoanb_OTO_decisions.txt:143-181`
- **The San Stefano mission and the Congress are mutually exclusive, and a 30-day timeout gives the treaty when no Congress is called:** The mission's cancel trigger and its timeout cover both branches of the same choice, so the Balkan settlement always lands in one of two states. `toi/common/decisions/eoanb_OTO_decisions.txt:106-140`
- **Serbia's 1876 war and the Trucial rebellion both end through explicit white peace events or timeouts:** Each war has an event or mission that owns its exit. `toi/events/eoanbr_ottoman_events.txt:1270-1292`


## East Asia

### 10-13 · If the Shogunate wins the Boshin war, Japan is left as an empty tag with no Meiji path and no cleanup

**High** · `cleanup` · needs a test

- **Scenario:** Event 248 (Shogunate wins): every state of JAP goes to TSH, JAP's subjects become TSH puppets or autonomous daimyo, and the revived RYU and MIT are set up. JAP is never annexed, released or removed. It keeps its tag, its ideas, its imperial focus tree (jap_vic_imperial) and all of its events. Event 247 (seven days later) is for TSH only: it can declare war on EZO. Nothing restores the Emperor, creates a Meiji government or gives CHO or SAT a path to power.
- **Why:** The Shogunate branch only moves states. It never closes the Imperial side, and the imperial focus tree is not reachable without states.
- **Fix:** Decide what the imperial court becomes after a Shogunate win (a court-in-exile country, an annex, or a formable). Then either clean JAP's ideas and focus tree or add the Meiji successor path (CHO or SAT).
- **What was checked:** Event 248 and the Japanese tree were not reopened. The report's account (JAP kept as an empty tag with its Imperial tree) needs a file check before it is acted on.
- **Where:** `toi/events/eoanbr_japan_shogunate_events.txt:9122-9232`, `toi/events/eoanbr_japan_shogunate_events.txt:9195-9200`, `toi/events/eoanbr_japan_shogunate_events.txt:9056-9100`

### 10-1 · If a human France declines to help, Britain can never issue its ultimatum or start the assault, and the war flag stays on

**Medium** · `soft-lock` · confirmed

- **Scenario:** France is a human player. Britain fires the prep decision. France gets secondopiumwarnew.2 and picks option b (No). That option costs 100 political power and sets no flag. Neither SOW_anglo_french_yes nor _no is set, so Britain's ultimatum decision does not appear and the Opium War cannot start. The only other setter of the 'no' flag is secondopiumwarnew.8 option b, which comes much later from the QNG-defeat decisions, so the block lasts until that path runs or never clears.
- **Why:** Option b of secondopiumwarnew.2 has only the political power cost. secondopiumwarnew.3, the only event that moves the war on from a yes, is fired only from option a (line 46). SOW_anglo_french_yes is set at events line 93 and _no at line 115 (both in .3) and _no again at line 379 (.8 option b). The AI never picks No while historical focus is on (ai_chance factor 0).
- **Fix:** Give secondopiumwarnew.2 option b a flag, for example set_global_flag = SOW_anglo_french_no, and fire secondopiumwarnew.3 (or a Britain-side 'France declined' event) so the ultimatum decision is available. Better still, have the decision check the French decision directly instead of relying on a flag that only one option sets.
- **Where:** `toi/events/eoanbr_second_opium_war_new_event.txt:42-58`, `toi/events/eoanbr_second_opium_war_new_event.txt:58-68`, `toi/common/decisions/eoanb_second_opium_war_decisions.txt:3-17`, `toi/common/decisions/eoanb_second_opium_war_decisions.txt:38-46`

### 10-15 · Japan reaches 1894 with no war against Qing China, since no decision or focus starts the Sino-Japanese War

**Medium** · `dead-trigger` · confirmed

- **Scenario:** Japan reaches 1894 with no war trigger. No decision, focus or event declares war on QNG (the 1894 war), no Korean crisis from the Donghak revolt starts it, and the Donghak focus is locked by KOR_lock_focus_tree_donghak, which nothing reads. The 1894 Korean crisis that led to the war does not happen, and the 1895 peace (Shimonoseki) has no content either.
- **Why:** The comment at kor_vic_ft.txt:603 ('trigger donghak peasant revolt on 1894.11.1') marks an unfinished plan. Searches for declare_war_on, war focuses and Sino-Japanese words in JAP and KOR files found nothing.
- **Fix:** Write the 1894 Donghak trigger (a date plus a stability or donghak-strength check, not only the date) and a Japanese war decision or focus against QNG for the Korean crisis. Keep the war reachable by cause (Korea, Ryukyu, Taiwan) rather than a date alone.
- **Where:** `toi/common/national_focus/kor_vic_ft.txt:571`, `toi/common/national_focus/kor_vic_ft.txt:603`, `toi/common/national_focus/kor_vic_ft.txt:598-600`

### 10-2 · Once France drops out of the Second Opium War, Britain has no scripted exit unless it takes Peking or fails

**Medium** · `forever-war` · confirmed

- **Scenario:** France is out of the coalition. Britain gets secondopiumwarnew.9 ('continue alone?') and picks option a (yes), which has no effect. The Beijing assault still needs SOW_anglo_french_yes, which stays set after France leaves. The scripted exits are the Peking treaty (secondopiumwarnew.29, which clears the war flags) and the British failure event (secondopiumwarnew.10). Neither has a timer. HOI4 itself ends the war if QNG or Britain capitulates and a peace conference runs, so this is a stall risk, not a certainty: it needs QNG to hold out and Britain to be unable to take Peking.
- **Why:** No event or decision counts elapsed days, and none of the war's outcomes depends on a date. The only exits are the Peking treaty and the failure event. Option a of .9 does not change any flag or timer.
- **Fix:** Add a scripted outcome for the stall (a monthly check on the British side after N months with no assault progress that fires the failure or a settlement event). Also make 'continue alone' clear SOW_anglo_french_yes so the Beijing decision is not open to a French-less Britain by default.
- **Where:** `toi/events/eoanbr_second_opium_war_new_event.txt:386-415`, `toi/events/eoanbr_second_opium_war_new_event.txt:417-438`, `toi/events/eoanbr_second_opium_war_new_event.txt:1427-1523`, `toi/common/decisions/eoanb_second_opium_war_decisions.txt:217-243`

### 10-11 · The Boshin war has no scripted exit if neither side reaches the 0.64 surrender threshold

**Medium** · `forever-war` · needs a test

- **Scenario:** Japan and the Shogunate are at war. Each side's surrender missions require surrender_progress above 0.64 (imperial mission for the Shogunate win, Shogunate mission for the Japanese win). Their timeouts re-activate while at war. No white peace or stalemate event exists. HOI4's normal capitulation or peace conference still ends the war if one side collapses, so a stall needs both sides to hold progress under 0.64.
- **Why:** The only exits are surrender progress and the two completion events (248 for a Shogunate win, 249 for a Japanese win). Neither has a timeout, stalemate test or white peace.
- **Fix:** Add a stalemate exit (after N months at war with both progress values below 0.64, fire an outcome event with a white peace and terms). Keep the surrender missions as the normal path.
- **What was checked:** Surrender missions at decisions lines 163-231 and events 9122-9260 were not reopened. The absence of a stalemate exit follows from the report's file list but was not checked for every path.
- **Where:** `toi/common/decisions/eoanb_TSH_decisions.txt:163-196`, `toi/common/decisions/eoanb_TSH_decisions.txt:198-231`, `toi/events/eoanbr_japan_shogunate_events.txt:9122-9150`, `toi/events/eoanbr_japan_shogunate_events.txt:9232-9260`

### 10-5 · A Taiping win over the Qing gets only the 17-focus Taiping tree, with no treaty or administration content after it

**Medium** · `soft-lock` · needs a test

- **Scenario:** TAI beats QNG in a war. The peace conference runs and moves the true_china flag. TAI keeps tai_vic_rebellion_ft, which has 17 focuses; its last one is tai_ways_of_the_west. Shi Dakai's choices, the Shanghai march and the western promises are the only other content. There is no treaty or administration content for the rest of the game.
- **Why:** The Taiping focus tree has no peace, recognition or administration focus. The true_china handover in on_peaceconference_ended (00_on_actions.txt around lines 505-521) sets a flag. The load_focus_tree calls for the new-mandate tree are in qing_reb.17's branches (eoanbr_qing_events.txt lines 2423 and 2506), not in the peace handler I read.
- **Fix:** Load CHI_new_mandate_1872 (or a Taiping-specific successor tree) from the on_peaceconference_ended true_china handover when the winner is TAI, and add a late TAI focus branch for treaties and administration. Until then, add a TAI-only tail to tai_vic_rebellion_ft that does not depend on the Qing path.
- **What was checked:** CHI_new_mandate_1872 is loaded for TAI inside qing_reb.17 (events lines 2423, 2506, 2601), so the new tree depends on that event firing (see 10-7). The peace-conference handler was not traced, so whether a Taiping victory in a normal war reaches it is open.
- **Where:** `toi/common/national_focus/tai_vic_rebellion_ft.txt:290-307`, `toi/common/national_focus/tai_vic_rebellion_ft.txt:1-9`, `toi/events/eoanbr_qing_events.txt:2418-2423`, `toi/common/on_actions/00_on_actions.txt:310-526`

### 10-7 · The Qing-shattering mission for UCT may never complete, so the Qing collapse event may never fire

**Medium** · `dead-trigger` · needs a test

- **Scenario:** At startup UCT activates eoanb_treaty_QNG_shattered_qing. It is available only when QNG surrender_progress is above 0.60 or QNG does not control state 608. If that never happens by 1884 (days_mission_timeout 10097), the mission lapses with no timeout_effect. qing_reb.17 (the Qing shattering) never fires, and so neither does the 1872 warlord period, the rebel white peaces it carries, or the new-mandate tree for the successors.
- **Why:** A mission activated for UCT runs its available block, and completion follows from that (the mission machinery is the engine's), so this may work. Whether the engine completes a mission owned by a dummy country is the open question. What the code does show: the mission's only trigger for qing_reb.17 is its availability (QNG surrender_progress above 0.60 or QNG not controlling state 608) before 10097 days have passed, and there is no timeout_effect.
- **Fix:** Confirm in a save whether the UCT mission completes. If not, or if the Qing never meets its availability, move the check into a monthly effect on QNG that fires qing_reb.17 at the same threshold.
- **What was checked:** The mission activation for UCT and the 1884 timeout could not be settled from files. Mission completion for a dummy-owned mission is an engine question; a save check would settle it.
- **Where:** `toi/common/decisions/eoanb_CHI_decisions.txt:2-22`, `toi/common/on_actions/_on_startup_events.txt:72-74`, `toi/events/eoanbr_qing_events.txt:1921-1940`

### 10-8 · Rebel wars against the Qing have no timer; some end only if the Qing-shattering event fires

**Medium** · `forever-war` · needs a test

- **Scenario:** A rebel tag declares annex_everything on QNG and sets its rebel flag. The war ends if the rebel is defeated, the Qing capitulate (peace conference), or one of the scripted white peaces fires. A rebel whose only scripted exit is qing_reb.17 stays at war if that event never fires (see 10-7).
- **Why:** Rebels declare annex_everything on QNG with no timer. White peace is sent in each rebel's own event branch (qing_reb.1-16) or, for the rest, in qing_reb.17. Whether a given rebel is closed by its own branch or only by qing_reb.17 was not checked for every tag. The Qing may also capitulate, which the engine handles through the peace conference.
- **Fix:** Give every rebel war a timeout (a monthly check on the rebel tag with a date or a stalemate test), a white peace path for when the Qing lose the state they are fighting over, and an exit that does not need qing_reb.17. Audit which rebels are only closed by qing_reb.17 (the report does not list them all).
- **What was checked:** Rebel wars declare annex_everything on QNG with no timer (eoanbr_qing_events.txt 819-866, 1938-1968). Whether each rebel has its own white peace branch was not checked for every tag.
- **Where:** `toi/events/eoanbr_qing_events.txt:819-823`, `toi/events/eoanbr_qing_events.txt:862-866`, `toi/events/eoanbr_qing_events.txt:1938-1968`, `toi/events/eoanbr_qing_events.txt:2084-2145`, `toi/events/eoanbr_qing_events.txt:2363-2420`, `toi/events/eoanbr_qing_events.txt:2484-2562`, `toi/common/ideas/eoanbr_china_ideas.txt:13-30`

### 10-16 · The Korean lock flag for the Donghak focus is set but never read

**Low** · `cleanup` · confirmed

- **Scenario:** KOR_teachingschoe completes and sets KOR_lock_focus_tree_donghak. Nothing checks that flag, so the lock does nothing and Korea's later Donghak focuses stay open on their own terms.
- **Why:** The flag was probably meant to close the donghak branch once it is taken. No trigger reads it.
- **Fix:** Either add the flag check to the donghak focuses (prerequisite or available) or delete the set.
- **Where:** `toi/common/national_focus/kor_vic_ft.txt:571`, `toi/common/national_focus/kor_vic_ft.txt:550-575`

### 10-17 · Three Siam events (siam.8, siam.9, siam.11) have no callers, and two options of siam.1 do nothing

**Low** · `dead-trigger` · confirmed

- **Scenario:** siam.8 (guarantees to Vietnam and Burma), siam.9 (East Asia Alliance faction) and siam.11 (envoys to China) are never fired. siam.1 is fired for France when the Bangkok treaty focus completes. Its options a ('return colonies') and b ('compromise') have no effect at all, so France gets a choice that changes nothing.
- **Why:** The events were written for a design that was later dropped. The only effect in siam.1 is the opinion change in option c.
- **Fix:** Either wire siam.1 a and b to the real Cochinchina and Cambodia transfers (coordinate with the French Cochinchina agent) or remove the options. Fire or delete siam.8, .9 and .11.
- **Where:** `toi/events/eoanbr_siam_events.txt:24-36`, `toi/events/eoanbr_siam_events.txt:190-240`, `toi/common/national_focus/sia_vic_ft.txt:1657`

### 10-18 · Siam cannot refuse the Spanish demand to give up Cambodia

**Low** · `unguarded-assumption` · confirmed

- **Scenario:** When Cambodia is a subject of Siam and Spain completes its Pacific holdings focus, Siam gets siam.12 with a single option (agree). Spain then gets siam.13 and the has_CAM_protectorate_flag. There is no option to refuse and nothing for the case where Siam is at war with Spain.
- **Why:** The event assumes Siam will always give in. It is a forced concession, and the decision is not Siam's to make.
- **Fix:** Add a refusal option that starts a war (or a cost in stability and prestige) and make the agree option conditional on Siam's military strength or on a lost war.
- **Where:** `toi/events/eoanbr_siam_events.txt:274-288`, `toi/common/national_focus/spr_6dy_ft.txt:3925-3949`

### 10-20 · The Taiping princely-influence category points at a scripted GUI in a deprecated file, and it is hidden

**Low** · `cleanup` · confirmed

- **Scenario:** The TAI_princely_interactions category is set to visible = always no, so the Taiping never see it. Its scripted GUI (taiping_princely_influence) lives in a file marked DEPRECIATED, and its window would not load even if the category was shown.
- **Why:** Leftover from an older design of the Taiping princes. Nothing else uses it.
- **Fix:** Delete the category and its scripted GUI, or move the GUI out of the deprecated file if the princely design comes back.
- **Where:** `toi/common/decisions/categories/_eoanb_Zone_D_decision_categories.txt:28-43`, `toi/common/scripted_guis/DEPRECIATED_colonization.txt:2111-2116`

### 10-3 · The Opium War ongoing flag is set on day one by the Raj startup block, not when Britain declares war

**Low** · `cleanup` · confirmed

- **Scenario:** From 1857 the eoanb_flag_sow_ongoing global flag is already on, so every Opium War decision and the QNG-side decisions are visible before anybody has started the war. A player who never plays the British prep decision sees the category from the start.
- **Why:** The flag is set inside the RAJ scope of the 1857 startup, next to the Sepoy rebellion flag. It seems to have been copied from the Sepoy setup, and nothing ties it to the war starting.
- **Fix:** Set eoanb_flag_sow_ongoing from eoanbr_second_opium_war_new_event.txt secondopiumwarnew.1 (the prep event) instead. Keep the clear in the peace and failure events as they are.
- **Where:** `toi/common/on_actions/_on_startup_events.txt:358`, `toi/common/decisions/eoanb_second_opium_war_decisions.txt:3-36`

### 10-4 · Taiping intro events and the Shi Dakai march unlock are never fired, and the unlock names a focus that does not exist

**Low** · `dead-trigger` · confirmed

- **Scenario:** No file fires taiping_rebellion.1, .2 or .3 (grep finds only the definitions). So Shi Dakai never gets the 'how to deal with him' choice from that file. The unlock in .3 names tai_focus_march_of_shi, but the focus is called tai_march_of_shi, so even if .3 ran the unlock would do nothing.
- **Why:** The file is a leftover of an older design. The live Shi Dakai choice is qing_reb.20, fired from the TAI focus tai_dealing_with_shi_dakai.
- **Fix:** Delete taiping_rebellion.1-3 or move them into a live path. If they are kept, fix the unlock to tai_march_of_shi and fire .2 from the Taiping start.
- **Where:** `toi/events/eoanbr_taiping_events.txt:4-22`, `toi/events/eoanbr_taiping_events.txt:25-58`, `toi/events/eoanbr_taiping_events.txt:61-77`, `toi/common/national_focus/tai_vic_rebellion_ft.txt:56-75`

### 10-9 · Five rebel tags (Taiping, Guangxi, Nien, Panthay, Sichuan Clique) miss the no-trade flag through a misspelt history flag

**Low** · `unguarded-assumption` · confirmed

- **Scenario:** A rebel tag such as TAI (Taiping) starts with the QNG rebel idea but without the rebel_uprising flag, so the economy's can_trade check does not block it and it trades like a normal state. Five tags are affected: TAI, GXC, NIE, PTH and SIC. Other rebel tags are set with the correct flag.
- **Why:** Five history files use set_country_flag = rebel_uprisisng. The economy's can_trade trigger checks rebel_uprising, so these tags are not blocked from trading. Earlier I wrote that TAI was the only odd one; that was wrong.
- **Fix:** Correct the spelling in all five files, then decide whether rebels should be unable to trade from the start (the trigger suggests yes).
- **Where:** `toi/history/countries/TAI - Taiping.txt:102`, `toi/history/countries/GXC - Guangxi.txt:63`, `toi/history/countries/NIE - Nien.txt:56`, `toi/history/countries/PTH - Panthay.txt:59`, `toi/history/countries/SIC - Sichuan Clique.txt:64`, `toi/common/scripted_triggers/_economy_scripted_triggers.txt:456-460`

### 10-12 · The Tokugawa navy defection mission is activated for UCT; whether it can complete is an engine question

**Low** · `dead-trigger` · needs a test

- **Scenario:** When the Boshin war starts, event 205 runs UCT = { activate_mission = JAP_decision_boshin_war_tokugawan_navy_defect }. The mission belongs to UCT, not to the Shogunate. No player controls UCT, so the mission's completion (and its event 240) may never happen. The Shogunate never gets the navy defection it was designed for.
- **Why:** Event 205 activates JAP_decision_boshin_war_tokugawan_navy_defect for UCT. A mission's available block and complete_effect still run when activated, so this may work. Its only availability check is TSH surrender_progress above 0.3, which is global. Whether the engine completes a dummy-owned mission is the open question.
- **Fix:** Confirm with a save. If it does not complete, activate the mission on TSH instead.
- **What was checked:** Activation for UCT is at events line 8668 (xref confirmed). Whether a mission owned by a dummy country completes is an engine question.
- **Where:** `toi/common/decisions/eoanb_TSH_decisions.txt:131-161`, `toi/events/eoanbr_japan_shogunate_events.txt:8668`

### 10-14 · The Imperial victory focus needs an ongoing war with TSH, and TSH's existence is its only bypass

**Low** · `tag-dependency` · needs a test

- **Scenario:** down_with_the_shogun is available only while JAP is at war with TSH, and its bypass is TSH not existing. If the Boshin war never starts (crisis success) or the war ends through a white peace, the focus is locked. The bypass also means a TSH that exists but is no longer at war stays locked out.
- **Why:** The focus is tied to a war state and one tag, not to whether the Shogunate is still a power.
- **Fix:** Let the focus also be available when TSH controls no states (not only when it does not exist), and when JAP has already won by other means.
- **What was checked:** jap_vic_imperial.txt focus lines were not reopened.
- **Where:** `toi/common/national_focus/jap_vic_imperial.txt:380-420`, `toi/common/national_focus/jap_vic_imperial.txt:20-29`

### 10-19 · In siam.5 'China No', the owner of state 974 declares war on Siam; the owner may be Siam itself

**Low** · `crash-risk` · needs a test

- **Scenario:** siam.5 is fired in Siam's scope. Its option b runs OWNER of state 974 and has that country declare puppet_wargoal_focus on Siam. If state 974 is owned by Siam (the one who fired the event), Siam would declare war on itself. Whether that can happen depends on who owns 974 at the time.
- **Why:** The effect does not check that the OWNER differs from ROOT. The code was not run, so this is a possibility, not a seen crash.
- **Fix:** Guard option b with a trigger that OWNER is not ROOT, and check that state 974 is owned by a country other than Siam before the war starts.
- **What was checked:** siam.5 option b runs OWNER of state 974 and declares war on ROOT. The case where Siam owns 974 was not checked against the state's history or the transfer in option a.
- **Where:** `toi/events/eoanbr_siam_events.txt:106-135`, `toi/common/national_focus/sia_vic_ft.txt:1885-1892`

### 10-21 · The Xiang army disbanding event only runs for the QNG tag, so a successor that keeps the Xiang army is left with it

**Low** · `tag-dependency` · needs a test

- **Scenario:** When TAI dies (TAI exists = no) and QNG still has the Xiang Army template, qing_reb.21 disbands it. The trigger requires TAG = QNG. If the Qing has already been renamed or replaced (for example, by the shattering, which sets a cosmetic tag), the event never fires and the Xiang Army template is not removed.
- **Why:** The event is written against one tag. The cosmetic tag changes made by qing_reb.17 break that link.
- **Fix:** Use a country flag or a has_template check on any country with the Xiang Army template, not TAG = QNG.
- **What was checked:** xref: qing_reb.21 fires by itself (not triggered-only). Its trigger (TAG = QNG per the report) was not read.
- **Where:** `toi/events/eoanbr_qing_events.txt:2812-2838`

### Works well here

- **The Boshin war starts only when the bakumatsu crisis fails, and a successful Kobu-gattai crisis avoids it:** The war is a consequence of a crisis outcome, not a date. The success branch stays fully playable. *(not double-checked)* `toi/common/scripted_effects/0_eoanb_crisis_effects.txt:185-199`
- **The Shi Dakai focus pair and the march on Shanghai are guarded by an OR prerequisite, so the tree cannot lock on one choice:** The prerequisite is written as an OR, so the two Shi Dakai branches cannot block the Shanghai march. *(not double-checked)* `toi/common/national_focus/tai_vic_rebellion_ft.txt:76-95`
- **The Peking treaty and the British failure both clean up the war flags and pay out to all the powers:** Each war outcome has an explicit cleanup, which the Opium war's other flags depend on. *(not double-checked)* `toi/events/eoanbr_second_opium_war_new_event.txt:1427-1443`
- **When the Qing shatter, the Taiping get the new-mandate tree, with TAI-only branches and a guard against annexing themselves:** The tree uses allow_branch to split the two sides of one rivalry instead of trusting the player to avoid the focus. Taiping content is kept separate from the Qing side. *(not double-checked)* `toi/events/eoanbr_qing_events.txt:2418-2423`


## Africa

### 11-1 · Berlin voters come from a fixed power list: powers off it can never be invited, and the ENG and POR seats are hard-coded

**Medium** · `tag-dependency` · confirmed

- **Scenario:** Portugal's EDC_berlin_con.1 offers ENG (.4) or Germany (.5). Option a of .4 flags ENG and POR and fires .5 in Prussia. Prussia's option a (.5) or France's (.7) makes the host a voter and adds the host, POR and ENG to berlin_conferance_voters by tag, then calls afr_send_event_to_voting_nations, which sends the invitation .6 to the fixed list of powers (FRA, PRS if Germany formed, GEC, ENG, DEN, SWE, HOL, BEL, USA if no CSA, OTO, SPR, AUS, RUS, ITA if formed). Accepting .6 option a flags the country and adds it to the array. A major power not on the list (for example a non-historical successor) can never be invited.
- **Why:** The voter array is built in the host branches (.5 and .7, plus .4's flags) and in .6 acceptance, and the invitation list is a literal list of tags in afr_send_event_to_voting_nations. Acceptance is the player's or the AI's choice (.6 option a ai_chance), so an invited power may still decline. Voting itself is in ber_voting_decision (decisions file lines 3-128), which needs the target to hold afr_colonial_power, FRA_has_colonial_ambitions, or be ENG or POR, and the access rules.
- **Fix:** Build the invitation list from one routine that checks the colonial conditions (afr_colonial_power or FRA_has_colonial_ambitions) and the great power test used in .4 and .6, so the list is not a fixed tag list. Keep ENG and POR as seats only if Strat wants them.
- **Where:** `toi/events/eoanbr_berlin_conference_events.txt:136-160`, `toi/events/eoanbr_berlin_conference_events.txt:219-245`, `toi/events/eoanbr_berlin_conference_events.txt:327-340`, `toi/events/eoanbr_berlin_conference_events.txt:262-300`, `toi/common/scripted_effects/0_eoanb_colonialisation_effects.txt:1161-1175`

### 11-10 · Only Portugal can start the Berlin Conference, and only with a precise set of conditions

**Medium** · `tag-dependency` · confirmed

- **Scenario:** EDC_berlin_con.1 needs original_tag = POR, ENG existing, date after 1884.05.05, and one of: Germany formed, GEC existing, Austria or Russia with a colonial-region state, or date after 1887.01.01. No other event calls .1 (whole-mod grep). If Portugal is not the original tag holder, the Berlin conference does not start from the Berlin path. The region flags can still be set by the two tribal decisions (see 11-6), so annexation is not entirely dependent on the conference.
- **Why:** The conference start is a single event on a single tag. Its fallback date (1887) is the only way it can start without Germany.
- **Fix:** Let any colonial-minded power with overseas interests call the conference after the scramble ping, with Portugal as one option, not the only one.
- **Where:** `toi/events/eoanbr_berlin_conference_events.txt:4-37`, `toi/events/eoanbr_berlin_conference_events.txt:14-37`

### 11-11 · A timed-out Berlin vote counts for the voter itself, without checking that the voter can claim the region

**Medium** · `unguarded-assumption` · confirmed

- **Scenario:** If a voter does not act within 60 days, voting_timeout runs timeout_effect, which adds 1 to conferance_vote_@ROOT (the voter itself) and to the total. The mission does not check the ber_voting_decision_self conditions (colonial idea, land access). A voter with no access to a landlocked region can still collect a vote on that region, and so win it under the rule for the strongest bid. This can happen on the main path wherever a voter is still waiting when its 60 days run out, and the AI may not act within 60 days; how often that happens was not checked.
- **Why:** The timeout reads as a fallback vote for the country, not as a neutral abstention, and it skips the access test.
- **Fix:** Make a timeout an abstention (no vote added), or run the same target and access test as ber_voting_decision_self before adding the vote.
- **Where:** `toi/common/decisions/eoanb_AFR_victorian_decisions.txt:1084-1110`, `toi/common/decisions/eoanb_AFR_victorian_decisions.txt:1098-1108`

### 11-13 · Colonial annex wars have no scripted exit if neither side capitulates

**Medium** · `forever-war` · confirmed

- **Scenario:** A colonial power taking an annex decision declares take_claimed_state wars on the AI owners of resistor capitals and border states (eoanb_AFR_victorian_decisions.txt line 1240). HOI4 ends a war when one side capitulates, so these wars usually end when the tribe loses its last states. The scripted exits are: the exhaustion mission (afr_war_exhaustion_mission_exertion, RCE_AFR_prosperity_decisions.txt 5161, allowed only for tribal nations per its allowed block, so the colonial attacker never gets it); and option e of afr_war_exhaustion_exertion.1 (_RCE_afr_regional_power.txt 6158-6266), which needs has_offensive_war and surrender_progress under 0.10 for the ROOT. A tribal defender is seldom on offence, so the option is hidden to it. Only if a tribe keeps a few states it cannot be beaten (and is out of reach) does the war stay open; how likely that is depends on distance and terrain, which were not judged.
- **Why:** The exhaustion exit was written for tribal attackers and does not reach the colonial side that starts most of these wars. Take_claimed_state wars have no end condition of their own.
- **Fix:** Add an optional timeout for take_claimed_state wars (for example, a year without a state changing hands) that offers white peace with the claimed states as the only term. This only matters if a stalemate is likely; check the simulator or a game run first.
- **Where:** `toi/common/decisions/eoanb_AFR_victorian_decisions.txt:1240-1262`, `toi/common/decisions/RCE_AFR_prosperity_decisions.txt:5161-5230`, `toi/events/_RCE_afr_regional_power.txt:6104-6268`, `toi/events/_RCE_afr_regional_power.txt:6260-6266`

### 11-3 · Berlin winners get claims but no cores, although the code and comments say cores

**Medium** · `dead-trigger` · confirmed

- **Scenario:** Once voting works (see 11-1), .16 calls afr_ber_assign_claims_to_winner, which adds state claims and sets BC_Granted_<region> flags on the winner. It never calls afr_ber_assign_cores_to_winner, which is the only effect that adds cores, and nothing else calls it. The winner therefore cannot get cores, so the region's states are not core territory for the winner and lose that protection in peace talks. The comment in .16 says 'assign cores', which suggests the call was lost in an edit.
- **Why:** afr_ber_assign_cores_to_winner (defined at line 1780) contains add_core_of and the BC flags, but has no caller. The claims effect does the flag-setting and nothing more.
- **Fix:** Decide whether cores are wanted (Strat's design). If they are, call afr_ber_assign_cores_to_winner from .16 after the claims, or move the add_core_of into the claims effect and delete the dead one. If they are not, delete the dead effect and fix the comment.
- **Where:** `toi/events/eoanbr_berlin_conference_events.txt:648-656`, `toi/common/scripted_effects/0_eoanb_colonialisation_effects.txt:1583-1590`, `toi/common/scripted_effects/0_eoanb_colonialisation_effects.txt:1780-1800`, `toi/common/scripted_effects/0_eoanb_colonialisation_effects.txt:1305-1319`

### 11-4 · afr_ber_check_if_owns_colonial_state reads the variable on GER, not on the UCT, so it is always false

**Medium** · `tag-dependency` · confirmed

- **Scenario:** The AI vote weighting gives a factor 3 bonus to a candidate that already owns or has subjects in the region being voted on. The trigger checks each region with GER = { check_variable = { current_region_conferance_vote = N } }. That reads a variable on the GER country. The variable is set on UCT, never on GER, so the read is 0, the AND branches for regions 1-24 are false, and the bonus never applies. In a world where Germany does not exist, the same tag-level check fails the same way.
- **Why:** current_region_conferance_vote lives on the UCT scope (set in .18 and .15 with UCT = { ... }). Writing GER = { check_variable } was probably meant to be UCT = { check_variable } inside a FROM scope.
- **Fix:** Replace GER = { check_variable = ... } with UCT = { check_variable = ... } in each of the 24 branches, and test that a country owning states in a region gets the factor 3 bonus (sim or a quick log). Do not rely on a tag.
- **Where:** `toi/common/scripted_triggers/_RCE_afr_region_checks.txt:1-30`, `toi/common/scripted_triggers/_RCE_afr_region_checks.txt:15`, `toi/common/scripted_triggers/_RCE_afr_region_checks.txt:29`, `toi/common/decisions/eoanb_AFR_victorian_decisions.txt:465-482`, `toi/common/decisions/eoanb_AFR_victorian_decisions.txt:877-886`

### 11-6 · A region claim sits on one winning country, so if that country loses the colonial idea or dies, its region can never be annexed

**Medium** · `soft-lock` · confirmed

- **Scenario:** Region flags are country flags on the holder. Holders come from the Berlin claims (afr_ber_assign_claims_to_winner) and from two tribal decisions that set BC_Granted_Zanzabar (RCE_AFR_tribal_war_decisions.txt line 2831) and BC_Granted_Kenya (line 2863) directly. The annex decision needs the holder to keep afr_colonial_power. If the holder is annexed, releases its territory, or loses the idea, the annex decision is unavailable. Afterwards afr_ber_check_if_already_colonised still returns true for the region because the flag exists on the holder, and the conference is over, so no re-vote runs. Whether the flag is removed when the holder ceases to exist, and whether it can be reassigned, depends on engine behaviour and was not checked.
- **Why:** Region ownership is written as a country flag on the winner instead of a global record of the region's assigned power. Nothing re-opens the region or re-assigns it when the holder disappears.
- **Fix:** Store the assignment as a global variable per region (for example global.afr_region_power_<n> = tag id). When the holder is gone, or after a set number of months, reopen the region for a single re-vote or give it to the strongest eligible power. A neutral fallback is in the design notes.
- **Where:** `toi/common/scripted_effects/0_eoanb_colonialisation_effects.txt:1583-1590`, `toi/common/scripted_effects/0_eoanb_colonialisation_effects.txt:1976-1985`, `toi/common/scripted_triggers/_RCE_afr_region_checks.txt:474-480`, `toi/common/decisions/eoanb_AFR_victorian_decisions.txt:2688-2695`

### 11-7 · The Scramble only starts when Britain exists as ENG, and then only once

**Medium** · `tag-dependency` · confirmed

- **Scenario:** EDC_afr.48 is the scramble ping. It runs only on the tag ENG (trigger 'tag = ENG'), 20-day MTTH, and needs either a date after 1881, or a tech pair before that (tech_projects_fund_inland_expeditions plus a joint-stock tech after 1870, or germ theory plus gauge standardisation after 1879). If Britain has been broken up or is played by a successor tag, the scramble never starts, and no European power gets is_historical_colonial_power or the four overseas techs. Those techs are what give afr_colonial_power (tech_projects_overseas_interests calls afr_give_colonal_power), so no country can annex at all.
- **Why:** The start is tied to one tag, and the rest of the scramble depends on that single event. The date gate is hard-coded.
- **Fix:** Trigger the scramble on a condition that does not depend on ENG (for example, at least N great powers have overseas_interests or a colony-capable state), or let any great power's event start it. Keep the date and tech gate as the timing rule.
- **Where:** `toi/events/_RCE_edc_african_foreign_relations.txt:4560-4620`, `toi/events/_RCE_edc_african_foreign_relations.txt:4575`, `toi/events/_RCE_edc_african_foreign_relations.txt:4601`, `toi/events/_RCE_edc_african_foreign_relations.txt:4612-4625`

### 11-12 · AI Berlin votes follow historical focus rules; with focus off the weights are a fixed historical list

**Medium** · `ai-rail` · needs a test

- **Scenario:** The ai_will_do of ber_voting_decision gives +20 to a named tag for named regions when is_historical_focus_on = no (for example FRA on regions 2 and 3, ENG on 4 and 6, PRS on 7). When focus is on, the same tags get factor 10 on other regions (FRA on 23 and 24). The weights name tags and regions in one table, so a non-historical Britain or France gets the bonus for regions that are only history. The BEL factor 100 for Kongo (region 12) applies when focus is off. The weights therefore keep the historical split, not the situation on the map.
- **Why:** The AI weights were written as a historical script, with the non-historical path added as a small bonus. The ownership and claim data they could use (see 11-4) is not used.
- **Fix:** Base AI weights on what each power already holds and can reach (owned states in the region, access, colonial power left, navy) and keep history as a small bonus. Keep the historical bonus as a flag, not as a list of tags.
- **What was checked:** The ai_will_do table at decisions lines 129-200 was not read in full; the factor-3 owner bonus at line 474 was confirmed. Whether the historical table gives the bonuses described was not checked.
- **Where:** `toi/common/decisions/eoanb_AFR_victorian_decisions.txt:129-200`, `toi/common/decisions/eoanb_AFR_victorian_decisions.txt:740-770`, `toi/common/decisions/eoanb_AFR_victorian_decisions.txt:465-520`

### 11-14 · The overlord back-down option calls release_puppet on FROM.FROM, which may point at nothing

**Medium** · `unguarded-assumption` · needs a test

- **Scenario:** A colonial power in a subject's colonial state (EDC_afr.20) declares puppet_wargoal war on the subject (FROM) and sends EDC_afr.21 to the overlord. The overlord's 'back down' option runs white_peace = FROM and then release_puppet = FROM.FROM. The scope of FROM.FROM depends on which event passes FROM, and it may be a country that is not the subject, or none. If it is none, the puppet is not released and the subject stays in the overlord's hands while the intervener is at peace with the overlord. The 'no' option leaves the war going with no end condition.
- **Why:** The release targets a second-level FROM that the event does not set up. The 'no' option has no exit at all.
- **Fix:** Name the subject explicitly (for example, save it as a global event target when EDC_afr.20 fires) and release that target. Give the 'no' option a timeout that calls white_peace on the intervener after a set time.
- **What was checked:** The scope of FROM.FROM in _RCE_edc_african_foreign_relations.txt 1694-1695 was not traced through EDC_afr.20 and .21.
- **Where:** `toi/events/_RCE_edc_african_foreign_relations.txt:1646-1672`, `toi/events/_RCE_edc_african_foreign_relations.txt:1679-1700`, `toi/events/_RCE_edc_african_foreign_relations.txt:1694-1695`

### 11-16 · Colonisation progress builds up on states, but only a Spanish mission ever completes it, and the transfer target is a number

**Medium** · `unguarded-assumption` · needs a test

- **Scenario:** UCT_add_colonization_progress_01..100 (about 22 callers, including on_startup seeds and events) add to the state's UCT_territory_management_colonization_progress_var and clamp it to 0-100. The only code that completes a state at 100 is the Spanish territory mission (SPR), which calls transfer_state_to = UCT_territory_management_claimed_by_var. That variable is set to PREV.id (a number, not a country scope) by UCT_add_state_claim_to_THIS_for_PREV. So for any other power, progress reaches 100 with no effect, and for Spain the transfer may do nothing. The mission's own 165-day timeout also runs for every owned state, not just the claimed ones.
- **Why:** Progress is tracked per state but completion and ownership are handled in one mission, with a value (id) where a scope is needed.
- **Fix:** Give completion to one shared routine that every colonial power can use, that takes the claimant as a scope (store with set_variable value = PREV, then use var:), and that is gated on the claim. Test a non-Spanish claim reaching 100.
- **What was checked:** UCT_add_colonization_progress callers (2 found by grep for _01) and the claimed_by value were not fully traced.
- **Where:** `toi/common/scripted_effects/0_eoanb_colonialisation_effects.txt:2-18`, `toi/common/scripted_effects/0_eoanb_colonialisation_effects.txt:152-208`, `toi/common/decisions/eoanb_SPR_decisions.txt:3950-3960`, `toi/common/on_actions/_RCE_afr_on_actions.txt:292-300`, `toi/events/eoanbr_uct_events.txt:273`

### 11-9 · If Belgium wins Kongo, the claims go to ZAI but Belgium does not get the states

**Medium** · `unguarded-assumption` · needs a test

- **Scenario:** afr_annex_kongo, when ROOT is BEL: ZAI gets cosmetic tag ZAI_CFS, the tribal states in Kongo are transferred to ZAI (not to BEL), and they get a core for ZAI. When the winner is anyone else, the decision calls annex_country on ZAI, so the winner absorbs ZAI. For Belgium, the Congo is now a state of ZAI, and whether Belgium controls it depends on 11-8. The decision also assumes ZAI exists (transfer_state = PREV needs ZAI as scope).
- **Why:** The Belgian branch treats ZAI as an independent cosmetic holder, while edc_congo.3 (which would make it a Belgian dominion) cannot fire. The result is that the Congo may be owned by a country that Belgium does not control.
- **Fix:** Decide who owns the Congo after a Belgian win: Belgium directly, or ZAI as a dominion of Belgium through set_autonomy. Then apply the same transfer in afr_annex_kongo and edc_congo.3 and guard both with has_country_flag or exists checks.
- **What was checked:** afr_annex_kongo (decisions 2688-2740) and edc_congo.3 were not traced through each branch. Depends on whether ZAI exists when Belgium annexes; see 11-8.
- **Where:** `toi/common/decisions/eoanb_AFR_victorian_decisions.txt:2688-2740`, `toi/common/decisions/eoanb_AFR_victorian_decisions.txt:2699-2727`, `toi/common/decisions/eoanb_AFR_victorian_decisions.txt:2728`

### 11-15 · The colony-state system (set_colony, monthly_colonization) is never called, so its completion effect is dead too

**Low** · `dead-trigger` · confirmed

- **Scenario:** monthly_colonization, set_colony, and complete_colony are defined in eoanbr_colonization_effects.txt. Nothing calls them. complete_colony loops over colony_countries_array with value = failed_colonizers but reads failed_colonizer and successful_colonizer in the body, so even if it were called the win check would compare against an unset variable and the state would not transfer. Only the parliament on_monthly calls eoanbr_frontier_monthly, which is a separate system.
- **Why:** The colony arrays (global.colony_states_array) were replaced by per-state UCT_territory_management_* variables (finding 11-16) and the old effects were left in place.
- **Fix:** Delete the dead colony effects after checking they are not in the saves' scope, and keep only the live progress path. If the system is wanted, fix the loop variable name first.
- **Where:** `toi/common/scripted_effects/eoanbr_colonization_effects.txt:1-10`, `toi/common/scripted_effects/eoanbr_colonization_effects.txt:11-63`, `toi/common/scripted_effects/eoanbr_colonization_effects.txt:106-130`, `toi/common/on_actions/_eoanbsys_parliament_on_actions.txt:14-20`

### 11-17 · The Ethiopia-Egypt joint war against the Ottomans is an event with no caller

**Low** · `dead-trigger` · confirmed

- **Scenario:** ETH_EGY_joint_war_against_ottoman.1 is defined in eoanbr_ethiopia_events.txt. Nothing fires it. The focus ETH_offer_joint_war_to_EGY has its completion_reward event call commented out (the same focus fires ETH_ALZ_EGY_alliance.1 on EGY). So the offer does nothing, and the Egyptian war it describes never starts.
- **Why:** The reward was removed or never wired, and the event was left in the file.
- **Fix:** Either wire the joint war into a focus or decision with a real trigger (both countries at war with the Ottomans, or a named Ottoman war), or delete the event and its icon.
- **Where:** `toi/events/eoanbr_ethiopia_events.txt:26-60`, `toi/common/national_focus/eth_vic_ft.txt:2296-2330`

### 11-19 · If region 24 is already taken, the Berlin Conference starts an empty 25th round that waits 60 days on timeouts before cleanup

**Low** · `dead-trigger` · confirmed

- **Scenario:** Region 24 (Chad) is already flagged as taken, so EDC_berlin_con.15 for the 24th region calls itself for region 25. Region 25 has no branch in the region checks, so the round opens voting with no target and no claim, and the voting timeouts (60 days) must run before EDC_berlin_con.16 clears the conference.
- **Why:** afr_ber_check_if_already_colonised has branches only for regions 1-24 (_RCE_afr_region_checks.txt 474-480). .15 has no less-than-24 check, while .16 does (events line 674). So the empty round happens, but the recursion stops at 25.
- **Fix:** Add the less-than-24 check to .15 before it re-fires, and go straight to the cleanup in .16 when the region is past 24.
- **Where:** `toi/events/eoanbr_berlin_conference_events.txt:615-646`, `toi/common/scripted_triggers/_RCE_afr_region_checks.txt:474-480`

### 11-2 · EDC_berlin_con.3 is an unused test stub with its own hard-coded voter list

**Low** · `dead-trigger` · confirmed

- **Scenario:** EDC_berlin_con.3 is is_triggered_only and sets PRS, POR and ENG as voters and PRS as host. Its only caller in the whole mod is a commented-out debug decision (_debug_decisions.txt line 114). Nothing fires it, so it does nothing. Its comment says 'until i finish'.
- **Why:** The live host paths (.5 and .7) repeat the same tag list, so the stub is dead code that looks like the real start.
- **Fix:** Delete EDC_berlin_con.3 and its debug comment, or keep it as an explicit debug event and say so in the header. Fold the tag list into the routine suggested in 11-1.
- **Where:** `toi/events/eoanbr_berlin_conference_events.txt:85-122`, `toi/events/eoanbr_berlin_conference_events.txt:108-116`, `toi/common/decisions/_debug_decisions.txt:105-118`

### 11-5 · 23 of the 24 annex decisions guard on a global Colonised flag that nothing sets

**Low** · `cleanup` · confirmed

- **Scenario:** afr_annex_senegal sets global flag BC_Senegal_Colonised when it resolves. The other 23 decisions (Manuritania through Chad) check NOT = has_global_flag BC_<region>_Colonised, but no effect ever sets those flags. Each decision is protected only by fire_only_once and by its BC_Granted flag on the winner. If a second country ever gets the same BC_Granted flag (for example through a claim, or through the Zanzibar and Kenya tribal decisions), that country can annex the same region again.
- **Why:** Only one decision sets its guard. The rest copied the template without the matching set_global_flag.
- **Fix:** Add set_global_flag = BC_<region>_Colonised to each remove_effect, or drop the global guards and rely on the country flag. Clear BC_Granted_* flags when the annex resolves.
- **Where:** `toi/common/decisions/eoanb_AFR_victorian_decisions.txt:1114-1126`, `toi/common/decisions/eoanb_AFR_victorian_decisions.txt:1277`, `toi/common/decisions/eoanb_AFR_victorian_decisions.txt:2688-2695`, `toi/common/decisions/eoanb_AFR_victorian_decisions.txt:4508`

### 11-18 · EGY can take Gedaref through an event that gives states to hard-coded tags before the peace is final

**Low** · `unguarded-assumption` · needs a test

- **Scenario:** EDC_afr.40 fires once for EGY when it is at war with ETH, ETH's surrender_progress is above 0.20 and EGY's below 0.10. Option a calls white_peace on ETH, then set_state_owner 817 for EGY and set_state_owner 815 for MED. The owner changes are not conditional on the states being held at the time of peace, and they hand state 815 to MED (Medri Bahri, a fixed tag that is defined but may be formed or lost in other paths) without checking it exists or is still at war.
- **Why:** The effect assumes the war was won and the tags stay in place. The peace comes first, then the states are moved.
- **Fix:** Move the owner changes into the peace's own terms, or guard them on owner = ETH and on MED existing. Consider making the event a decision for the winner instead.
- **What was checked:** EDC_afr.40 fires by itself (xref); its trigger and the set_state_owner calls were not traced in full.
- **Where:** `toi/events/_RCE_edc_african_foreign_relations.txt:2854-2895`, `toi/events/_RCE_edc_african_foreign_relations.txt:2868-2880`

### Works well here

- **The landlocked access rules are a good, reusable region check:** This is the one place where the Berlin logic already encodes geography. It is the right base for a contest rule (see the design notes). `toi/common/decisions/eoanb_AFR_victorian_decisions.txt:11-100`
- **Revolt and regional-power peace on capitulation ends wars for all sides:** The exit is on the capitulating country, so it does not depend on a timeout or a tag. *(not double-checked)* `toi/common/on_actions/_RCE_afr_on_actions.txt:1-33`


## South America and Iberia

### 12-9 · The Prussian-candidate branch dead-ends if Prussia is not the tag PRS

**High** · `dead-trigger` · needs a test

- **Scenario:** After Luis, Ferdinand and Tommaso are refused, spain.52 offers 'Perhaps a Prussian?'. Its only effective option runs PRS = { country_event = fraprswar.1 }. If Prussia has become GER (a German unification) or was never PRS, that line does nothing. spain.52 sets no flag and does not call spain.53, 54 or 55, so the candidate search ends with no king and no next event. The alternate option ('he agrees') has ai_chance 0 and only sets the Baldomero flag.
- **Why:** The Spanish chain assumes the Prussian tag exists and is still Prussia. The Franco-Prussian entry (fraprswar.1) has its trigger commented out and is fire_only_once. Nothing picks up a stalled search.
- **Fix:** Use a German-successor test (PRS or GER, per the tag-dependency rule) when choosing the Prussian candidate, and if no Prussian candidate can be found, fall through to spain.54 with Montpensier or Baldomero. Add a timed fallback so the search always reaches spain.55.
- **What was checked:** The spain.52 options and the fraprswar.1 trigger were not reopened.
- **Where:** `toi/events/eoanbr_spain_events.txt:3879-3895`, `toi/events/eoanbr_franco_prussian_war_events.txt:4-33`, `toi/events/eoanbr_spain_events.txt:3957-4000`

### 12-1 · The 1875 Paraguay timeout makes peace only between Brazil and Paraguay; allies who joined stay at war

**Medium** · `forever-war` · confirmed

- **Scenario:** Brazil takes the direct-intervention route against Uruguay, then par.6 has Paraguay declare war on Brazil and Uruguay Colorado, and add Uruguay (URG) to the war against Brazil. If no side reaches surrender_progress 0.9 (Paraguay) or the Brazilian win condition, the mission times out every 1000 days. After 1 Jan 1875 the timeout runs white_peace = BRA and white_peace = PAR only. URG, URC, Argentina, Bolivia, NOM and ETR, who were added to the war, are not released by that, so their wars with Brazil continue.
- **Why:** timeout_effect ends only the BRA-PAR pair. The white_peace calls in the other complete branches do handle allies one by one (URC, ARG, BOL), but the timeout branch does not. Nothing else in the file clears those wars.
- **Fix:** In the date > 1875.1.1 branch, loop every_country that has_war_with BRA or PAR and is a faction member of either side (or was joined by par.6 / par.18) and white_peace it with the other side. Alternatively, reuse the complete_effect ally clean-up blocks. Also covers the Uruguayan allies (URG, URC), which have no separate exit; the former 12-23 is merged here.
- **Where:** `toi/common/decisions/eoanb_PAR_decisions.txt:808-832`, `toi/events/eoanbr_paraguay_events.txt:239-306`

### 12-13 · The Spanish withdrawal clears the wrong global flag, leaving SPR_mexican_intervention_global_flag set

**Medium** · `cleanup` · confirmed

- **Scenario:** Spain cancels the invasion (SPR_mexican_expedition.25.a). The hidden effect at the end of the option clears SPR_mexican_intervention_flag as a global flag, which is the wrong name. The real flag, SPR_mexican_intervention_global_flag, is cleared only in the decision file's complete and timeout paths, never in the events. After a cancel by everyone, the global flag stays set. Spain's focus at spr_vic_ft.txt:1708 and 1737 is still available because of it.
- **Why:** The name in the events and the timeout branch (eoanb_expedition_mexican.txt:314 and 369) does not match the name set when the expedition starts. The cancel path has no matching clear.
- **Fix:** Clear SPR_mexican_intervention_global_flag (not SPR_mexican_intervention_flag) in eoanbr_mexican_expedition_events.txt 25.a and in the timeout branches at eoanb_expedition_mexican.txt:314 and 369. Check that no other flag is cleared by mistake when FRA or ENG still holds the mission.
- **Where:** `toi/events/eoanbr_mexican_expedition_events.txt:4131-4362`, `toi/common/decisions/eoanb_expedition_mexican.txt:302`, `toi/common/decisions/eoanb_expedition_mexican.txt:314`, `toi/common/decisions/eoanb_expedition_mexican.txt:369`, `toi/common/national_focus/spr_vic_ft.txt:1708`, `toi/common/national_focus/spr_vic_ft.txt:1737`

### 12-19 · The slave-trade focuses depend on the American slavery idea, not on Brazil's own state

**Medium** · `tag-dependency` · confirmed

- **Scenario:** BRA_start_interprovincial_slave_trade and related focuses check has_idea = usa_slavery_law (brazil.txt:67) in their availability. Brazil's slavery path therefore reads a US law idea. If the US abolishes slavery or the idea never appears on Brazil, the Brazilian focus chain for the slave trade is unavailable, and abolition has no Brazilian trigger in these focuses.
- **Why:** The availability reads the wrong country's law. Brazil's own abolition or slavery state is not part of the test. I did not find a Brazilian slavery idea in the focus files.
- **Fix:** Replace the usa_slavery_law check with a Brazilian law or idea (or the slave-share state variable), and add an abolition branch that works when the Brazilian state is not slave-based.
- **Where:** `toi/common/national_focus/brazil.txt:44-95`, `toi/common/national_focus/brazil.txt:307-320`

### 12-2 · Paraguayan_War country flag stays on Brazil and Paraguay after a timeout peace

**Medium** · `cleanup` · confirmed

- **Scenario:** The 1875 timeout ends the war with white peace, but never clears Paraguayan_War on BRA, PAR, ARG, URC, URG or NOM. BRA_the_paraguayan_war (brazil.txt:3841) stays available. PAR_Paraguayan_War_decision requires NOT has_country_flag = Paraguayan_War on PAR, so it never re-arms, and the Paraguay war cannot start again.
- **Why:** The clear of Paraguayan_War sits only in the complete_effect of the peace mission. timeout_effect does not clear it, and the commented-out clears in par.15/par.16 were never restored.
- **Fix:** Clear Paraguayan_War on every country that had it in the timeout branch, next to the white_peace calls. Decide whether a second war should be possible, and if so, use a flag tied to the war's start date.
- **Where:** `toi/common/decisions/eoanb_PAR_decisions.txt:808-832`, `toi/common/national_focus/brazil.txt:3838-3850`, `toi/common/decisions/eoanb_south_american_wars_decisions.txt:213`

### 12-6 · The Paraguayan AI peace file is entirely commented out

**Medium** · `ai-rail` · confirmed

- **Scenario:** A Paraguayan war with an AI on either side has no AI peace path beyond the mission's own peace conditions. The AI only takes peace from the mission (surrender > 0.9, or the PAR-victory condition) and the 1875 timeout. Its take_states weight of 10000 never applies.
- **Why:** Every line of the file is commented out, so the AI peace option is not loaded. The mission is the only exit, which is why item 12-1 matters.
- **Fix:** Either restore a live version with a guard on has_country_flag Paraguayan_War and a pre-1875 weight, or delete the file and say in the docs that the mission is the only exit. Add an AI peace condition for 1875 onward so the AI does not depend on the timeout.
- **Where:** `toi/common/ai_peace/eoanbr_paraguayan_war_peace.txt:1-36`

### 12-8 · The 1868 Spanish revolution fires on a fixed date with no trigger

**Medium** · `date-window` · confirmed

- **Scenario:** On the 1868 yearly tick the KDE effect schedules spain.39 at 18 Sep 1868 (260 days). spain.39 has no trigger. It chains to spain.40 (10 days, Alcolea) and then spain.37 (10 days, Revolution victory). spain.37 sets the republic, the democratic focus tree, Serrano and Pi y Margall, and the revolution ideas, whatever Spain's government is at that moment. A player who has already moved Spain to a republic or a different path still gets the 1868 revolution on the same date.
- **Why:** The revolution is a calendar event, not a consequence of the state of Spain. There is no check of ruling party, stability, the monarch or whether the revolution focus was already taken.
- **Fix:** Gate spain.39 with a trigger on Spain's government (still monarchist and the queen's regime in place) and on stability or unrest, and add a default when it is not met (for example, the pronouncement fails and spain.39 is rescheduled for later). Keep the date as the earliest point, not the only one.
- **Where:** `toi/common/scripted_effects/__eoanbr_KDE_effects.txt:993`, `toi/events/eoanbr_spain_events.txt:3404-3426`, `toi/events/eoanbr_spain_events.txt:3301-3318`

### 12-12 · The Leopold candidacy trigger is commented out, so it can fire at any date

**Medium** · `date-window` · needs a test

- **Scenario:** fraprswar.1 is the event that starts the Leopold candidacy and the French reaction. Its trigger (TAG = PRS, the 1870.4.10 date, the 7-weeks-war flags) is commented out. So the candidacy can start in 1868 or 1869, before the Franco-Prussian background. fraprswar.2 then sends France into a reaction and a war with Prussia can start early.
- **Why:** The old trigger that tied the event to the history of Prussia was removed, and nothing replaced it. fire_only_once stops a repeat, but not an early start.
- **Fix:** Put back a date or cause gate (Prussia has won its wars, or Hohenzollern is candidate), or document that the early start is wanted. Tie France's reaction to its own state (its government and army), not to Prussia's history alone.
- **What was checked:** fraprswar.1 header read (events 4-12): no trigger in the first lines; the rest of the trigger block was not checked.
- **Where:** `toi/events/eoanbr_franco_prussian_war_events.txt:4-33`, `toi/events/eoanbr_franco_prussian_war_events.txt:72-118`

### 12-15 · Paraguay's release from Brazilian occupation runs once, on 31 Jan 1876

**Medium** · `date-window` · needs a test

- **Scenario:** Brazil's occupation of Paraguay (PAR_brazil_occupation, set when the mission completes with a Brazilian win) is released only by par.17, which the KDE schedule fires once on 1876.1.31. par.17 has fire_only_once and the trigger tag = BRA. If Brazil wins the war after January 1876, or makes Paraguay a puppet later, par.17 is never fired again and Paraguay stays Brazil's puppet with the occupation idea.
- **Why:** The release is tied to the calendar date and not to the puppet state. The commented-out 'date > 1876.1.1' line in par.17 is the only other check.
- **Fix:** Schedule the release from the state: when Paraguay is a puppet of Brazil with PAR_brazil_occupation and the date is at least 1876, fire par.17 once (or use a yearly check). Remove the fire_only_once limit or reset it when the puppet is set.
- **What was checked:** par.17 is fired once from the KDE effect (xref, __eoanbr_KDE_effects.txt:1252); the 1876.1.31 date and tag = BRA trigger were not checked.
- **Where:** `toi/common/scripted_effects/__eoanbr_KDE_effects.txt:1252`, `toi/events/eoanbr_paraguay_events.txt:1090-1151`, `toi/common/decisions/eoanb_PAR_decisions.txt:131`

### 12-18 · No republican path: the only republic content is a flavour event

**Medium** · `politics-assumption` · needs a test

- **Scenario:** A Brazil that stops being a monarchy has no outcome: brazil.61 (scheduled on 29 Dec 1870) only adds political power and popularity for centrism and traditional conservatism. The Pedro II path runs through brazil.23, which is only reached by the focus BRA_question_our_parliamentary_system (date > 1858.9.22). If Brazil is a republic, the focus is not reachable, and the emperor's retirement cannot happen.
- **Why:** The Brazilian imperial sequence assumes the emperor is on the throne. There is no alternative for a republican or a different government form, and the republic flavour (brazil.61) changes no state.
- **Fix:** Add republican outcomes that are reached by government form (for example, set the imperial ideas off and move Pedro II's leader role on a regime change), and let brazil.61 call the same effects. Check with Strat that the monarch-to-republic transition should be the default and not only the historical path.
- **What was checked:** Brazil's republic path was not traced (brazil.61 and focus lines 2495-2508 not reopened).
- **Where:** `toi/events/eoanbr_brazil_events.txt:2326-2360`, `toi/common/scripted_effects/__eoanbr_KDE_effects.txt:1077`, `toi/common/national_focus/brazil.txt:2495-2508`, `toi/events/eoanbr_brazil_events.txt:521-560`

### 12-5 · Paraguay's war start waits on Uruguay's surrender progress, a chain of unguarded tags

**Medium** · `dead-trigger` · needs a test

- **Scenario:** PAR_Paraguayan_War_decision (and par.6 and par.18) need URG surrender_progress > 0.2 and PAR to be at peace with has_war = no. If Uruguay is never at war, or is at war with someone other than Brazil, the decision never re-arms beyond its 100-day cycle and the war never starts. The mission cancels only when URG has_war = no, so it keeps waiting while URG is at peace.
- **Why:** The start depends on a single tag (URG) surrendering. Whether URG (or the Uruguay Colorado successor, URC) takes the role is not tested. par.6 only checks URG, and par.18 also checks URG.
- **Fix:** Use a country-independent test: Brazil at war with a Plata-region country (has_war_with plus a list of tags, or the state owner of 1064/301/1072). Add a fallback so Paraguay can start the war when Brazil's intervention is complete and Uruguay's surrender is reached by some other route.
- **What was checked:** The URG surrender-progress gate (decisions 180-245, events 255) was not traced to the Uruguayan successor tags.
- **Where:** `toi/common/decisions/eoanb_south_american_wars_decisions.txt:180-245`, `toi/events/eoanbr_paraguay_events.txt:255`, `toi/events/eoanbr_paraguay_events.txt:1165-1170`

### 12-16 · The rebel-side idea swap in arg.4 is unreachable, so Argentina keeps the calm idea

**Low** · `dead-trigger` · confirmed

- **Scenario:** On 30 Jul 1861 the KDE schedules arg.4 on BUE. The event's own trigger is tag = BUE, so the second option (tag = ARG, swap to ARG_civil_war_war) can never run. The hidden call ARG = { country_event = arg.4 } fails the same trigger. Argentina keeps ARG_civil_war_calm from its history file, so its war modifiers (generate_wargoal_tension 0.1 rather than 0.2, war support and stability) stay at the calm level for the whole war.
- **Why:** The event is written for one scope but is also called in the other scope. Only BUE gets the war idea.
- **Fix:** Drop the tag = BUE from the event-level trigger and keep the per-option tag checks, or make the ARG call a separate event. Swap calm for war on ARG when the war starts.
- **Where:** `toi/events/eoanbr_argentina_events.txt:184-232`, `toi/common/scripted_effects/__eoanbr_KDE_effects.txt:328`, `toi/history/countries/ARG - Argentina.txt:139`

### 12-4 · Paraguay_Wins_War and Paraguay_Loses_War are global and never cleared

**Low** · `cleanup` · confirmed

- **Scenario:** After one Paraguayan War, Paraguay_Loses_War (or Wins) stays set for the rest of the game. BRA_victorious_empire and BRA_destroyed_and_defeated (brazil.txt:4206, 4238) are gated on it, and the achievement in EoaNBR_achievements.txt:177 reads it. A later war would not reset them.
- **Why:** Global flags are set in the mission complete branches and nowhere cleared. This is fine for a single war, but it makes the state permanent.
- **Fix:** Acceptable for a one-off history. If a second Paraguayan war is possible, scope the flags by date or clear them when the next war starts.
- **Where:** `toi/common/decisions/eoanb_PAR_decisions.txt:251`, `toi/common/decisions/eoanb_PAR_decisions.txt:491`, `toi/common/decisions/eoanb_PAR_decisions.txt:595`, `toi/common/national_focus/brazil.txt:4206-4245`

### 12-10 · Amadeo is blocked only while Napoleon III rules France, and Montpensier is the only fallback

**Low** · `ai-rail` · needs a test

- **Scenario:** spain.54 offers Amadeo I only if France is not ruled by FRA_napoleon_iii, and Amadeo carries ai_chance 100. Otherwise the only option is Montpensier, with ai_chance 1. In a game where Napoleon III rules France, the search ends on Montpensier with no other candidate, and the Prussian and Portuguese candidates have already been refused by then.
- **Why:** The trigger is inside an option, so the event runs but the option is hidden. The Amadeo option carries the ai_chance 100 but the only other option is 1, so a player who is not Spain gets Montpensier by default.
- **Fix:** Make the Montpensier fallback conditional on Amadeo being unavailable, and give Amadeo a neutral weight when it is available. Decide with Strat whether Napoleon III should block Amadeo at all, or whether the block should just make Amadeo less likely.
- **What was checked:** spain.54 options and ai_chance were not reopened.
- **Where:** `toi/events/eoanbr_spain_events.txt:3917-3955`, `toi/events/eoanbr_spain_events.txt:3957-3975`

### 12-11 · Ferdinand and Luis options split on a hard date (1869.1.1)

**Low** · `date-window` · needs a test

- **Scenario:** spain.46 offers Luis I only before 1869, and Ferdinand IV only after 1869. If the search starts in 1868 and runs into 1869, the player sees a different set of candidates from the one they started with. If the chain is paused (spain.53 waits 90 days), the set can change between the choices.
- **Why:** The option triggers use a date, not the state of the search. A date gate is a valid historical hook but makes the choices depend on timing.
- **Fix:** Gate the candidates on which were already refused (flags such as SPR_luis_refused) rather than on the calendar, and keep the date only as a default.
- **What was checked:** spain.46 date triggers were not reopened.
- **Where:** `toi/events/eoanbr_spain_events.txt:3670-3710`

### 12-20 · The Third Carlist War's flag clear is written for one winner, and the comment says the other

**Low** · `cleanup` · needs a test

- **Scenario:** spain.66 starts the Third Carlist War as a civil war from BAS. SPR_third_carlist_war is cleared in on_civil_war_end only in the branch with TAG = BAS and FROM = SPR (the comment says 'spain wins, carlists annexed'). If the Carlists win, the flag may not be cleared on the Spanish side, and SPR_carlistwar_2 stays on.
- **Why:** On_civil_war_end the ROOT is the winner. The branch is labelled for the other outcome, so whether the flag is cleared on the Carlist win depends on the other branch, which I did not fully trace.
- **Fix:** Read the whole on_civil_war_end block for both winners and make sure SPR_third_carlist_war and SPR_carlistwar_2 are cleared for both. Fix the comment.
- **What was checked:** The on_civil_war_end branches at 00_on_actions.txt 640-665 were not fully read.
- **Where:** `toi/common/on_actions/00_on_actions.txt:640-665`, `toi/events/eoanbr_spain_events.txt:4315-4360`

### 12-3 · par.15 and par.16 are empty shells: all their effects are commented out

**Low** · `cleanup` · needs a test

- **Scenario:** When the peace mission completes, par.15 runs and only sends par_news.3. par.16 does the same for a Paraguayan win. The flags Paraguay_Wins_War and Paraguay_Loses_War are only set in the mission (eoanb_PAR_decisions.txt:251, 491, 595) and used by brazil.txt:4206 and 4238 and an achievement. The old annexation and transfer logic is gone from the events, so the only real effects are in the mission.
- **Why:** Two versions of the outcome exist. The live one is in the mission's complete_effect. The events still appear in on_actions (00_on_actions.txt:712-737), where they run when Paraguay has the flag, so a second pass could double the news and nothing else.
- **Fix:** Either delete par.15 and par.16 and their on_actions hooks, or move the outcome effects back into the events and have the mission call them. Do not keep both.
- **What was checked:** par.15 is called from the complete branch and on_actions line 716; its option a is partly commented (events 902). Whether every effect is commented out was not checked to the end of each event.
- **Where:** `toi/events/eoanbr_paraguay_events.txt:887-1087`, `toi/common/on_actions/00_on_actions.txt:712-737`, `toi/common/national_focus/brazil.txt:4206-4245`

### Works well here

- **Paraguayan war mission re-arms itself and has a 1875 hard stop:** timeout_effect reactivates before 1875 and forces white peace after it, and the PAR_Paraguayan_War_decision uses days_mission_timeout = 100 with fire_only_once = no and cancel_trigger when URG has_war = no. `toi/common/decisions/eoanb_PAR_decisions.txt:808-832`
- **Spain's cancel has a 45-day re-enable and the invasion has a 360-day timeout: both are exits:** The cancel and timeout branches exist for each of the three powers, and the handover to France and Britain keeps the expedition from being stuck on one player. *(not double-checked)* `toi/common/decisions/eoanb_expedition_mexican.txt:37-72`
- **Argentine civil war outcome is handled by on_annex with the right ROOT and FROM:** The on_annex scope matches the vanilla rule (ROOT is the winner, FROM is annexed, per the game's own on_actions comments). The guards use the same flags in both hooks. *(not double-checked)* `toi/common/on_actions/south_america_on_actions.txt:1-59`
- **The Cuban war events are gated on a balance-of-power range, not on dates:** The Cuban war is a power balance with two ranges, so the outcome can go either way. The death events are keyed to the same balance. *(not double-checked)* `toi/events/eoanbr_cuban_events.txt:5-35`
- **Dominican annexation is guarded on DOM existing before the state moves:** The annexation is checked against the country's existence and the flag clean-up is in on_actions. I did not find a case where the same annexation runs twice. *(not double-checked)* `toi/events/eoanbr_dominican_republic_events.txt:2220-2246`


## Focus trees

### 13-2 · generic_vic_ft has no successor: the tree ends at Victorian Warfare with nothing after it

**High** · `soft-lock` · confirmed

- **Scenario:** A minor or released country on generic_vic_ft completes the last live focus generic_focus_vic_victorian_warfare (about 126 live focuses). The tree is empty from then on. Generic decisions gated on has_focus_tree = generic_vic_ft still show, but no new focus or machine-age tree appears. The commented-out block of 49 focuses, including the load_focus_tree = generic_mac_ft at line 5848, is not active.
- **Why:** The only live focus after which nothing loads is the last one listed. The later machine-age content is commented out. No date gate on the generic tree forces a change either.
- **Fix:** Restore a machine-age handoff: a completion_reward on the last focus that loads generic_mac_ft (or a successor), with keep_completed = yes, and a fallback for countries that cannot reach it. Or, if the design ends the era, say so in the tree header and add a national-focus-free fallback (decisions only).
- **Where:** `toi/common/national_focus/generic_vic_ft.txt:4743-4777`, `toi/common/national_focus/generic_vic_ft.txt:5848`, `toi/common/national_focus/generic_vic_ft.txt:4780-6147`

### 13-1 · Most minor countries that own states in 1857 (269 of 332) get the generic Victorian focus tree, which has no tag-specific content

**Medium** · `soft-lock` · confirmed

- **Scenario:** A country that owns states in 1857 but has no tree with a matching tag factor, such as Belgium, the Netherlands, Peru or a released tag, starts on generic_vic_ft. Its focuses are the 126 generic ones, and the tree then ends (13-2).
- **Why:** generic_vic_ft has factor = 1 and default = yes. A tag tree needs add 10 or more to beat it, so trees with add = 0 (Belgium, Netherlands) never win. The generic tree is the fallback for most of the map; that is not a defect in itself.
- **Fix:** List the intended fallback per tag group in one place (a tag list in the generic file header or a small generator), and make the national tree for each playable tag explicit. Decide whether the generic tree should be the fallback for tribal, colonial and released tags or only for them.
- **Where:** `toi/common/national_focus/generic_vic_ft.txt:3-9`, `toi/common/national_focus/belgium.txt:3-6`, `toi/common/national_focus/HOL_focus_tree.txt:3-7`

### 13-10 · Event britain.116 moves England to generic_vic_ft without keep_completed, dropping its britain_focus progress

**Medium** · `soft-lock` · confirmed

- **Scenario:** England completes a decision that fires britain.116 (eoanb_ENG_decisions.txt:1148). The option moves England to generic_vic_ft and drops its progress on the 259-focus britain_focus tree. The generic tree then ends after 126 focuses (13-2).
- **Why:** The event option calls load_focus_tree = generic_vic_ft inside ENG = { }, without keep_completed, and the event is shared by two callers.
- **Fix:** Add keep_completed = yes to the load, or route England to a successor tree that keeps the finished focuses.
- **Where:** `toi/events/eoanbr_britain_events.txt:3475`, `toi/common/decisions/eoanb_ENG_decisions.txt:1148`

### 13-11 · Tokugawa (TSH) machine-era handoff goes to generic_vic_ft, so jap_mac_shogunate_ft never loads

**Medium** · `soft-lock` · confirmed

- **Scenario:** TSH finishes the Victorian shogunate tree and gets JAP_machine_era_ft. The reward loads generic_vic_ft with keep_completed (a commented line shows japan_mac_ft was the plan). TSH then has the generic tree, which ends (13-2). jap_mac_shogunate_ft, which needs that flag with add = 101, is never loaded.
- **Why:** The explicit load replaces the tree, so the factor-based machine tree does not matter. keep_completed keeps almost nothing because the two trees share no focus ids.
- **Fix:** Load jap_mac_shogunate_ft (keep_completed = yes) in place of generic_vic_ft, or delete the unused tree.
- **Where:** `toi/common/national_focus/jap_vic_shogunate.txt:1390-1400`, `toi/common/national_focus/jap_mac_shogunate_ft.txt:1-12`

### 13-14 · Prussia has three national focus trees at the same tag score of 10, so the mod does not decide which one loads

**Medium** · `tag-dependency` · confirmed

- **Scenario:** PRS has four trees with factor 10 (prussia_focus, prussia_revolution, prussia_revolution_bismarck_ft, prussia_socialism_ft), and the first two are also loaded by events. CSA has csa_mac (9 plus 2 plus 2) and csa (10), and GRE has three. Which tree starts depends on the engine's tie-break, which is not visible in the mod.
- **Why:** Equal factors are not resolved by any script, so the start tree may be whichever the engine lists first.
- **Fix:** Give each tag one factor-positive tree and load the others explicitly. Test the PRS and CSA start trees in game before the next balance pass.
- **Where:** `toi/common/national_focus/prussia.txt:3-9`, `toi/common/national_focus/prussia_revolution.txt:3-9`, `toi/common/national_focus/prussia_revolution_bismarck_ft.txt:3-9`

### 13-15 · Only 6 of 143 load_focus_tree calls keep completed focuses, so most tree changes wipe a country's finished progress

**Medium** · `soft-lock` · confirmed

- **Scenario:** A country switches tree by an event, and its finished focuses on the old tree vanish from the new one. The player cannot see or reuse that progress.
- **Why:** load_focus_tree without keep_completed starts the tree from zero. The same tree name reloaded through an event looks like a reset.
- **Fix:** Make keep_completed the default in a wrapper (a scripted effect used by all loads), and check whether repeated loads of the same tree should be a no-op.
- **Where:** `toi/events/eoanbr_qing_events.txt:891-2647`, `toi/common/national_focus/nic_vic_walker_ft.txt:182`, `toi/common/national_focus/oma_vic_ft.txt:483-485`

### 13-3 · Canada's machine-age tree generic_mac_ft is a one-focus stub, so Canada runs out of focuses after one more completion

**Medium** · `soft-lock` · confirmed

- **Scenario:** Canada completes one of the two finishing focuses that call load_focus_tree = generic_mac_ft (can_vic_ft.txt:6305 or :6328). It moves to a tree with one focus, generic_mac_starting_focus (+70 political power), and nothing after it.
- **Why:** The tree's country block uses base = 0, not factor, and gives add = 99 only to countries with the institution_mechanization idea. No tag reaches it at start. The only route is the two load_focus_tree calls in Canada's tree. The link to the rest of the machine-age tree is commented out at generic_vic_ft.txt:5848.
- **Fix:** Fill generic_mac_ft with real content, or send Canada to a real successor tree. If base = 0 was meant as factor, correct it.
- **Where:** `toi/common/national_focus/generic_mac_ft.txt:1-17`, `toi/common/national_focus/can_vic_ft.txt:6305`, `toi/common/national_focus/can_vic_ft.txt:6328`

### 13-4 · Dutch focus tree HOL_focus_tree (107 focuses) never loads, so its focuses and the Dutch decisions gated on them are unreachable

**Medium** · `dead-trigger` · confirmed

- **Scenario:** The Netherlands (HOL) owns states in 1857 and starts on generic_vic_ft. HOL_dig_canals and HOL_develop_amsterdam are never completed, so decisions gated on them (eoanb_HOL_decisions.txt:47 and :9) never show.
- **Why:** The country block is factor = 0 with add = 0 for tag HOL, and default = no. Nothing calls load_focus_tree = HOL_focus_tree, and the only completions are inside the same unreached tree.
- **Fix:** Set add = 10 on the HOL modifier (the usual value for a national tree), fix the HOL_idea_rise_steamtrain reference, and then check that the Dutch decisions still have a path if the player never reaches the canal focus.
- **Where:** `toi/common/national_focus/HOL_focus_tree.txt:1-10`, `toi/common/decisions/eoanb_HOL_decisions.txt:9`, `toi/common/decisions/eoanb_HOL_decisions.txt:47`

### 13-5 · Belgian focus tree (147 focuses) never loads, so Belgium plays on the generic Victorian tree

**Medium** · `dead-trigger` · confirmed

- **Scenario:** Belgium (BEL) gets generic_vic_ft. The Belgian tree and its completion rewards never run. Belgian content that does work (events gated on tag = BEL, belgium_election.x) fires through the event file and the KDE effect, not the tree.
- **Why:** belgium.txt has factor = 0 with modifier add = 0 tag = BEL, so the tag is never picked. No load_focus_tree call names belgium.
- **Fix:** Decide whether Belgium should have its own tree. If yes, set add = 10. If not, remove the file or move it to UNUSED_ and say which of its focuses the generic tree should carry.
- **Where:** `toi/common/national_focus/belgium.txt:1-6`, `toi/common/decisions/eoanb_BEL_decisions.txt:1-62`

### 13-7 · Four tags (UCT, LVN, MOD, PRM) get the empty blank focus tree, with no focuses and no fallback to generic

**Medium** · `soft-lock` · confirmed

- **Scenario:** Modena, Parma, Lombardy-Venetia and UCT own states at 1857 and start on blank, which has no focuses. blank's factor (10 to 100) beats generic's 1, so the generic fallback never applies to them.
- **Why:** blank's country block has add 100 for AFR and UCT and add 10 for MOD, PRM, LVN and PAP, with no focus. PAP is overridden by papal_focus, so it is not a case here.
- **Fix:** Give these tags real trees, or a tag-specific factor on generic_vic_ft, so they never fall to an empty tree.
- **Where:** `toi/common/national_focus/_blank_ft.txt:1-28`, `toi/history/countries/MOD - Modena.txt`, `toi/history/countries/PRM - Parma.txt`

### 13-8 · Tribal tags with AF_T ideas get generic_vic_ft; generic_tribal_ft is reached only by BKW

**Medium** · `tag-dependency` · confirmed

- **Scenario:** A tribal nation that has AF_T_small_kingdom, AF_T_organized_tribal_nation or AF_T_unorganized_tribal_nation gets generic_vic_ft at add = 0, so the idea makes no difference to the tree. Tribal nations outside the RCE trees (AF_O_K, africa_tribe, inwards/western kingdoms) fall to the Victorian generic tree, not to generic_tribal_ft. Only BKW (add 100) reaches generic_tribal_ft, which has 4 focus blocks and about 20 shared focuses.
- **Why:** The three AF_T modifiers are add = 0 and so do nothing. generic_tribal_ft carries no tag other than BKW, and no script calls load_focus_tree = generic_tribal_ft.
- **Fix:** Use add = 10 on the AF_T modifiers in generic_vic_ft and decide whether tribal tags should get generic_tribal_ft instead. Check that its shared focuses are reachable from the tree it is loaded in.
- **Where:** `toi/common/national_focus/generic_vic_ft.txt:6-17`, `toi/common/national_focus/generic_tribal_ft.txt:1-12`, `toi/common/national_focus/generic_tribal_ft.txt:126-180`, `toi/common/national_focus/_RCE_africa_unorganized_tribe.txt:1`

### 13-x1 · Three trees tie at score 1 for 268 minor countries (generic, German minor states, Japanese domains); the engine picks one

**Medium** · `tag-dependency` · needs a test

- **Scenario:** A minor country with no matching tag, such as Belgium or Peru, starts in 1857. Generic, the German minor-states tree and the Japanese domains tree all score 1, so whichever the game picks decides that country's focuses.
- **Why:** Each has factor = 1 and add = 10 only for listed tags. For an unlisted tag all three score 1, and the files give no tie rule. scratchpad/tree_coverage.py finds 268 countries in this tie.
- **Fix:** Set factor = 0 on the German and Japanese trees so generic is the only fallback, or give generic a higher factor.
- **What was checked:** Checked the factors, and counted the tie by script. In-game test: start Belgium in 1857 and see which tree's focuses appear.
- **Where:** `toi/common/national_focus/generic_vic_ft.txt:6-7`, `toi/common/national_focus/german_confederation_minor.txt:3-4`, `toi/common/national_focus/jap_vic_domains_shared_ft.txt:3-4`

### 13-12 · Four national trees are loaded by dated 1870 and 1885 history blocks; 1857 campaigns reach them only through events and focuses

**Low** · `date-window` · confirmed

- **Scenario:** A 1857 Piedmont campaign gets italy_SPUnified only when the unification event (eoanbr_italy_unified_events.txt:157) or the italy effect (eoanbr_italy_effects.txt:116) runs. The 1870 bookmark gets the tree at start from the dated block. The same applies to Spain (spain_democratic_sexium_ft, eoanbr_spain_events.txt:3336) and Prussia (germany_united_focus, prussia.txt:5151).
- **Why:** The four dated blocks (1870.5.19, 1870.1.1 and 1885.1.1) call load_focus_tree. They run only when a game starts on or after their date, so they serve the 1870 and 1885 bookmarks. Nothing in the 1857 start loads these trees directly.
- **Fix:** Check in-game that the unification, Spanish and Prussian events fire in a 1857 campaign. If they do not, give those trees a load from a 1857 route.
- **Where:** `toi/history/countries/PIE - Sardinia-Piedmont.txt:352-362`, `toi/history/countries/JAP - Japan.txt:203-212`, `toi/history/countries/SPR - Spain.txt:452-454`, `toi/history/countries/PRS - Prussia.txt:636-638`, `toi/events/eoanbr_italy_unified_events.txt:157`

### 13-16 · 22 decision lines gate on has_focus_tree = generic_vic_ft, so those generic decisions vanish once a country changes tree

**Low** · `tag-dependency` · confirmed

- **Scenario:** A country whose tree is replaced (England via 13-10, Korea and Romania via their decisions) loses these decisions and keeps none of their effects, even though some of the completed focuses are still true.
- **Why:** The gate is a tree name, not the completed focus or a flag.
- **Fix:** Gate each decision on the completed focus alone, or on a flag set by the focus, so a tree swap does not hide them.
- **Where:** `toi/common/decisions/eoanb_generic_ft_decisions.txt:9-812`, `toi/common/decisions/categories/_eoanb_general_decision_categories.txt:135`

### 13-17 · KOR, ROM and USA decision effects load generic_vic_ft without keep_completed, dropping progress on their trees

**Low** · `soft-lock` · confirmed

- **Scenario:** After France takes Korea and makes it a protectorate (KOR_FRA_Protectorate), KOR loses its Korean tree and goes to generic_vic_ft. ROM's complete_effect does the same. USA's returned-from-ash path does too.
- **Why:** The three loads have no keep_completed and generic_vic_ft has no machine-age continuation (13-2).
- **Fix:** Use keep_completed = yes, and check that the generic tree gives these countries a next step.
- **Where:** `toi/common/decisions/eoanb_KOR_decisions.txt:217-221`, `toi/common/decisions/eoanb_ROM_decisions.txt:52-53`, `toi/common/decisions/eoanb_USA_decisions.txt:3747-3749`

### 13-6 · Five Belgian events (belgium_election.9, belgium_event.7, .8, .12 and .15) have no caller, so they never fire

**Low** · `cleanup` · confirmed

- **Scenario:** belgium_election.9, belgium_event.7, belgium_event.8, belgium_event.12 and belgium_event.15 are defined but never fired (only their option names match the id). They never show, so their choices never happen.
- **Why:** A text search of the mod for each id finds only the event's own definition and option names. Probably they were meant to be fired from the Belgian tree, which is dead (13-5).
- **Fix:** Fire them from a live source (a dated or tag-gated event chain, or the Belgian focus tree once 13-5 is fixed) or delete them.
- **Where:** `toi/events/eoanbr_belgium_events.txt:274`, `toi/events/eoanbr_belgium_events.txt:621`, `toi/events/eoanbr_belgium_events.txt:639`, `toi/events/eoanbr_belgium_events.txt:729`, `toi/events/eoanbr_belgium_events.txt:854`

### 13-9 · _bookmark_ft is a 126-focus copy of the generic tree that is only reachable through a debug flag nothing sets

**Low** · `cleanup` · confirmed

- **Scenario:** If someone sets eoanbr_bookmark_debug_ft_view_flag on a country, add = 20 wins over generic_vic_ft and the copy takes over. The flag is set nowhere in the mod, so the copy is inert. Edits to generic_vic_ft that do not reach this copy make the two drift apart.
- **Why:** The file is a full copy of the generic tree with a debug modifier and no country restriction.
- **Fix:** Delete it, or generate it from generic_vic_ft in the same build step so it cannot drift. Note in its header that it is debug only.
- **Where:** `toi/common/national_focus/_bookmark_ft.txt:1-12`, `toi/common/national_focus/generic_vic_ft.txt:1-3`

### 13-13 · usa_manhattan_commune (usa_mac_syndicalist_ft.txt) is never loaded, and its factor needs a flag and government set after start

**Low** · `dead-trigger` · needs a test

- **Scenario:** A US game that sets usa_mhc_won_war and the anarchist or vanguard government would not switch to this tree, because no load_focus_tree names it.
- **Why:** The factor is read at start, or when a tree is loaded, which is the only documented re-read. This tree is never loaded, so it can only win at a start where the flag and government already hold.
- **Fix:** If the Manhattan Commune tree is wanted, load it from the flag-setting event. Otherwise delete it.
- **What was checked:** usa_manhattan_commune (usa_mac_syndicalist_ft.txt:2) has no load_focus_tree call anywhere (xref). Its score needs the flag usa_mhc_won_war and a government group. Whether the engine re-reads tree factors after start is not in the files.
- **Where:** `toi/common/national_focus/usa_mac_syndicalist_ft.txt:1-12`

### Works well here

- **Sweden, Norway, Denmark, Switzerland, Hamburg and Liechtenstein get their own trees through a tag factor of 10:** Each tree has a country block with factor = 0 and add = 10 for its tag, and default = no. Trees with default = no are still scored, so the factor works. `toi/common/national_focus/sweden.txt:1-8`
- **Formed nations keep the real tag's tree: formables set a cosmetic tag only:** No formable loads a tree or changes tag, so no tree is lost when a country forms. `toi/common/decisions/_formable_nations.txt:37-38`
- **election.1 runs for every tag except ASA, USA, CSA and MEX, and its options are guarded by centrism:** The trigger is an exclusion list, so new tags get the generic election by default. `toi/events/eoanbr_generic_elections.txt:4-30`


## Diplomacy systems

### 14-1 · The custom peace deal (offers, take/puppet/liberate lists, cost) is commented out end to end; only unused triggers remain live

**Medium** · `dead-trigger` · confirmed

- **Scenario:** A player at war can never open the custom peace screen, and AI wars never get the weekly peace offer. The war ends only through HOI4's own peace conference, capitulation or the AI's standard peace logic.
- **Why:** Every live file of the system is 0 of 549, 0 of 110, 0 of 239, 0 of 207 lines (0 of 53 for the AI effects), so no code calls execute_peace_deal, reset_peace_deal_proposal or eoanb_offer_peace_deal. The live triggers (eoanb_calculate_province_cost, eoanb_is_marked, eoanb_is_invisible, eoanb_ai_will_accept) have no callers outside the commented code. eoanb_ai_will_offer_peace is 'always = no' with a TODO.
- **Fix:** Decide whether to revive the system (Strat's limited-peace design) or delete the commented blocks. If revived, rebuild the effects first, then the GUI, then the AI offer trigger, which must not stay 'always = no'.
- **Where:** `toi/common/scripted_effects/0_eoanb_peace_deal_effects.txt:1`, `toi/common/scripted_effects/0_eoanbr_ai_peace_deal_effects.txt:1`, `toi/common/on_actions/_eoanbsys_peace_deal_on_actions.txt:1`, `toi/common/scripted_guis/eoanbsys_peace_deal.txt:1`, `toi/common/scripted_diplomatic_actions/eoanbsys_peace_deal_diplo_actions.txt:1`, `toi/common/scripted_triggers/eoanbsys_peace_deal_triggers.txt:16`, `toi/common/scripted_triggers/eoanbsys_ai_peace_deal_triggers.txt:16`

### 14-11 · Foreign influence decisions are closed (allowed = always no), so the influence ideas and events can never start

**Medium** · `dead-trigger` · confirmed

- **Scenario:** No player or AI can start foreign influence, so foreign_influence.1 to .5 never fire, and there is no minor or major influence.
- **Why:** Minor_Influence and Major_Influence both use allowed = { always = no } (checked). The influence ideas are added only by add_timed_idea inside those decisions. The header asks for _eoanbsys_foreign_influence_on_actions.txt, which does not exist.
- **Fix:** Open the gate if the system is wanted, or delete the decisions, ideas and events together.
- **Where:** `toi/common/decisions/_foreign_influence.txt:8-10`, `toi/common/decisions/_foreign_influence.txt:128`, `toi/common/decisions/_foreign_influence.txt:425-427`, `toi/common/ideas/0_eoanb_influence_ideas.txt:4-8`

### 14-13 · Rival designation shares its variable with the focus-set rivals, so the diplomatic action overwrites or clears them

**Medium** · `unguarded-assumption` · confirmed

- **Scenario:** A player who picks a rival in the diplomacy screen loses the focus-set rival (Egypt-Ethiopia, Spain-Morocco and others), and the remove action clears the focus rival too. The focus-set rival gets no war bonus after that.
- **Why:** All of them write ROOT.rival_country (focus files use rival_country = X.id). The diplomatic action's complete_effect sets the same variable, and eoanbdiplo_remove_rival_action clears it.
- **Fix:** Give the player rival a separate variable (for example player_rival_country), or make focus rivals a separate case. Check that the war idea reads the right one.
- **Where:** `toi/common/scripted_diplomatic_actions/eoanbsys_rival.txt:1`, `toi/common/national_focus/egy_vic_ft.txt:455`, `toi/common/national_focus/eth_vic_ft.txt:1617`, `toi/common/national_focus/spr_vic_ft.txt:1440`, `toi/common/national_focus/sia_vic_ft.txt:1457`

### 14-2 · War score is 0.3 per province (vanilla 4.0) and 10 per sunk convoy (vanilla 0.05), so sea raiders decide who gets what in a peace

**Medium** · `balance-break` · confirmed

- **Scenario:** A country that sinks a few dozen convoys earns more war score than one that conquers a whole country. In the peace conference it then has the most to spend.
- **Why:** NDefines.NMilitary.WAR_SCORE_PROVINCE_FACTOR is 0.3 and the convoy factor is 10.0. War score decides shares in a peace conference. It doesn't end a war by itself, so this isn't the cause of endless wars.
- **Fix:** Confirm whether it's intended. If not, bring both closer to vanilla, and correct the comment, which gives the old value as 2.0.
- **Where:** `toi/common/defines/01_defines.lua:70`, `toi/common/defines/00_defines.lua:848 (vanilla 4.0 in the game folder)`

### 14-22 · A civil-war child that declares war on its parent re-runs initialize_country, which resets its tax and spending settings

**Medium** · `unguarded-assumption` · confirmed

- **Scenario:** A civil war child that is later declared on by (or declares on) its parent runs initialize_country again. The player's tax and sales settings reset to 0 and military spending to 100, then a loop raises taxes until the budget is positive.
- **Why:** The on_declare_war hook has an 'if' with a NOT has_dynamic_modifier resource_trade limit and an empty body, then initialize_country = yes runs unconditionally inside the parent-tag branch. initialize_country also calls market_setup (which searches every country).
- **Fix:** Put initialize_country under the has_dynamic_modifier check (or a one-time flag) and remove the empty if. Check whether a child declares war more than once.
- **Where:** `toi/common/on_actions/_eoanbr_eco.txt:36-60`, `toi/common/scripted_effects/_economy_setup.txt:431-470`

### 14-23 · AI strategies hard-code target tags (conquer PIE, AUS, LVN, NIC, SEM) at weights up to 6000

**Medium** · `tag-dependency` · confirmed

- **Scenario:** If PIE or LVN is renamed or absorbed (Italian unification, Austro-Hungarian changes), the AI keeps aiming at a tag that is no longer the right country, and the successor gets no AI war goal.
- **Why:** Tabulated from the files: 14 conquer, 3 antagonize (SPR), 1 protect, of which the weights for PIE, AUS, LVN, NIC, SEM are 6000 (the highest value in the set).
- **Fix:** Replace tag targets with a role (for example the largest neighbour in a region, or a country flagged as the target), or keep tags but add successor checks.
- **Where:** `toi/common/ai_strategy/eoanbr_france_strategy.txt:30`, `toi/common/ai_strategy/eoanbr_france_strategy.txt:40`, `toi/common/ai_strategy/eoanbr_austria_strategy.txt:25`, `toi/common/ai_strategy/eoanbr_russia_strategy.txt:85`, `toi/common/ai_strategy/eoanbr_america_strategy.txt:370`, `toi/common/ai_strategy/eoanbr_central_america_strategy.txt:24`

### 14-3 · In HOI4's peace conference, an enemy that hasn't fully capitulated costs about 8 times more than in vanilla

**Medium** · `balance-break` · confirmed

- **Scenario:** The less complete a loser's capitulation is, the more every demand costs, and that rises about 8 times faster than in vanilla. A winner may be able to afford very little.
- **Why:** PEACE_INCREASE_COST_FACTOR_PER_MISSING_PERCENT_FOR_CAPITULATION = 0.01 (vanilla 0.0012). The 30-day truce is intended (Strat, 2026-12-29) and isn't part of this.
- **Fix:** Test it in a short game before changing it. It matters less once wars end by negotiated settlement.
- **Where:** `toi/common/defines/01_defines.lua:10`, `toi/common/defines/01_defines.lua:11`, `toi/common/defines/00_defines.lua:43, 64 (vanilla)`

### 14-4 · Influence and opinion caps are changed (opinion cap 200, trust 80, capital influence ratio 0.3 against vanilla 0.05)

**Medium** · `balance-break` · confirmed

- **Scenario:** Peace conference influence, which decides who can take states, depends mostly on the distance to the capital. A 0.3 ratio makes the capital distance count six times as much as vanilla, so the peace conference favours the powers near the capital and the AI's peace choices shift.
- **Why:** MAX_OPINION_VALUE 200 (vanilla 100), MAX_TRUST_VALUE 80 (vanilla 100), INFLUENCE_RATIO_CAPITAL 0.3 (vanilla 0.05), INFLUENCE_RATIO_CONTROLLED 0.4 (vanilla 0.5). The vanilla 0.05 is in the vanilla defines file.
- **Fix:** Test the peace conference influence values in the simulator or a test game. Record the reason in decisions.md.
- **Where:** `toi/common/defines/01_defines.lua:6-13`

### 14-5 · Tension scale starts in 1857 (vanilla 1936), so tension actions lose weight by about 1870

**Medium** · `date-window` · confirmed

- **Scenario:** Tension from war declarations, annexations and wargoals is scaled down with time. From 1857 on, the scale falls towards its floor of 0.25 in the first 13 or so years, so a war started after about 1870 generates a quarter of the tension a 1857 war does.
- **Why:** TENSION_TIME_SCALE_START_DATE = 1857.5.10.24 (vanilla 1936.1.1.12). Monthly factor -0.005 and min 0.25 are vanilla, applied from the new start date. The exact monthly semantics are not confirmed in the vanilla docs.
- **Fix:** Decide whether the time scale should run at all in this 1857-2050 game. If it should, set the start date to the era the designers want. Document the chosen semantics.
- **Where:** `toi/common/defines/01_defines.lua:14`, `toi/common/defines/00_defines.lua:154-156 (vanilla)`

### 14-16 · common/ai_peace is probably ignored by the 1.19 engine (the vanilla folder does not exist); only z_default.txt is live there

**Medium** · `cleanup` · needs a test

- **Scenario:** If the engine ignores common/ai_peace, the 469 live lines in z_default never influence AI peace choices, and the AI uses vanilla peace desires. The peace conference AI (common/peace_conference/ai_peace, 00_misc.txt live, 9 country files all commented) is the one that counts.
- **Why:** The vanilla game folder has common/peace_conference/ai_peace but no common/ai_peace. The old-style file format (default_peace = { annex = { factor ...} }) differs from the peace_ai_desires format documented in common/peace_conference/ai_peace/documentation.info. Both folders are used by the mod's on-disk files, so the question is what the engine reads.
- **Fix:** Test by changing a z_default factor and watching a peace conference, or check ai.log. Then delete the folder if it is ignored, or port its values to peace_conference/ai_peace.
- **What was checked:** Checked the folders: the vanilla game has common/peace_conference/ai_peace but no common/ai_peace. Whether the 1.19 engine reads common/ai_peace is not in the files.
- **Where:** `toi/common/ai_peace/z_default.txt:1`, `toi/common/peace_conference/ai_peace/00_misc.txt:1`

### 14-19 · Sokoto revolt wars declared by SAL on SKT use annex_everything with no scripted exit in that file

**Medium** · `forever-war` · needs a test

- **Scenario:** A state revolt transfers the state to the successor, then the successor declares annex_everything on SKT. That war ends only through SKT's capitulation or the AI's peace logic, and the successor may keep the war while SKT still holds states.
- **Why:** The effect checks is_core_of and skt_state_revolt_risk but not that the successor exists or is free to declare. The annex_everything wargoal type has allowed = always no (common/wargoals/eoanbr_wargoals.txt:127-150); whether declare_war_on respects it is unsure. Border wars in the same file have on_win, on_lose and on_cancel events (see the good pattern).
- **Fix:** Add a timed exit to the revolt war, or give it a wargoal that ends when SKT keeps fewer than N states. Check the annex_everything type handling in-game.
- **What was checked:** The SAL declarations use annex_everything against SKT (checked). The file's border wars do have on_win and on_lose events (14-26), but these annex wars do not. Capitulation can still end them.
- **Where:** `toi/common/scripted_effects/eoanbr_sokoto_effects.txt:205`, `toi/common/scripted_effects/eoanbr_sokoto_effects.txt:231`, `toi/common/scripted_effects/eoanbr_sokoto_effects.txt:257`

### 14-20 · Decision and event wars take claimed states from a colonial target with no scripted exit in the same file

**Medium** · `forever-war` · needs a test

- **Scenario:** The three files hold about 78 starts, most using take_claimed_state wargoals. These are local conflicts, so capitulation is likely, but without a scripted end the war may stay open if the target keeps its states and the AI does not accept peace.
- **Why:** Counts from the inventory script: eoanb_AFR_victorian_decisions.txt 45 starts (44 aimed at PREV), RCE_ETH_decisions.txt 15, _RCE_afr_colonial_shared.txt 18. None of these files contains white_peace or set_truce.
- **Fix:** Set a default expiry for these wars (a timer event that ends them with white peace) or make sure the wargoal's 'expire' applies. Check that PREV is always a real country before declaring.
- **What was checked:** The AFR declare_war_on lines are at eoanb_AFR_victorian_decisions.txt:1240 and :1257 (checked). Whether a white peace or timeout exists elsewhere was not traced. Capitulation can still end them.
- **Where:** `toi/common/decisions/eoanb_AFR_victorian_decisions.txt:1240`, `toi/common/decisions/eoanb_AFR_victorian_decisions.txt:1257`, `toi/common/national_focus/_RCE_afr_colonial_shared.txt:1`

### 14-10 · The score-handler news events score_handler.0 and .1 never fire, so their reset of modified_military_score never runs

**Low** · `cleanup` · confirmed

- **Scenario:** Each faction join adds 25 to modified_military_score. The on_annex and peace-conference on_actions read that value, but the events that would reset it never run, so the value only grows.
- **Why:** score_handler.0 reads modified_military_score (line 19) and the reset sits in that event, which has no caller. The on_create_faction bonus adds to the value and is read in live on_actions.
- **Fix:** Either fire score_handler from a monthly path or delete the stale reset and the modified-score reads that depend on it.
- **Where:** `toi/events/_eoanbsys_prestige_score.txt:3-57`, `toi/common/on_actions/_eoanbsys_score_influence_on_actions.txt:28-32`

### 14-14 · The rival war bonus is added only when the designated rival declares war on the rival's target, and not the other way round

**Low** · `unguarded-assumption` · confirmed

- **Scenario:** A rival who is attacked by its designated enemy gets no war bonus from the on_declare_war hook, because the hook checks only the declarer's rival. The rival war idea lasts while has_war_with the rival holds.
- **Why:** on_declare_war checks ROOT.rival_country == FROM.id, so only the declarer gains the idea. The idea is added only from that hook, not from war start by alliance or call-to-war.
- **Fix:** Check both sides of the rivalry in on_declare_war and in the call-to-war path, or add the idea on war start rather than declaration.
- **Where:** `toi/common/on_actions/00_on_actions.txt:284-296`, `toi/common/ideas/0_eoanbr_diplomacy_ideas.txt:19-29`

### 14-15 · The aggressive expansion system is commented out; only its GUI stub and depreciated AI strategies remain

**Low** · `cleanup` · confirmed

- **Scenario:** Nothing shows the aggressive expansion counter or runs its AI, so it has no effect on play. The GUI text [?aggressive_expansion] is never set, so the window shows an empty value if it is ever opened.
- **Why:** events/_eoanbsys_aggressive_expansion.txt has 1 live line (a #add_namespace) out of 372. The AI strategies file is 0 of 189 live. The GUI file is still loaded but only referenced by a commented line in the diplomacy view.
- **Fix:** Remove the stub files, or restore the system from the design (Strat's decision).
- **Where:** `toi/events/_eoanbsys_aggressive_expansion.txt:1`, `toi/interface/aggressive_expansion.gui:26`, `toi/common/ai_strategy/eoanbr_depreciated_strategies.txt:1`, `toi/common/scripted_guis/DEPRECIATED_aggressive_expansion_top_bar_resource.txt:2`

### 14-17 · Peace cost modifiers for ETH, ITA, JAP and yalta are commented; generic and faction modifiers are live

**Low** · `cleanup` · confirmed

- **Scenario:** Peace costs for these countries use the generic values. Italian unification and Japanese peace (both known pain points near the start) are not tuned there.
- **Why:** Live lines: 317 of 437 in 00_generic_peace.txt, 66 of 84 in faction modifiers. ETH, ITA, JAP and yalta files are 0 of 37, 50, 21 and 158 live.
- **Fix:** Decide whether the national cost modifiers should come back, and check ITA against the Italian unification focus and on_capitulation handling.
- **Where:** `toi/common/peace_conference/cost_modifiers/00_generic_peace.txt:1`, `toi/common/peace_conference/cost_modifiers/ITA_peace.txt:1`, `toi/common/peace_conference/cost_modifiers/yalta_peace.txt:1`

### 14-24 · Faction templates USA.txt and axis.txt are empty; the 1857 generic template is live and lists the atomic race goal

**Low** · `cleanup` · confirmed

- **Scenario:** The generic faction goals include faction_goal_the_atomic_race, which does not fit an 1857 world. Its availability depends on a tech or date, which was not verified.
- **Why:** USA, allies, axis, soviet, Japanese and Italian factions files are 0 lines. generic_factions.txt has 137 live lines (goals list at line 10). The create_faction effect (deprecated) is used at events/eoanbr_seven_weeks_war_events.txt:1462 and in common/ideologies/00_ideologies.txt.
- **Fix:** Check the atomic race goal's availability and remove it if it can appear early. Move create_faction calls to create_faction_from_template.
- **Where:** `toi/common/factions/templates/generic_factions.txt:1`, `toi/common/factions/templates/USA.txt:1`, `toi/common/factions/templates/axis.txt:1`

### 14-6 · global.threat is read in a dead AI trigger and never written, so the AI acceptance value always starts at zero

**Low** · `unguarded-assumption` · confirmed

- **Scenario:** Only the dead eoanb_ai_will_accept trigger reads global.threat. Nothing writes it, so if the trigger were revived it would read zero for the threat term.
- **Why:** Full-mod grep for global.threat finds only this read and one commented line. The engine's own world threat (the 'threat' value that diplomacy_scripted_triggers.txt:475-502 compares for wargoal rules) is not the same variable.
- **Fix:** When reviving the AI peace logic, read the engine's threat (the 'threat' scope value) instead, or set global.threat from a monthly hook.
- **Where:** `toi/common/scripted_triggers/eoanbsys_ai_peace_deal_triggers.txt:72`

### 14-8 · The startup Great Power ranking runs before the 1857 history effects, so only the first ranking uses pre-history values

**Low** · `date-window` · confirmed

- **Scenario:** On a new 1857 game, the ranks set at startup use values from before the history effects. They are recalculated on the first monthly tick.
- **Why:** eoanb_score_system_calc is called at startup before the history effects, and again each month from _economy_main.txt:353. Only the first ranking is affected.
- **Fix:** Move the startup call after the history effects, or call it at the end of the start sequence.
- **Where:** `toi/common/on_actions/_eoanbr_constants_on_startup.txt:6-10`, `toi/common/scripted_effects/_economy_main.txt:353`

### 14-9 · The influence calculation and war-goal calculation (eoanb_influence_calc, eoanb_war_goals_calc) have no caller and do nothing

**Low** · `cleanup` · confirmed

- **Scenario:** Nothing runs the influence or war-goal calculation. pp_scaling_influence and wargoal_take_state keep their last values, which nothing reads.
- **Why:** xref finds no caller for eoanb_influence_calc, and eoanb_war_goals_calc is called only from a commented line.
- **Fix:** Delete both effects or connect them to a live caller.
- **Where:** `toi/common/scripted_effects/0_eoanb_influence_effects.txt:1`, `toi/common/scripted_effects/0_eoanb_influence_effects.txt:14`, `toi/common/scripted_diplomatic_actions/scripted_diplomatic_actions.txt:590`

### 14-12 · influenced_by and rival_country hold country ids, and several effects use them as country scopes (var:...)

**Low** · `unguarded-assumption` · needs a test

- **Scenario:** If the engine does not turn a number variable into a country scope, these effects silently do nothing. Only the cancel condition and the tooltip would fail; no crash is expected.
- **Why:** The variables are set to .id numbers (set_variable = { influenced_by = PREV.id }) and read as var:influenced_by = { ... } and has_war_with = var:rival_country. Whether that resolves to a country depends on HOI4 semantics, which the vanilla docs do not settle.
- **Fix:** Test in a short game with the rival action and a war: does the idea's cancel fire when the war ends and does the tooltip name the rival? Use a country-typed variable or a dedicated lookup if not.
- **What was checked:** The set and read are as described (checked), but whether the engine turns a number variable into a country scope is not in the files.
- **Where:** `toi/common/decisions/_foreign_influence.txt:166`, `toi/common/ideas/0_eoanb_influence_ideas.txt:28`, `toi/common/ideas/0_eoanbr_diplomacy_ideas.txt:14`

### Works well here

- **Border wars declare on_win, on_lose and on_cancel events, so every border war has a scripted end:** start_border_war blocks set attacker and defender on_win, on_lose and on_cancel events; BORDER_WAR_WIN_DAYS_AGAINST_EMPTY_OPPONENTS is 30 (vanilla 14). `toi/common/scripted_effects/eoanbr_sokoto_effects.txt:2-27`
- **Mexican intervention ends through named white peace events that check the outcome, not a date:** white_peace = MEX calls sit in separate events, each with its own flag clears. `toi/events/eoanbr_mexican_expedition_events.txt:1501`
- **The rival war idea is removed automatically when the war ends (cancel condition), so it cannot stick around:** cancel = { NOT = { has_war_with = var:rival_country } }, and eoanbdiplo_remove_rival_action removes both ideas. The cancel depends on the variable issue in finding 14-12. `toi/common/ideas/0_eoanbr_diplomacy_ideas.txt:19-29`


## Politics

### 15-11 · Named-leader checks match display names, so a renamed or regenerated ruler breaks them

**Medium** · `tag-dependency` · confirmed

- **Scenario:** Ethiopia's Tewodros II is checked by display name in 36 places in eth_vic_ft and related files. If a different ruler takes over, or the name in localisation changes, the has_country_leader name check fails and the branch stops. The character-id checks (about 119, mostly in events/eoanbr_japan_domains_events.txt and JAP_characters.txt) have the same risk when the character is retired.
- **Why:** 320 has_country_leader blocks use name = quoted display text across 81 names (George B. McClellan 39, Tewodros II 36, George I 16, Jose Desiderio Valverde 16, Abraham Lincoln 16). Another 119 use character = id. Ranked by file: NA_B_ASA_Events 49, decisions/eoanb_ASA_decisions 32, eth_vic_ft 29, dominican_republic_events 27, _RCE_LIB_Events 17.
- **Fix:** Check the character id (or a flag set when the leader is created) instead of the display name, and give named-person branches a fallback that uses the government group.
- **Where:** `toi/events/NA_B_ASA_Events.txt:2991`, `toi/common/national_focus/eth_vic_ft.txt:843`, `toi/events/eoanbr_dominican_republic_events.txt:1108`

### 15-14 · Legitimacy target is a modifier total (60 in peace and war), not the approval formula in the design doc

**Medium** · `politics-assumption` · confirmed

- **Scenario:** Legitimacy drifts toward political_legitimacy_modifier, which is 60 whenever the country is at peace or at war, plus whatever ideas add. A country with unpopular groups and a country with popular ones reach the same 60, so the interest-group system has no effect on legitimacy, and the design's '10 + average approval' is not in code.
- **Why:** update_political_legitimacy sets the target from modifier@political_legitimacy_modifier and moves 1/6 of the gap each month. Only two static modifiers and a few ideas (for example Japan's shogunate ideas, +7.5) touch that modifier.
- **Fix:** Build the target from the approval formula in internal_politics_docs.md section 1, or write down that legitimacy is a modifier-driven stand-in until the groups feed it.
- **Where:** `toi/common/scripted_effects/_internal_politics_effects.txt:2593`, `toi/common/modifiers/00_static_modifiers.txt:561`, `toi/common/modifiers/00_static_modifiers.txt:577`, `toi/common/modifiers/00_static_modifiers.txt:580`, `toi/common/on_actions/on_monthly.txt:5`

### 15-2 · Every government change re-rolls legitimacy to 50-55, including coups and collapses

**Medium** · `cleanup` · confirmed

- **Scenario:** A player whose legitimacy is at 20 forces a coup or a government collapse. on_government_change or on_ruling_party_change fires, reset_internal_politics randomizes political_legitimacy to 50-55, and the country leaves the crisis with legitimacy it did not earn. The design note in internal_politics_docs.md (section 4) says legitimacy must not be regained after a collapse, which this code contradicts.
- **Why:** reset_internal_politics randomizes political_legitimacy between 50 and 55 and re-runs update_politics_overview. Both reset hooks call it, so the reset runs for every change of government or ruling party.
- **Fix:** Change the reset to keep the value and only move it by the design rule (election or new head of state gains, collapse does not). Leave set_internal_politics randomization for the first start only.
- **Where:** `toi/common/scripted_effects/_internal_politics_effects.txt:2582`, `toi/common/scripted_effects/_internal_politics_effects.txt:2572`, `toi/common/on_actions/_eoanbr_systems_on_actions.txt:16`, `toi/common/on_actions/_eoanbr_systems_on_actions.txt:21`, `toi/common/on_actions/_eoanbr_systems_on_actions.txt:26`

### 15-3 · The revolution trigger has_revolution and its flag are defined, but nothing calls or sets them, so no revolution path exists

**Medium** · `dead-trigger` · confirmed

- **Scenario:** A country with stability below -4 and legitimacy below 45 has no scripted path into revolution. Revolution pressure (section 6 of the design doc) is not built, so unrest can only end through HOI4's own stability and events. A player who wants a revolutionary government in the 1857 or 1870 setting has no hook.
- **Why:** has_revolution is declared once and no file calls it. eoanbr_ongoing_revolution_flag appears only in that trigger and in localisation; the whole mod (including documentation/ excluded) has no set_country_flag for it. Checked across all files on 2026-12-29.
- **Fix:** Either build the pressure system from the doc, or remove has_revolution and its flag so content does not assume a revolution path. Note in the file header which it is.
- **Where:** `toi/common/scripted_triggers/eoanbr_government_triggers.txt:12`, `toi/common/scripted_triggers/eoanbr_government_triggers.txt:28`, `toi/localisation/english/eoanbr/politics_l_english.yml:3`

### 15-5 · Heir status is not updated when a ruler dies; it changes only through history, a decision or random events

**Medium** · `dead-trigger` · needs a test

- **Scenario:** A monarch dies in 1858. The engine fires no hook for this (the vanilla on_action list has on_operative_death and on_unit_leader_* but no leader-death hook), so the country keeps no_heir, has_heir or weak_heir from history. If it still reads has_heir, nothing triggers the succession crisis. If it reads no_heir, the player must find the seek-heir decision, which is hidden once no_possible_heir is set.
- **Why:** heir.1 to heir.6 run only from the seek-heir decision (_generic_decisions.txt:471-516) or from the weak_heir path (heir.4: weak_heir and stability below 0.5, mean 3650 days). 391 history files set no_heir and 61 set has_heir, and nothing in on_actions sets them again.
- **Fix:** Hook the succession check to the leader change itself (for example in on_government_change or the ruler's replacement path) and set heir ideas from there, instead of waiting for a decision.
- **What was checked:** heir.1 has one caller (the decision) and heir.4 fires by its own trigger (xref). The 391 and 61 history counts were not checked. Whether the engine fires any hook at a monarch's death is not in the files.
- **Where:** `toi/events/_eoanbsys_heir_system.txt:4`, `toi/events/_eoanbsys_heir_system.txt:139`, `toi/common/decisions/_generic_decisions.txt:471`

### 15-10 · The old parliament and the new internal-politics system both run; the new one derives parties from ideology weights

**Low** · `politics-assumption` · confirmed

- **Scenario:** A country in 1858 has a parliament with live coalitions from the old system and party arrays from the new one. The two read different state (parl_* and pol_stability against parties_array and political_legitimacy), so the government shown in one can disagree with the one in the other, and each change of government resets only the new one (15-2).
- **Why:** generate_parties puts a party in the array when the country's centrism, traditional_conservatism, autocracy or social_egalitarianism weight is above 0.01 and sets strength from HOI4 popularity. The old system uses parl_* in about 840 places (0_eoanb_parliament_effects.txt 353, decisions/_parliament_decisions.txt 251). The new system is display-only for parties (no effect reads parties_array except the GUI).
- **Fix:** Pick one as the source of government and make the other a view. Record the choice in internal_politics_docs.md section 7 before more content is written on either.
- **Where:** `toi/common/scripted_effects/_internal_politics_effects.txt:2226`, `toi/common/scripted_effects/_internal_politics_effects.txt:2314`, `toi/common/scripted_effects/_internal_politics_defines.txt:1`, `toi/common/scripted_effects/0_eoanb_parliament_effects.txt:1950`, `toi/common/on_actions/_eoanbr_systems_on_actions.txt:5`

### 15-4 · The old 0-1 legitimacy drift in 0_eoanb_parliament_effects.txt is never called and shares a variable name with the live system

**Low** · `cleanup` · confirmed

- **Scenario:** A later edit reads political_legitimacy expecting the 0-1 scale of the parliament file (clamped 0 to 1, initialised 0.6-0.8) and gets 0-100 from the new system, so any threshold written for one scale misfires on the other.
- **Why:** eoanb_political_legitimacy_drift and eoanb_political_legitimacy_change are defined in 0_eoanb_parliament_effects.txt; the only caller of the drift is its own sub-call, so it never runs. The live writer is update_political_legitimacy (0-100, monthly from on_monthly.txt:5). The scale mismatch is the risk.
- **Fix:** Delete the parliament drift block or rename its variables, so one variable name has one scale.
- **Where:** `toi/common/scripted_effects/0_eoanb_parliament_effects.txt:1950`, `toi/common/scripted_effects/0_eoanb_parliament_effects.txt:1974`, `toi/common/scripted_effects/_internal_politics_effects.txt:2593`

### 15-6 · Generic elections set the ruling group from a fixed menu and skip ASA, USA, CSA and MEX, which have their own politics

**Low** · `tag-dependency` · confirmed

- **Scenario:** A country that is not ASA, USA, CSA or MEX gets election.1 at its term election. The winning group is the first option whose centrism or other ideology weight exceeds its threshold, so the same weights decide the winner every time. The four excluded tags run their own elections, which is fine, but a successor or formed state under another tag gets the generic event with no special handling.
- **Why:** Option triggers compare HOI4 ideology weights (centrism > 0.3, and so on) and each option calls set_politics ruling_party with add_popularity; no seats or parties are read. Elections_scripted_triggers.txt has can_call_idea_votes set to always = no.
- **Fix:** Derive the election result from the party and interest-group arrays the new system builds (once they feed gameplay), and move the excluded tags into a list that the successor rule can extend.
- **Where:** `toi/events/eoanbr_generic_elections.txt:4-30`

### 15-7 · Saxony's Confederation reform focus needs centrism, so the branch behind it stays locked under other governments

**Low** · `soft-lock` · confirmed

- **Scenario:** Saxony is under a traditional conservatism or autocracy government in 1858. SAX_focus_attempt_to_reform_confederation is not available, so the children that depend on it (legacy_of_bamberg, trias, wurzburg and the rest, about 15 focuses) never open. If the government changes back to centrism later, the branch reopens, but only if the player has not already closed it by picking another route.
- **Why:** The focus has available = { has_government = centrism }. Its children chain from it by relative_position_id and prerequisite. Nothing else in the tree offers a route through the branch.
- **Fix:** Replace the single-group check with a shared trigger (for example eoanb_is_liberal_government) that covers centrism and the groups that would plausibly run a Confederation reform, or give the branch a non-ideology entry.
- **Where:** `toi/common/national_focus/saxony.txt:213`, `toi/common/national_focus/saxony.txt:225-227`, `toi/common/national_focus/saxony.txt:239`

### 15-9 · Some AI weights flip hard on history: factor 40 becomes 4000 on history and 40 off, others the reverse

**Low** · `ai-rail` · confirmed

- **Scenario:** Baden's AI takes its historical focuses with very high weight when the history flag is on. A switched-off-history game gives the same focus a factor of 40 and a different relative order. Off-history AI behaviour is then set by base values that were tuned for the historical path.
- **Why:** 110 blocks use factor 40 with history-yes 100; 38 use history-yes 0 (factor 40); 23 use factor 1000 with history-yes 100 (Wurttemberg). These are the 'history as weight' pattern the brief calls ai-rail.
- **Fix:** Keep the boost, but cap it so that off-history AI reaches the same tier as on-history in the same tree. Note in each tree which weights are history-only.
- **Where:** `toi/common/characters/BAD.txt:372`, `toi/common/national_focus/baden.txt:1`, `toi/common/national_focus/bavaria.txt:1`, `toi/common/national_focus/wurttemberg.txt:1`

### 15-8 · AI focus weights switch on is_historical_focus_on, and some blocks multiply the weight by 0 when history is on

**Low** · `ai-rail` · needs a test

- **Scenario:** With history on, the AI never takes a focus or decision whose weight is factor 0 with a history-yes modifier of 0 (Serbia's Ban Russophile is one example). With history off the same block still has factor 0 and no other modifier, so the AI never takes it either way. The player can, but a non-historical AI country has no route to these branches.
- **Why:** Of 830 ai_will_do blocks that test is_historical_focus_on, 304 have a top-level factor of 0 and only a history-yes modifier of 0. Only 17 is_historical_focus_on tests sit in effect or trigger logic; about 95 per cent sit in AI weights.
- **Fix:** Confirm the intent. If the AI should take these on non-historical paths, give them a non-zero base and move the history test into a modifier that scales it. If they are player-only, say so in the header and drop the history modifier. Open question for developers: the zero may be an intended player-only marker; confirm the ai_will_do combination rule before reworking.
- **What was checked:** is_historical_focus_on is used as an AI weight switch (serbia.txt:36 sets factor = 0 on history, checked). The claim that 304 weight blocks can never be positive was not counted, so it is not verified.
- **Where:** `toi/common/national_focus/serbia.txt:4`, `toi/common/national_focus/serbia.txt:36`

### Works well here

- **Government form is kept as hidden ideas, and a gov_change effect swaps them:** The forms are one set of ideas, and every change goes through one effect. The file name says depreciated, but it holds the live government-form and law ideas, so the name misleads. `toi/common/scripted_effects/0_eoanb_laws_effects.txt:443`
- **Chile's civil-war outcome is read from original_tag, so a rebel tag still gets its event:** original_tag is used in about 2002 places across the mod. The fundamentalism branch of on_government_change sets the leader's ideology from the state religion (00_on_actions.txt:847), so the leader fits the new government whatever its tag. `toi/common/on_actions/_eoanb_aaaa.txt:15`


## Economy

### 16-13 · France's war indemnity to Prussia is one-sided, lasts one year and only the French republic can pay it

**High** · `economy-rail` · confirmed

- **Scenario:** The republic completes Repay War Indemnities. France gets PRS_idea_reparations_to_PRS: a treasury cost of 1.5% of its GDP a month for 365 days, about 18% of GDP over the year. Prussia gets PRS_idea_reparations_from_FRA: a treasury gain of 1.0% of its GDP a month. A monarchy in France, or a peace with other terms, pays nothing.
- **Why:** The payment is two separate timed ideas, one on each side, with no link to each other or to the war or peace result (xref: each idea written only by france_republic.txt). The peace-deal reparation code is almost all commented out (526 of 549 lines).
- **Fix:** Make the indemnity one scheduled payment in the peace treaty, moving money from payer to payee at a rate set by the war result and paid over several years. Let any French government owe it. Check the 1.5% and 1.0% figures with Strat first.
- **Where:** `toi/common/national_focus/france_republic.txt:192-210`, `toi/common/ideas/eoanbr_prussia_ideas.txt:1570-1590`, `toi/common/scripted_effects/0_eoanb_peace_deal_effects.txt:19-549`

### 16-27 · Great Power rank is built from HOI4 factory counts and resource production, not from the economy's output

**High** · `economy-rail` · confirmed

- **Scenario:** The top eight by overall_score are the Great Powers. overall_score is half industrial, half military, plus prestige and tech. The industrial score counts HOI4 factories and HOI4 resource production (near zero after the map was stripped), and it scales down with debt (1 - debt_level / 150). GDP, manufacturing base and market output do not count directly.
- **Why:** The score is recalculated monthly (_economy_main.txt:353, then eoanb_score_system_calc). Its inputs are HOI4 counts. Whether those counts include the offsite factories the economy adds is unsure (see 16-4), so the score may track the economy only through that bridge.
- **Fix:** Feed the industrial half from manufacturing_base or offmap_factories@ and market output values (market_output_value@), with a world GDP share, keeping HOI4 counts only where they are real. Decide the weights with Strat.
- **Where:** `toi/common/scripted_effects/0_eoanb_scoring_effects.txt:32-60`, `toi/common/scripted_effects/0_eoanb_scoring_effects.txt:142-150`, `toi/common/scripted_effects/0_eoanb_scoring_effects.txt:251-260`, `toi/common/scripted_triggers/00_power_projection_triggers.txt:2-12`, `toi/common/scripted_effects/_economy_main.txt:353`

### 16-1 · Germany's 1873 crash is switched off with a date after 2200 because it's unfinished, and everything behind it stays locked

**Medium** · `dead-trigger` · confirmed

- **Scenario:** Prussia or Germany completes the gold standard, government investments, state railways, the railway boom, joint stock and private railway investments. The next focus, zusammenbruch (the crash), never becomes available. The fight-crisis focus, the tariff focuses and the PRS 1873 mission stay locked, and nothing happens in 1873.
- **Why:** eighteenseventhreecrisis.1 has trigger date > 2200.1.1, so it can never fire, and nothing calls it (xref: no caller anywhere). zusammenbruch has available = { always = no }; its only forced completion (complete_national_focus) sits inside that dead event. PRS_is_in_1873_crisis needs GER_idea_1873_crash_gold, which only the dead event adds.
- **Fix:** Replace the date trigger with a measured stress condition (stock bubble or crash, bank status, sector default, treasury) and call the event from the economic state. Give the tariff focuses a bypass so the branch cannot stall if the crash is skipped.
- **Where:** `toi/events/_eoanbsys_economic_crisis_events.txt:479-495`, `toi/events/_eoanbsys_economic_crisis_events.txt:508`, `toi/common/national_focus/germany_historical.txt:1335-1346`, `toi/common/decisions/eoanb_PRS_decisions.txt:1184-1202`

### 16-10 · France's Suez construction events are never called, so the French canal investment focus does nothing

**Medium** · `dead-trigger` · confirmed

- **Scenario:** France invests in the canal (FRA_invest_suez_canal) but the construction events never start, so its flags FRA_suez_canal_0 to _3 are never set beyond the first. Only Egypt's decision can open the canal.
- **Why:** nap_france.115, .120, .121 and .122 are defined and have no callers (xref). The focus FRA_invest_suez_canal has no completion_reward. Only nap_france.122 (dead) and EGY_open_the_canal set SUEZ_CANAL_BUILT.
- **Fix:** Call nap_france.115 from the investment focus or from suez_investment passing a threshold, or remove the unused chain.
- **Where:** `toi/events/eoanbr_napoleon_france_events.txt:1478-1495`, `toi/events/eoanbr_napoleon_france_events.txt:1579-1600`, `toi/events/eoanbr_napoleon_france_events.txt:1612-1635`, `toi/common/national_focus/france.txt:318-328`

### 16-12 · Germany's gold-standard focus adds a factory bonus but leaves the monetary law and currency backing unchanged

**Medium** · `economy-rail` · confirmed

- **Scenario:** Germany takes the gold-standard focus. It gets GER_idea_gold_standard (a factory efficiency bonus). The monetary law (law_single_commodity_standard or law_dual_commodity_standard) and the currency backing are unchanged, so the 1873 silver-to-gold move has no monetary effect.
- **Why:** The focus completion adds only GER_idea_gold_standard, and its effect block says 'Add Effect on Economic crisis later' as a placeholder. Monetary laws are set only by law adoption (on_add writes current_law@token:monetary_system_tokens), so the focus changes no money. The finding's wording overstated the factory point: the focus does not claim to set the law, but the 1873 intent is not met.
- **Fix:** Have the monetary focus adopt the matching monetary law (or offer it as a choice with the matching backing and minting values), keeping the factory bonus as flavour if wanted.
- **Where:** `toi/common/ideas/eoanbr_germany_ideas.txt:183-240`, `toi/common/national_focus/germany_historical.txt:1087-1106`, `toi/common/ideas/_internal_politics_tokens.txt:2354-2395`

### 16-14 · The 1857 gold rush idea in New South Wales and Victoria never ends, so both colonies keep its births and mining bonus

**Medium** · `cleanup` · confirmed

- **Scenario:** Both colonies start with AST_gold_rush: +16% monthly population (births), +14% mining output and -5% stability. Nothing removes it when the valuables deposits run out.
- **Why:** The idea has no end condition or timer. Only the history files add it (xref: no remove_ideas anywhere). Births follow monthly_population, so the bonus outlives the gold.
- **Fix:** Tie it to the valuables deposits in those states (known_deposits@token:valuables) so it fades as they are worked out, and remove it when they are gone.
- **Where:** `toi/common/ideas/eoanbr_australia_ideas.txt:12-19`, `toi/history/countries/NSW - New South Wales.txt:72`, `toi/history/countries/VIC - Victoria.txt:67`

### 16-16 · Egypt's debt warning events keep firing while the debt switch is off, but the bankruptcy they lead to can never happen

**Medium** · `dead-trigger` · confirmed

- **Scenario:** While global.eco_debt_enabled = 0, debt_level is still computed each month. Egypt's warning events (egy_debt_system.1 to .5, with mean_time_to_happen 500 days) fire for any tag other than Spain when debt_level is in range, with public confidence losses and creditor demands. The bankruptcy (egy_debt_system.7) needs debt_declared_bankruptcy_flag, which is set only by debt_related_country_content_effects, so it never fires.
- **Why:** debt_related_country_content_effects is gated by eco_debt_enabled (_economy_main_rework.txt:1983), so the flag is never set. The warnings are not gated and run on debt_level alone.
- **Fix:** Gate the warning events on the same switch, or let them show the debt level without consequences until M14 turns the switch on.
- **Where:** `toi/events/eoanbr_egypt_debt_system_events.txt:453-503`, `toi/events/eoanbr_egypt_debt_system_events.txt:762-775`, `toi/common/scripted_effects/0_eoanb_debt_effects.txt:10-40`, `toi/common/scripted_effects/_economy_main_rework.txt:1934-1935, 1983-1984`

### 16-19 · Bakumatsu crisis progress moves only with Japanese and Mexican content, not the economy, and its thresholds are fixed dates

**Medium** · `economy-rail` · confirmed

- **Scenario:** The Bakumatsu progress (0-99) moves only by content: about 127 direct writes in the Japanese shogunate events, a few in the Mexican focus and decision, and the helper effects. Famine, unemployment, debt, bank status and stock crashes never move it. The crisis updates fire at fixed dates (before 1865.1.1, 1866.7.1, 1867.7.1) with progress thresholds.
- **Why:** No economic variable is read into EOANBSYS_national_crisis_progress_var. The Bakumatsu update checks the date and the progress value only.
- **Fix:** Add economic inputs (a famine state, a bank crisis or a crash in the country, or treasury loss) as progress changes, so a crisis can grow out of the economy and not only the calendar.
- **Where:** `toi/common/decisions/_EOANBSYS_national_crisises.txt:4`, `toi/common/scripted_effects/0_eoanb_crisis_effects.txt:157-181`, `toi/events/eoanbr_japan_shogunate_events.txt:930`, `toi/common/national_focus/mex_vic_prereform_ft.txt`, `toi/common/decisions/eoanb_MEX_decisions.txt`

### 16-21 · Eight budget modifiers (war support from taxes, command power, air superiority, training time) are read but never written

**Medium** · `dead-trigger` · confirmed

- **Scenario:** A budget with heavy taxes is meant to shift war support through war_support_factor, but tax_war_support_factor_actual is never written, so that factor is always 0. The same holds for tax_incentives_modifier_actual, military_spending_supply_consumption_factor_actual, military_spending_naval_coordination_actual, military_spending_training_time_army_factor_actual, military_spending_army_bonus_air_superiority_factor_actual, military_spending_command_power_gain_mult_actual and military_spending_max_command_power_mult_actual.
- **Why:** budgetary_spending reads these eight names. A whole-mod xref finds no writer for any of them. Budget_update does write other military and tax actuals (for example attrition, air accidents, org and morale), so only these eight are dead.
- **Fix:** Write the eight variables in budget_update using the same formula pattern as the other budget lines, or delete the lines. Decide the war support design first.
- **Where:** `toi/common/dynamic_modifiers/economy_dynamic_modifers.txt:50`, `toi/common/dynamic_modifiers/economy_dynamic_modifers.txt:51`, `toi/common/dynamic_modifiers/economy_dynamic_modifers.txt:64-72`, `toi/common/scripted_effects/_economy_budget.txt:691-694`

### 16-32 · The economic cycle reads only each state's GDP against its three-year average, so finance cannot start a recession

**Medium** · `economy-rail` · confirmed

- **Scenario:** Once M14 turns the cycle on, booms and busts come from GDP swings across states. Finance (stock crash, bank status, debt, sector default) has no say in it. A financial crash that hits credit before output shows up in the cycle only after GDP falls.
- **Why:** check_economic_cycle counts states prospering, growing, declining or falling against gdp_average. It never reads finance, prices or trade.
- **Fix:** Add the crisis stress measure as an input to the cycle's status, so a financial crisis can start a recession while GDP is still steady, as the spec's finance-as-source-of-busts requires.
- **Where:** `toi/common/scripted_effects/_economy_main.txt:898-1020`, `toi/common/scripted_effects/_economy_main.txt:297`, `toi/common/scripted_effects/_economy_setup.txt:492-500`

### 16-33 · Only independent central banks respond to a bank crisis; AI countries without one have no bailout, and their banks stay in trouble

**Medium** · `ai-rail` · confirmed

- **Scenario:** A bank in status 0 or 1 in an AI country without an independent central bank stays in trouble. Only the player's buttons (currency_print_money, lend_emergency_liquidity) act on it. An AI country with an independent central bank lends automatically, but only at status 1 (central_bank_monthly lends when bank_status = 1), and it cannot help a bank with no capital.
- **Why:** The bailout and print actions are called only from GUI code. central_bank_monthly is the only automatic response, and it cannot restore capital (its own comment says so). ai_budget changes budget levels only.
- **Fix:** Give the AI a bailout rule that follows bank_status and bank_loss, as the central bank does, so an AI crisis can play out and not stall.
- **Where:** `toi/common/scripted_effects/_economy_banking.txt:280-296`, `toi/common/scripted_guis/economy_and_demographics.txt:3983`, `toi/common/scripted_guis/economy_and_demographics.txt:4037`, `toi/common/scripted_effects/_economy_main.txt:1093`

### 16-4 · The 1857 panic's effect on minor countries reads HOI4's factory count, which may not include offmap factories

**Medium** · `economy-rail` · confirmed

- **Scenario:** In eco_crash.2, a non-US country that is not a major power gets a timed Panic idea and a recession step only if it has more than 5, 10 or 20 HOI4 factories (with institution_industrialization progress over 39, 59 or 79). Major powers always get the top Panic idea. Any other country loses 10 political power and nothing else. If num_of_factories does not count the offsite buildings the economy adds, most minor countries take the 10 political power branch.
- **Why:** The economy's factories are offmap. manufacturing_contracts_monthly adds them to HOI4 through add_offsite_building (_economy_industries.txt:1007), so the bridge exists. The vanilla docs say num_of_factories counts 'available factories, excluding temporary sources'. They do not say whether offsite buildings count. The panic's severity therefore depends on an engine detail and not on the economy's size.
- **Fix:** In game, check num_of_factories before and after a Manufacturing Base change in a minor country. If it does not move, switch the panic's severity to the economy's figures (manufacturing_base, offmap_factories@, sector_debt, bank status).
- **Where:** `toi/events/_eoanbsys_economic_crisis_events.txt:109-153`, `toi/common/scripted_effects/_economy_industries.txt:1007`, `toi/documentation: triggers_documentation.md num_of_factories`

### 16-7 · Nothing sets bank_confidence_shock, so no war, foreign default or currency crash can lower a country's bank confidence

**Medium** · `cleanup` · confirmed

- **Scenario:** A war, a foreign default or a currency devaluation has no way to lower a bank's confidence through the shock term, because bank_confidence_shock is always 0.
- **Why:** bank_monthly builds bank_confidence from bank_crisis, banking_confidence_modifier, bank_confidence_shock and bank_confidence_panic. A whole-mod xref finds only the reader at line 308. Only the panic term is written (by stock_market_crash).
- **Fix:** Write bank_confidence_shock from the contagion channels (partner default, partner stock crash, war losses, devaluation) and let it decay like bank_confidence_panic.
- **Where:** `toi/common/scripted_effects/_economy_banking.txt:308`

### 16-8 · A stock crash or bank run stays inside its own market, so it does not reach other markets' banks or stock exchanges

**Medium** · `economy-rail` · confirmed

- **Scenario:** A stock crash in Britain touches only the countries in Britain's market (market_countries). Germany's and the US's banks are untouched unless a debt is owed across borders, and that path is off while eco_debt_enabled is 0. A crisis in one market cannot push another.
- **Why:** stock_market_crash loops over market_countries only. Cross-border effects run through debt_to_bank_country (_economy_banking.txt:371-395), which is gated by eco_debt_enabled. world_bank_crisis is set and never read. There is no shock channel between markets.
- **Fix:** Add a market-to-market shock: a partner's stock crash or bank status feeds bank_confidence_shock and investment confidence in linked countries, weighted by trade and loans.
- **Where:** `toi/common/scripted_effects/_economy_companies.txt:2286-2297`, `toi/common/scripted_effects/_economy_main_rework.txt:4412-4421`, `toi/common/scripted_effects/_economy_banking.txt:371-395`

### 16-9 · Opening the Suez Canal changes Egypt's event text and prestige but no shipping or trade cost in the economy

**Medium** · `economy-rail` · confirmed

- **Scenario:** Egypt finishes the canal (EGY_open_the_canal, after suez_progress reaches suez_progress_max). It sets SUEZ_CANAL_BUILT and sends the news. Shipping capacity, trade routes and prices do not change, so trade costs for Britain and India are the same after 1869 as before.
- **Why:** SUEZ_CANAL_BUILT is read only by decisions, events and two focus availabilities (egy_mac_ft.txt:1348, egy_vic_ft.txt:2112). calc_shipping_capacity has no route or canal input, and no economy file reads the flag.
- **Fix:** On SUEZ_CANAL_BUILT, change a shipping or route-cost term used by calc_shipping_capacity or the trade AI, measured by use of the canal and not by the date.
- **Where:** `toi/common/decisions/eoanb_EGY_decisions.txt:628-654`, `toi/events/eoanbr_egypt_events.txt:1089`, `toi/common/scripted_effects/_economy_market.txt:915-925`

### 16-11 · Brazil's 1857 panic focus can never complete, because the country flag its completion needs is never set

**Low** · `dead-trigger` · confirmed

- **Scenario:** After eco_crash.2, Brazil should complete BRA_1857_panic through a flag check. The flag is never set (its only setter is commented out), so the focus stays incomplete and the countdown decision never shows. Brazil still gets its Panic ideas.
- **Why:** na_b_monthly_economic_panic_countdown_flag has no setter outside comments (xref: readers and clears only).
- **Fix:** Either set the flag for Brazil in eco_crash.2 or remove the flag checks and the countdown decision. Decide with Strat which one Brazil should have.
- **Where:** `toi/events/_eoanbsys_economic_crisis_events.txt:93-101`, `toi/common/national_focus/brazil.txt:4839-4869`, `toi/common/decisions/eoanb_NA_B_decisions.txt:2894-2986`

### 16-15 · The Pike's Peak gold discovery is scheduled 426 days after a 1857 start, whatever the US frontier or economy is doing

**Low** · `date-window` · confirmed

- **Scenario:** A 1857 start schedules usa_western_expansion.1 on state 258 for 426 days later. It fires whatever the US economy, settlement or frontier state. When it fires, it adds known valuables deposits at 258, which the economy does read.
- **Why:** The discovery depends on a fixed day count. The deposit call is good: add_known_deposits feeds the RGO economy.
- **Fix:** Keep the near-start schedule, but add a cause for later discoveries (settlement or railway reach in the state). Keep the deposit call.
- **Where:** `toi/common/on_actions/mantle_of_the_states_actions.txt:71-77`, `toi/events/eoanbr_usa_events.txt:371-400`

### 16-20 · The national crisis helper named add_twenty adds 10 progress, not 20

**Low** · `cleanup` · confirmed

- **Scenario:** A content author who uses EOANBSYS_national_crisis_progress_add_twenty gets 10 progress. The one live call (Japanese shogunate events, line 5928) gets half what the name says.
- **Why:** The effect's body adds 10 to EOANBSYS_national_crisis_progress_var.
- **Fix:** Check the Japanese call's intent with the content author, then change the value to 20 or rename the effect to add_ten.
- **Where:** `toi/common/scripted_effects/0_eoanb_crisis_effects.txt:104-108`, `toi/events/eoanbr_japan_shogunate_events.txt:5928`

### 16-22 · Two crisis variables are written and never read: world_bank_crisis and current_economic_status (outside the cycle)

**Low** · `cleanup` · confirmed

- **Scenario:** world_bank_crisis is set each month, and no script, GUI or event reads it. current_economic_status is read only by the cycle itself. Anyone expecting a global bank-crisis figure gets nothing.
- **Why:** Xref and grep over the whole mod: world_bank_crisis has writers only, and current_economic_status is read only inside check_economic_cycle.
- **Fix:** Use world_bank_crisis as the input to the contagion channel (16-8), or remove it. Keep current_economic_status while the economic ladder remains.
- **Where:** `toi/common/scripted_effects/_economy_main_rework.txt:4412-4421`, `toi/common/scripted_effects/_economy_main.txt:947-1020`

### 16-23 · The US Texas and Pacific Sierra Blanca mission opens on the date 1873.7.1 and the 1873 Shreveport flag, not on any crash

**Low** · `date-window` · confirmed

- **Scenario:** After 1873.7.1 and once the Shreveport-to-Dallas railway is done (its global flag), the US gets the Dallas-to-Sierra Blanca mission whatever the stock market, banks or sectors are doing. A US player in 1873 with no crash can still complete it.
- **Why:** This is a mission, not a decision. The date and the flag are in its activation block, not in available. The available block only checks that the mission is not already set. The country flag is set at startup in mantle_of_the_states_actions.txt:111.
- **Fix:** Add a crash or bank condition (stock_last_crash in the last 12 months, or US bank status 2 or lower) to the activation, keeping the date as the earliest point. Keep the mission's path if the historical railway is wanted.
- **Where:** `toi/common/decisions/eoanb_NA_B_decisions.txt:1952-1963`, `toi/common/decisions/eoanb_NA_B_decisions.txt:1912-1940`, `toi/common/on_actions/mantle_of_the_states_actions.txt:111`

### 16-24 · France's Latin Monetary Union offer to Serbia opens after 1873.8.30 once the union exists, with no partner monetary check

**Low** · `date-window` · confirmed

- **Scenario:** After the union is founded (flag latin_monetary_union_established) and after 1873.8.30, France can offer Serbia membership, whether or not the existing partners are on a bimetal or gold system.
- **Why:** The decision's available block checks country_exists = SER and date > 1873.8.30, and visible requires the union flag. The earlier claim that the decision needs only the date was incomplete. The missing check is the partners' monetary law, which the currency membership code already tracks.
- **Fix:** Check the partners' monetary law and the currency membership in available, as the currency code does.
- **Where:** `toi/common/decisions/eoanb_FRA_decisions.txt:1666-1685`, `toi/common/decisions/eoanb_FRA_decisions.txt:1470-1500`

### 16-25 · The company_branches_cut_off wrapper, documented for events, has no caller, so no branch of a foreign company can be cut off

**Low** · `dead-trigger` · confirmed

- **Scenario:** A content author who wants a foreign company's branches to become independent companies (an event) finds the wrapper, but it never runs. Nothing in the mod calls it.
- **Why:** Xref: the wrapper is defined only. The overview says it is 'the wrapper for events', and the M17 milestone lists it next to company_nationalize, but company_nationalize does not call it.
- **Fix:** Either call it from company_nationalize for the branch case, or correct the docs to say it is for events and nothing calls it yet. Confirm which the design wants.
- **Where:** `toi/common/scripted_effects/_economy_companies.txt:3500`, `toi/documentation/economy_overview.md:338`, `toi/documentation/economy_docs.md:1422`, `toi/documentation/Planning/economy_rework/milestones/M17_branches_and_influence.md:42`

### 16-3 · The 1857 US panic is scheduled 117 days after a 1857 start, whatever the US economy is doing

**Low** · `date-window` · confirmed

- **Scenario:** A 1857 start (has_start_date before 1858.1.1) queues eco_crash.1 for USA about 117 days in. It fires whatever the US bank, stock market, trade or gold position is. A sound US economy and a bubble that is already bursting get the same panic.
- **Why:** The startup block schedules eco_crash.1 with a day count. eco_crash.1 checks only tag = USA. The 1857 window is near-start railroading, which the brief allows, but nothing measured sits behind the timing, so it breaks the rule that economic crashes come from root causes.
- **Fix:** Keep the 1857 window as a floor for the historical panic. Add a measured trigger inside it (stock bubble above the danger line, a bank in status 2 or lower, or a large sector default). If the railroad is kept, say so in the event.
- **Where:** `toi/common/on_actions/_on_startup_events.txt:6`, `toi/common/on_actions/_on_startup_events.txt:52`, `toi/events/_eoanbsys_economic_crisis_events.txt:7-30`

### 16-5 · The 1857 panic moves other countries down the economic ladder through its own calls while the economic cycle is switched off

**Low** · `economy-rail` · confirmed

- **Scenario:** With global.eco_cycle_enabled = 0, eco_crash.2 still calls worsen_economic_situation for each non-US country. The country gets recession, depression or stagnation ideas. Recovery comes only when the timed Panic idea ends and its on_remove runs improve_economic_situation.
- **Why:** worsen_economic_situation and improve_economic_situation are called from the panic and its ideas' on_remove, not only from the cycle (_economy_main.txt:978-1014 are the cycle's calls). So the ladder moves with the cycle off, and the way back depends on a timer.
- **Fix:** Route the panic through the same economic-state function and clear it when the stress measure clears. Until M14, record it as a deliberate railroad, or turn the step off.
- **Where:** `toi/events/_eoanbsys_economic_crisis_events.txt:109-153`, `toi/common/ideas/eoanb_economic_crisis_ideas.txt:32-115`, `toi/common/scripted_effects/_economy_setup.txt:492`

### Works well here

- **Famine starts from peasant poverty in a state, which is a measured root cause:** famine_monthly reads pops_wealth@token:peasants against global.famine_wealth. start_famine is documented in _economy_effects_documentation.txt:410 but has no caller (xref). `toi/common/scripted_effects/_economy_main.txt:613-668`
- **A foreign default writes off the creditor's bank and sets its lending rate, a real contagion path that waits for the debt switch:** The write-off is gated by eco_debt_enabled (_economy_banking.txt:377). bank_foreign_interest_update is not gated; it is called every month from budget_update and national debt update, and it reads debt_to_bank_country, which is empty while debt is off. So the rate is computed but has no effect until M14. `toi/common/scripted_effects/_economy_banking.txt:366-395`
- **The economic situation ideas cut stability, war support and investor confidence, which is the link to war readiness:** The ideas use the same stability_factor and war_support_factor keys as HOI4, so the economy reaches war support through the cycle. The cycle is the part that is off. `toi/common/ideas/0_eoanb_state_country.txt:1318-1400`
- **Bank losses flow through capital, status, credit, the lending rate and debt service with no date gate:** bank_credit_update sets bank_status from capital (lines 229-255), bank_monthly sets confidence and the reserve target, and bank_rate_update sets the rate, which the sector, company and pop interest lines read. `toi/common/scripted_effects/_economy_banking.txt:217-270`
- **Gold and silver reserves move with mining and the trade balance, divided by the valuables price:** currency_reserves_update adds currency_mining_flow per country and trade_balance / price@token:valuables for the market leader. The valuables price is the mod's only gold and silver price. `toi/common/scripted_effects/_economy_banking.txt:831`
- **The stock exchange bubble and crash run each month from measured values, outside the economic cycle switch:** stock_bubble, stock_sentiment and stock_index_history are measured, the chance uses global.stock_crash_chance (0.002) and the crash is weighted by global.stock_crash_weight (0.05). stock_market_monthly runs every month regardless of eco_cycle_enabled. `toi/common/scripted_effects/_economy_main.txt:43`


## Military

### 17-1 · Ten locked techs (jet engines, mechanized infantry 4, ICBM and others) block 14 active techs that list them as dependencies

**High** · `soft-lock` · confirmed

- **Scenario:** A player or AI works through the air tree. jet_fighter4 (1962), naval_jet_fighter3, jet_tactical_bomber4 and stealth_bomber4 need tech_fan_jet_engines, which can never be researched, so those techs never open and the points spent on the path to them are wasted. The same holds for ifv1 and apc1 (need tech_mechanized_infantry_4), modern_spaa and tech_uniform_ceramic_plating (need tech_modern_ceramics), the steam turbine and hybrid engine naval lines, and the gunboat techs. The national decision eoanb_found_nuclear_missile_command needs has_tech = tech_icbm, so it never shows.
- **Why:** Each of the ten techs in bad_dependency.txt has allow = { always = no }. Nothing grants them: the xref finds no set_technology, history grant or has_tech-based completion. In HOI4 a dependency must be researched, so every tech that lists one is blocked as well.
- **Fix:** For each locked tech, either give it a real definition and a path, or remove the dependency line and attach the dependent to a real parent. Then check each dependent still has a route. Ask Strat which of these techs were meant to be cut.
- **Where:** `toi/common/technologies/bad_dependency.txt:2-60`, `toi/common/technologies/air_techs.txt:1458-1480`, `toi/common/technologies/air_techs.txt:1904-1918`, `toi/common/technologies/air_techs.txt:3477-3488`, `toi/common/technologies/air_techs.txt:4131-4145`, `toi/common/technologies/11_armor.txt:1734-1978`, `toi/common/technologies/00_infantry.txt:6520`, `toi/common/technologies/naval.txt:277`, `toi/common/decisions/_generic_decisions.txt:1486-1489`

### 17-10 · MIO allowed is checked only at game start for every country, so a tag formed later may never get its MIO instance

**Medium** · `tag-dependency` · confirmed

- **Scenario:** The game's docs say allowed is evaluated when the game starts for every country, including countries that do not exist yet. A successor tag formed later (Italy after a unification, Germany after Prussia, a Confederate or Free States tag) that was not in the list at start may have no MIO instance for the rest of the game, even though its trigger would pass later.
- **Why:** The docs say 'allowed is evaluated when starting the game for all countries ... if trigger returns true, an instance of this MIO is created'. The mod has no code that creates MIOs mid-game. Whether a tag formed later gets an instance was not tested.
- **Fix:** Create every MIO that may matter at start and gate it with visible and available (both are re-checked when displayed) on a flag or the owner's tag, as the docs describe. Test a mid-game formed tag in game before writing more MIOs.
- **Where:** `toi/C:/Program Files (x86)/Steam/steamapps/common/Hearts of Iron IV/common/military_industrial_organization/organizations/_documentation.md:35-37`, `toi/common/military_industrial_organization/organizations/ITA_organization.txt:1-12`, `toi/common/military_industrial_organization/organizations/00_generic_organization.txt:14`

### 17-11 · The special projects system is switched off: all six project files are fully commented out, so no project or facility is available

**Medium** · `cleanup` · confirmed

- **Scenario:** A player looks for special projects and finds none. Every project file is commented out (air 1,721 lines, land 2,069, naval 3,336, nuclear 830, radar 85, rocket 1,116). The nuclear, naval, air and land facility buildings are is_buildable = no, so no state can get one. About 1,700 active lines of prototype rewards (land 625, air 363, naval 426, nuclear 209, rocket 77) and 13 specialization lines are never read. Five hidden special_projects_tech techs have allow = { always = no } and no effect completes them. The top bar still has the base game's prototype counter.
- **Why:** No active project definition exists and nothing calls complete_special_project (xref and grep: none). The facility buildings the projects would need are unbuildable, so the system is inert. The reward and specialization files are leftovers.
- **Fix:** Decide whether projects are part of the military plan. If yes, restore a small project set with facilities a state can build, and remove the rest. If no, delete or comment the reward files and the hidden techs, and hide the prototype counter.
- **Where:** `toi/common/special_projects/projects/land_projects.txt:1`, `toi/common/special_projects/projects/naval_projects.txt:1`, `toi/common/special_projects/projects/air_projects.txt:1`, `toi/common/special_projects/projects/nuclear_projects.txt:1`, `toi/common/special_projects/projects/radar_projects.txt:1`, `toi/common/special_projects/projects/rocket_projects.txt:1`, `toi/common/special_projects/prototype_rewards/generic_land_prototype_rewards.txt:1`, `toi/common/special_projects/specialization/specializations.txt:18`, `toi/common/buildings/00_buildings.txt:534-546`, `toi/common/buildings/00_buildings.txt:600`, `toi/common/technologies/special_projects_tech.txt:10-100`, `toi/interface/topbar.gui:596`

### 17-17 · Tech cost base is 2000 against vanilla 110 (about eighteen times), and the research speed floor is doubled to 0.2

**Medium** · `balance-break` · confirmed

- **Scenario:** Every tech's research time scales with BASE_TECH_COST, so the ahead-of-time penalties and focus bonuses are worth far more relative to the base. Whether a 1900 tech takes a very different time from a 1857 tech depends on how large the penalty is, which has not been measured.
- **Why:** The mod's defines override the vanilla table (BASE_TECH_COST 2000 against 110, MIN_RESEARCH_SPEED 0.2 against 0.1). The ahead-of-time penalty uses the same base, so a change to the base also changes what a year gate costs.
- **Fix:** Measure research time for one 1857 and one 1914 tech, with and without a focus bonus, in the sim. Record the chosen base cost and the reason in the research notes.
- **Where:** `toi/common/defines/01_defines.lua:61-62`, `toi/C:/Program Files (x86)/Steam/steamapps/common/Hearts of Iron IV/common/defines/00_defines.lua:713-720`

### 17-4 · Trench warfare is reachable only through Combined Arms, which needs two institution ideas, so some countries can never dig in

**Medium** · `dead-trigger` · confirmed

- **Scenario:** A country that has not adopted both institution_mass_transit and institution_imperialism cannot research land_doctrine_combined_arms. That blocks the only path to trench_warfare (max_dig_in 5, dig_in_speed_factor 0.25). A war that starts before those institutions can end with no trench stalemate for either side, and a country without them has no route around the block.
- **Why:** land_doctrine_combined_arms has an allow block requiring both has_idea lines (AND). trench_warfare has no allow block and is reached only from combined arms (xref: one leads_to_tech = trench_warfare, at line 6348).
- **Fix:** Give trench warfare a second route (for example the infantry or artillery line, or let combined arms accept either idea). Decide with Strat whether a country without the institutions should be able to dig in at all.
- **Where:** `toi/common/technologies/90_land_doctrine.txt:6325-6348`, `toi/common/technologies/90_land_doctrine.txt:6376-6395`

### 17-5 · The 1914 to 1919 tech band adds almost no breakthrough or defence on its own, so a Great War leans on doctrines

**Medium** · `date-gated-tech` · confirmed

- **Scenario:** Summing the stat lines in the tech files by start_year: infantry techs dated 1914 to 1919 (15 of them) add breakthrough 0.01, soft_attack 0.17 and hard_attack 0.15. Artillery 1914 to 1919 has 2 techs with no combat stat. Support adds breakthrough 0.03 and defence 0.10. The 1890 to 1913 infantry band gives breakthrough 0.18 and the 1857 to 1889 band gives 0.51. A war starting in 1914 with normal research gets little from the calendar.
- **Why:** Recomputed with a script over the four files. The 1914 to 1919 figures match the report. The 1857 to 1889 infantry breakthrough is 0.51 by start year (the report said 0.30, probably a narrower band), so the direction holds.
- **Fix:** Put a small named set of Great War tech stats in the 1905 to 1920 band (machine gun lines, trench equipment, gas, heavy artillery, tanks) and check the sums again. Test a 1914 and an 1870 war in the sim with the same army before changing numbers.
- **Where:** `toi/common/technologies/00_infantry.txt:2071`, `toi/common/technologies/00_infantry.txt:5003`, `toi/common/technologies/00_infantry.txt:6974`, `toi/common/technologies/10_artillery.txt:1494`, `toi/common/technologies/11_armor.txt:42`, `toi/common/technologies/11_armor.txt:112`, `toi/common/technologies/01_support.txt:6518`

### 17-6 · Combat experience is one fifth of vanilla in the mod, so a long war gives little army XP and few new doctrines

**Medium** · `balance-break` · confirmed

- **Scenario:** A 1914 to 1918 war gives each division about a fifth of the combat experience a vanilla war would. Doctrines cost army XP (xp_unlock_cost 100 on doctrine_machine_maxim), so a country short of XP can stay at its pre-war doctrine level through the war. Both sides then fight without new doctrines or trench digging.
- **Why:** The mod sets NMilitary.EXPERIENCE_COMBAT_FACTOR to 0.05 (vanilla 0.25). There is no comment explaining the change. Focus and decision army_experience rewards are unchanged.
- **Fix:** Decide whether a long war should unlock doctrines. If yes, raise the factor or give war participants a fixed XP per month. Test the chosen value with a four-year war in the sim.
- **Where:** `toi/common/defines/01_defines.lua:94`, `toi/C:/Program Files (x86)/Steam/steamapps/common/Hearts of Iron IV/common/defines/00_defines.lua:982`, `toi/common/technologies/90_land_doctrine.txt:6291-6300`

### 17-7 · Three combat constants differ from vanilla (engagement width, movement and paratrooper organisation) with no note on the effect

**Medium** · `balance-break` · confirmed

- **Scenario:** ENGAGEMENT_WIDTH_PER_WIDTH is 5.0 (vanilla 2.0), so each unit can engage up to five times its width in enemy units, which changes how many divisions fight at once on a wide front. HOURLY_ORG_MOVEMENT_IMPACT is -0.1 (vanilla -0.2), so units lose organisation half as fast while moving, which favours manoeuvre. PARACHUTE_COMPLETE_ORG is 0.1 (vanilla 0.4).
- **Why:** Only the mod's defines file changes these values. The mod's own comments show the vanilla numbers (for example '--2' and '-- 0.4') but not the reason for the change, and none of the mod's combat docs records it. The effect was not tested in the sim or in game.
- **Fix:** Record the reason next to each value. Run a fixed three-division-per-side scenario at 2.0 and 5.0 for width, and at both org impacts, and report the stalemate rate before settling the numbers.
- **Where:** `toi/common/defines/01_defines.lua:75`, `toi/common/defines/01_defines.lua:77`, `toi/common/defines/01_defines.lua:78`, `toi/C:/Program Files (x86)/Steam/steamapps/common/Hearts of Iron IV/common/defines/00_defines.lua:812`

### 17-8 · AI tech weights are dated by hand in hundreds of places, so the AI researches on a calendar; the AI's war factor is 1.875

**Medium** · `ai-rail` · confirmed

- **Scenario:** Counting ai_will_do lines: 00_infantry has 272 date comparisons and 135 has_war weights, 11_armor 256 and 307, 10_artillery 218 and 77, MTG_naval 194 and 209, aviation 125 date comparisons and no war weights. Example: tech_early_battery_machine_guns gives the AI factor 0.1 when date < 1865.1.1 (inside a factor-16 block), so the AI almost never takes it before 1865 whatever happens. An AI at war gets factor 1.875 on infantry techs. A war brought earlier by a player or an event does not move the AI's research.
- **Why:** The weights in ai_will_do carry the research timing. The generic research plan file holds only tech_weight_fix_plz, which is always = no, so the AI's real steering is these ai_will_do weights.
- **Fix:** Replace the date factors with weights from state: has_war, the country's tech tier, the world's tech tier and the doctrine need. Keep a date factor only as a floor where history needs it, and test the AI's first 20 picks in a non-historical start in the sim.
- **Where:** `toi/common/technologies/00_infantry.txt:157`, `toi/common/technologies/00_infantry.txt:7954-7960`, `toi/common/technologies/00_infantry.txt:7990`, `toi/common/technologies/11_armor.txt:1`, `toi/common/technologies/90_land_doctrine.txt:120`, `toi/common/ai_strategy_plans/eoanbr_generic_research_strategy_plans.txt:1-12`

### 17-9 · Great Powers and the German and Italian unifiers get no generic tank, infantry or artillery manufacturer; Prussia keeps tanks

**Medium** · `tag-dependency` · confirmed

- **Scenario:** generic_tank_organization excludes ENG, FRA, GER, SOV, USA, JAP, ITA, BEL, CZE, ROM, PIE, TUS, PAP and NSC. generic_artillery and generic_infantry_equipment exclude the same big powers. The MIOs written for GER and ITA are only GER_Krupp (always = no) and three ITA organisations that open only for PIE, TUS, PAP and NSC. So ENG, FRA, GER, SOV, USA, JAP and ITA get no generic tank, infantry or artillery MIO. Prussia is not excluded, and a German unification under GER leaves it without one.
- **Why:** The generic allowed blocks are long NOT lists of tags, and the per-country files that could fill the gap are always = no or limited to unification tags. The other generic tank archetypes (infantry tank, mobile, medium, heavy) are always = no archetypes, so they do not fill it either. The debug organisations are visible only with a debug flag.
- **Fix:** Confirm with Strat whether the big powers should have no design MIO. If not, write their MIOs with allowed by tag and flag, and make the GER and ITA gates depend on a country flag or the formed tag, not the starting tag. Keep the generic allowed lists but stop excluding a tag that has its own MIO.
- **Where:** `toi/common/military_industrial_organization/organizations/00_generic_organization.txt:14-20`, `toi/common/military_industrial_organization/organizations/00_generic_organization.txt:6317-6321`, `toi/common/military_industrial_organization/organizations/00_generic_organization.txt:6690-6695`, `toi/common/military_industrial_organization/organizations/GER_organization.txt:74-80`, `toi/common/military_industrial_organization/organizations/ITA_organization.txt:1-12`

### 17-12 · All air, paratrooper, nuclear and infiltration raid definitions are commented out, so the game has no raid operations

**Low** · `cleanup` · confirmed

- **Scenario:** The raid categories are loaded (17 active lines in a 37-line file) but none of the raids they would hold are, so a player finds no raid operations.
- **Why:** Each raid file has zero active lines (air_raids.txt, air_raids_custom.txt, nuclear_raids.txt, paratrooper_raids.txt, paratrooper_raids_custom.txt). land_infiltration_custom.txt is empty.
- **Fix:** Decide whether raids are in the military plan. If not, leave the categories file (harmless) and note that raids are off. If yes, rebuild the raids on the tech and doctrine gates in 17-3.
- **Where:** `toi/common/raids/air_raids.txt:1-23`, `toi/common/raids/air_raids_custom.txt:624`, `toi/common/raids/nuclear_raids.txt:1`, `toi/common/raids/paratrooper_raids.txt:35`, `toi/common/raids/paratrooper_raids_custom.txt:17`, `toi/common/raids/land_infiltration_custom.txt:1`, `toi/common/raids/categories/raid_categories.txt:1`

### 17-13 · A dead AI research plan and four template MIOs still load, all gated off by always = no

**Low** · `cleanup` · confirmed

- **Scenario:** tech_weight_fix_plz is a research plan whose allowed and enable are always = no. Its name is a leftover note, and its weights (cat_small_arms_techs 1000 and others) never apply, so a reader may think the AI is steered by it. The MIO templates in mio.txt (my_custom_mio, my_mio_with_include, my_capital_ship_mio, my_task_decrease_mio) are examples; each is always = no, and my_mio_with_include gets the same gate by including my_custom_mio.
- **Why:** Both blocks are gated off, so they do nothing at runtime, but they are still parsed and still confuse people reading the military code.
- **Fix:** Delete tech_weight_fix_plz and mio.txt, or move them to a documentation folder that is not loaded. Keep the template in the docs, since the MIO docs refer to it.
- **Where:** `toi/common/ai_strategy_plans/eoanbr_generic_research_strategy_plans.txt:1-12`, `toi/common/military_industrial_organization/organizations/mio.txt:1-6`, `toi/common/military_industrial_organization/organizations/mio.txt:194-195`, `toi/common/military_industrial_organization/organizations/mio.txt:222-226`, `toi/common/military_industrial_organization/organizations/mio.txt:248-252`

### 17-16 · Military content depends on which DLCs a player owns, so the generic MIO set differs between players

**Low** · `unguarded-assumption` · confirmed

- **Scenario:** The generic tank MIO excludes Poland when Poland: United and Ready or No Step Back is owned, and the infantry MIO changes with La Resistance and Man the Guns. A player without a DLC gets a different MIO set, so balance comparisons across players are not like for like.
- **Why:** The generic MIO file has 57 has_dlc lines (the report said 47), and the plane modules and ship files have more. Vanilla works the same way, so this is a choice to record, not a defect.
- **Fix:** Write down which content is DLC-only and check the mod with each DLC missing. Consider an explicit mod rule for each DLC-gated MIO.
- **Where:** `toi/common/military_industrial_organization/organizations/00_generic_organization.txt:14-30`, `toi/common/military_industrial_organization/organizations/00_generic_organization.txt:6690`, `toi/common/units/equipment/modules/0_plane_modules.txt:3`

### 17-18 · The British focus bonus for machine gun techs targets cat_machine_gun_arms_techs, which no tech carries, so it never applies

**Low** · `dead-trigger` · confirmed

- **Scenario:** ENG_focus_* grants add_tech_bonus = { bonus = 0.5 uses = 1 category = cat_machine_gun_arms_techs }. The machine gun techs (tech_early_battery_machine_guns and the line after it) carry cat_small_arms_techs, cat_industrialization_infantry_techs and cat_medium_arms_techs instead. The bonus is stored and never applied to a machine gun tech.
- **Why:** No tech in technologies/*.txt lists cat_machine_gun_arms_techs (grep: 0). The name appears in technology_tags/00_technology.txt, which only lists valid category names, not members. So the bonus has no target.
- **Fix:** Change the focus to cat_small_arms_techs or add the category to the machine gun techs, and check add_tech_bonus categories against the tech categories.
- **Where:** `toi/common/national_focus/uk.txt:1716`, `toi/common/technologies/00_infantry.txt:7918`, `toi/common/technology_tags/00_technology.txt:428`

### 17-2 · 19 path links in the land, naval, air and infantry trees point at tech ids that are not defined, so each line ends there

**Low** · `dead-trigger` · confirmed

- **Scenario:** The path from a researched tech points at, for example, tech_naval_1910_heavy_cruiser, tech_Better_Siege_Engines or rocket_artillery1. No tech with that id exists in an active file, so the planned next step never appears and the line stops there. The two commented-out definitions (10_artillery.txt:4604 and 5331) show the content was cut, not lost.
- **Why:** path = { leads_to_tech = X } is a tree link for display and the next step. It is not a research requirement. The xref finds only the path line for each target, and no tech lists these ids in dependencies, so no other tech is blocked.
- **Fix:** Add the missing definitions or delete the path lines. Add a parse check that fails when a leads_to_tech or dependency id has no definition; that would catch all 19.
- **Where:** `toi/common/technologies/naval.txt:1835`, `toi/common/technologies/10_artillery.txt:1744`, `toi/common/technologies/10_artillery.txt:2798`, `toi/common/technologies/10_artillery.txt:3353`, `toi/common/technologies/00_infantry.txt:4819`, `toi/common/technologies/11_armor.txt:6056`, `toi/common/technologies/MTG_naval.txt:161`, `toi/common/technologies/MTG_naval.txt:1593`, `toi/common/technologies/MTG_naval.txt:4839`, `toi/common/technologies/naval_support.txt:655`, `toi/common/technologies/60_projects.txt:590`, `toi/common/technologies/aviation.txt:114`

### Works well here

- **Hidden completion techs turn the Victorian doctrine prerequisites into an AND gate that cannot be skipped by events:** The hidden tech has allow = { always = no }, so only set_technology can complete it. The xref shows its callers are the on_research_complete effect and the dependencies lines. `toi/common/technologies/90_land_doctrine.txt:442`
- **Focuses and decisions use add_tech_bonus about 1,330 times, a catch-up lever for military categories:** add_tech_bonus appears 1,332 times in the mod (mostly with bonus), and ahead_reduction 43 times. These are the existing means to shorten a research gate. `toi/common/national_focus/uk.txt:1658`
- **The land doctrine tree has no calendar gate in its unlock rules; only tribal_tatics has a start year (1400):** The allow blocks in 90_land_doctrine.txt have no date (checked: none of the active allow blocks contains a date). The doctrine subdoctrine and track files have no date checks. Dates do appear in ai_will_do weights (about 135 date lines), which is where the AI's calendar comes from (see 17-8). `toi/common/technologies/90_land_doctrine.txt:9`


## Whole-mod script check

### 20-1 · Government changes fire eoanbr_government_events.1, which is not defined anywhere, so the government-change notice never shows

**Medium** · `dead-trigger` · confirmed

- **Scenario:** A country changes government through one of these effects. The event it fires has no definition, so the player gets no notice, and any follow-up in that event does not run. There are 11 fire sites in the mod.
- **Why:** country_event = eoanbr_government_events.1 has no definition in events/ or common/ (xref: 11 callers, 0 definitions). In HOI4 a fire of an undefined event id is a logged no-op, not a crash.
- **Fix:** Define the event or point the call at the existing government-change event, and add the id to the static check so it fails the build.
- **Where:** `toi/common/scripted_effects/_internal_politics_defines.txt:1441`, `toi/common/scripted_effects/_internal_politics_defines.txt:1495`, `toi/common/scripted_effects/_internal_politics_defines.txt:1577`

### 20-17 · Austria's army reform plans focus gets AI weight 0 when historical focus is on, so the AI avoids it on the historical path

**Medium** · `ai-rail` · confirmed

- **Scenario:** With historical focus on (the default), the factor = 0 modifier applies and the AI never picks the army reform focus. With history off the AI picks it at weight 200.
- **Why:** ai_will_do has base = 200 and a modifier with factor = 0 when is_historical_focus_on = yes. The weight is multiplied by zero on the historical path.
- **Fix:** Check the intent. Either remove the zeroing modifier so the AI takes the historical focus, or comment that the history-on zero is deliberate.
- **Where:** `toi/common/national_focus/austrianempire.txt:1762-1790`

### 20-2 · Civil War events fire 14 undefined event ids, including acw_buchanan.1 and acw_news.10, so parts of those branches never show

**Medium** · `dead-trigger` · confirmed

- **Scenario:** The USA sets USA_BuchananElected and fires acw_buchanan.1 with 21 days' delay. No event with that id exists, so that follow-up event never shows. acw_news.10 is fired twice in the Trent-affair options, and nothing defines it. The other undefined ids (acw.5, acw.6, acw.46, acw.52, acw.53, acw_douglas_news.1, csa.10 and others) are fired the same way.
- **Why:** A fire of an undefined event id is a logged no-op: the event is skipped and the game keeps going. The Buchanan branch's other events (for example usa_slavery_debate.101) still fire, so only the named follow-up is lost. Counted 18 fire sites across 14 distinct ids.
- **Fix:** Restore or rename the definitions, or remove the fires. Check that each affected branch (Buchanan, the Trent affair options) still has an outcome.
- **Where:** `toi/events/eoanbr_acw_events.txt:843`, `toi/events/eoanbr_acw_events.txt:5739`, `toi/events/eoanbr_acw_events.txt:5764`, `toi/events/eoanbr_acw_events.txt:10929-10932`, `toi/events/eoanbr_acw_events.txt:11676-11717`, `toi/events/eoanbr_acw_events.txt:13593`, `toi/events/eoanbr_csa_events.txt:10939`

### 20-23 · common/characters/CIR.txt is missing one closing brace (21 opening, 20 closing), so the characters block never closes

**Medium** · `crash-risk` · confirmed

- **Scenario:** The characters block opens on line 1 and is never closed; the file ends at depth 1. The parser may fail on the file, which would drop the CIR leaders.
- **Why:** A line-by-line brace trace: each leader closes to depth 1, and line 76 ends at depth 1, so the final closing brace is missing.
- **Fix:** Add the missing closing brace at the end of the file and check the CIR leaders in game.
- **Where:** `toi/common/characters/CIR.txt:1-76`

### 20-24 · history/units/URC_1857-alt.txt has 8 opening and 6 closing braces, so its units may not load

**Medium** · `crash-risk` · confirmed

- **Scenario:** The alternate 1857 Urals and Russian unit history is not closed, so its units may not load in a game that uses it.
- **Why:** A line-by-line brace trace shows a stray '{' on line 28, inside the third division block (opened at line 23). Line 29 closes it, which leaves the division and the units block (opened at line 9) both unclosed at the end of the file.
- **Fix:** Delete the stray '{' on line 28 and add the two missing closing braces at the end of the file, then reload the 1857 alternate file.
- **Where:** `toi/history/units/URC_1857-alt.txt:9`, `toi/history/units/URC_1857-alt.txt:23-29`

### 20-30 · About 900 of 7,335 triggered-only events have no caller, and 132 event ids are fired but never defined

**Medium** · `dead-trigger` · confirmed

- **Scenario:** Most undefined fire ids come from a few files: Greenland (56 sites), Greece (31), the Civil War events (18), British politics (11) and the KDE effects (8). A fired id with no definition is a logged no-op. The 897 triggered-only events with no caller include 116 of 117 in _eoanbsys_parliament.txt, 64 of 369 in eoanbr_usa_events.txt and 48 of 297 in NA_B_ASA_Events.txt.
- **Why:** The report said 0 triggered-only events had no fire site and 255 undefined ids. The rule was wrong: an event with a trigger or MTTH fires by itself and needs no caller, so only triggered-only events are counted. The 897 count (of 7,335 triggered-only events) comes from orphans.py, which matches any mention of the id. The undefined-id count (132 ids, about 250 sites) comes from a re-scan that handles both the block form and the bare form (country_event = id).
- **Fix:** Add a build check that every fired id is defined, starting with the five files above. Review the 897 triggered-only events that no file calls, starting with the parliament file.
- **Where:** `toi/events/_eoanbsys_parliament.txt:1-120`, `toi/common/national_focus/greece_reforming_byzantium.txt:52`, `toi/common/national_focus/NA_B_grl_reconstruction_ft.txt:32`, `toi/common/scripted_effects/_internal_politics_defines.txt:1441`

### 20-7 · The USA's native diplomacy focus cannot start during a war with the CSA and has no bypass; four focuses need it

**Medium** · `soft-lock` · confirmed

- **Scenario:** Gilded-age USA is at war with the CSA. USA_diplomacy_natives is unavailable and cannot be started, so the four focuses that list it as a prerequisite cannot open while the war lasts. Seven more focuses sit beside it in the tree (relative_position_id), which does not block them.
- **Why:** available = { NOT = { has_war_with = CSA } } and no bypass. The second NOT (has_war_with = USA) is a no-op, since a country is never at war with itself. Wars end by capitulation, so this is a stall for as long as the war lasts, not a permanent one.
- **Fix:** Add a bypass for the war case, or let the four dependents accept a second route. Remove the no-op NOT.
- **Where:** `toi/common/national_focus/usa_gilded_age_base_ft.txt:717-730`, `toi/common/national_focus/usa_gilded_age_base_ft.txt:854`, `toi/common/national_focus/usa_gilded_age_base_ft.txt:923`, `toi/common/national_focus/usa_gilded_age_base_ft.txt:992`, `toi/common/national_focus/usa_gilded_age_base_ft.txt:1061`

### 20-9 · Arab events in the Arab tree fire only inside short date windows (arab_events.37 in 1862-1870, arab_events.74 in 1897-1900)

**Medium** · `date-window` · confirmed

- **Scenario:** A country that has not reached the Arab event's conditions by 1870 never gets arab_events.37 (Aden's expansion into Hadhramaut). arab_events.74 (the Anglo-Zanzibar war) fires only between 1897.8.27 and 1900.1.1.
- **Why:** arab_events.37 has trigger date > 1862.01.01 and date < 1870.01.01 with a 60-day mean time to happen. arab_events.74 has the 1897 to 1900 window. Narrow windows with a random chance give events that happen only in a few years.
- **Fix:** Gate on a cause (state, flag or war), keeping the date as a soft weight, or let the window reopen from a national event.
- **Where:** `toi/events/eoanbr_arab_events.txt:1697-1710`, `toi/events/eoanbr_arab_events.txt:3204`, `toi/events/eoanbr_arab_events.txt:3335-3350`

### 20-11 · About 140 declare-war targets have no scripted peace, annex or puppet of the same target, so a war against them can stall

**Medium** · `forever-war` · needs a test

- **Scenario:** A war starts and there is no scripted way to end it with that target. HOI4 capitulation can still end it, so this is a stalemate risk, not a sure forever war. Most likely where the two sides are far apart (sea, Africa, South America).
- **Why:** The mod has 504 active declare_war_on lines, across about 137 distinct target expressions (including PREV and FROM). The report's 149 sites was not reproduced. Target matching is loose: any white_peace, annex or puppet naming the target counts as an end, and the declarer is not checked.
- **Fix:** For each target, check the war can end by capitulation or by a scripted white peace at a set date. Keep debug decisions out of release builds.
- **What was checked:** Counts corrected: 504 lines (86 in Sokoto), about 137 targets. The ending depends on engine capitulation, so unsure.
- **Where:** `toi/common/scripted_effects/eoanbr_sokoto_effects.txt:205`, `toi/events/eoanbr_csa_events.txt:4070`, `toi/common/decisions/_debug_decisions.txt:72`

### 20-12 · Many annex and puppet effects have no country_exists guard in their own block, so they can run on a country already gone

**Medium** · `unguarded-assumption` · needs a test

- **Scenario:** An annex runs on a target that is already gone, or never existed in this game. The effect either does nothing or hits an unexpected country. Example: NVS (Nova Scotia) is annexed in britishcanada.6, reached from britishcanada.5 option a without a guard inside britishcanada.6.
- **Why:** The guard search looks only at the enclosing limit, trigger, available, visible, allowed or potential blocks. The caller britishcanada.5 was not checked for an NVS guard, and the annex sites total 336 active annex_country lines.
- **Fix:** Put country_exists = X before each annex and puppet, or move the common ones into one wrapper that checks.
- **What was checked:** Caller guard not read. Impact depends on how the engine handles annexing a missing country, so unsure.
- **Where:** `toi/events/eoanbr_british_colonies_events.txt:213-237`, `toi/events/eoanbr_british_colonies_events.txt:189`, `toi/events/eoanbr_britain_events.txt:3467`

### 20-18 · Many AI weights and events branch on is_historical_focus_on, so AI behaviour follows the historical path in those places

**Medium** · `ai-rail` · needs a test

- **Scenario:** A historical AI follows the rails, and an off-history AI has different weights. Where a weight is only non-zero on the historical path, the AI never takes the focus off-script; where it is zeroed on the historical path, the AI avoids history.
- **Why:** is_historical_focus_on appears 1,660 times in 129 files (863 in national focus, 567 in events, 171 in decisions). The report's 285 counts only AI weight blocks with a zeroing or history-only modifier, and that subset was not re-run. Reachability was not checked.
- **Fix:** Review the subset by hand. Keep the deliberate weights, and move the rest to a weight that does not depend on history.
- **What was checked:** Total usage counted; subset not reproduced.
- **Where:** `toi/common/national_focus/baden.txt:2000`, `toi/common/national_focus/prussia.txt:1083`, `toi/common/decisions/eoanb_ENG_decisions.txt:645`

### 20-21 · Startup opinion modifiers for rival and most-favoured countries may fail with 'Invalid Scope' (the log evidence is gone)

**Medium** · `unguarded-assumption` · needs a test

- **Scenario:** At game start the rival and most-favoured opinion modifiers may not be applied, if the scope inside var:rival_country or var:most_favoured_country is not a country.
- **Why:** The code runs ROOT = { add_opinion_modifier } inside var:rival_country = { }. The current error.log (written 17:04 today) no longer holds the 111 and 87 'Invalid Scope' hits the report quoted, so they cannot be confirmed. Whether the variables hold a country is an in-game question.
- **Fix:** Check what rival_country and most_favoured_country hold; if they are tags, use the country scope from the tag. Re-run and confirm the errors stop.
- **What was checked:** The error evidence is gone from the log; a fresh start is needed to test.
- **Where:** `toi/common/on_actions/_eoanbr_constants_on_startup.txt:55-63`

### 20-8 · Focuses whose requirements can become false (owns, controls, war, tag, government, date) with no bypass can stall

**Medium** · `soft-lock` · needs a test

- **Scenario:** When a requirement stops holding (a state is lost, a war starts or ends, the government changes), the focus stops being available, and nothing else in the tree offers a way round. Those focused on by others are the most important to fix.
- **Why:** The 352 count comes from a scanner that reads only the AND level of available and treats bypass as the only fix. The mod has 11,195 focus and shared_focus blocks and 812 'bypass =' lines, so a focus without a bypass is common; the 352 figure is a subset chosen by the scanner's rules, which were not re-run.
- **Fix:** Add a bypass to focuses that depend on a state, war or government the player may not control, starting with the 247 that are prerequisites, after the scanner is re-run with its rules written down.
- **What was checked:** Not re-counted. The bypass total (812) and focus total (11,195) were counted here.
- **Where:** `toi/common/national_focus/mex_vic_imperial_ft.txt:85`, `toi/common/national_focus/saxony.txt:212`, `toi/common/national_focus/spr_6dy_ft.txt:2823`

### 20-10 · Six events close at a fixed date (only an upper date bound), and most date-gated events only open at one date

**Low** · `date-window` · confirmed

- **Scenario:** An event that closes at a date (only an upper date limit) can never fire after that date. Six events have only an upper date bound; 110 have both bounds (a window); the rest have only a lower bound and stay possible.
- **Why:** A re-count of the date triggers in events/*.txt gives 6 closing-only, 110 windowed and 538 opening-only event triggers. The report's 126 and 189 split was not reproduced. The Baltic file itself does not show a closing window on its first event.
- **Fix:** For each event that closes, list the causes that should keep it alive and move the date to the MTTH weight.
- **Where:** `toi/events/eoanbr_baltic_events.txt:1-12`

### 20-16 · The company id allocator can hand out ids above its 10,000 cap when every id is in use, because its loop does not stop there

**Low** · `crash-risk` · confirmed

- **Scenario:** When all company ids from 1 to 10,000 are used, the allocator's while loop moves past 10,000 and returns the first id with no company_hq_state. Ids 10,001 to 10,500 are not used by companies, so the loop ends there and the id breaks the documented range (government ids are above 10,500).
- **Why:** The reset to 1 happens before the loop, and the loop only adds 1 while the id is in use. It cannot run forever because the unused ids above 10,000 are free. The risk is a broken id range, not a hang.
- **Fix:** Stop the loop at 10,000 and make the call fail when no id is free, so a caller never gets an id outside 1 to 10,000.
- **Where:** `toi/common/scripted_effects/_economy_companies.txt:85-95`

### 20-20 · Zone B's Spain category checks the tag SPA, which the mod does not define, so the Spanish category never applies

**Low** · `tag-dependency` · confirmed

- **Scenario:** The category check original_tag = SPA never matches, so Spain's Zone B category is never applied and a default is used. The mod's Spain is SPR.
- **Why:** No definition or alias of SPA exists in country_tags or country_tag_aliases (grep found none). The count of 79 unknown tags was not re-run; the SPA example was checked.
- **Fix:** Replace SPA, GLC and the rest with mod tags (SPR and so on), or add them as aliases where the intent is clear.
- **Where:** `toi/common/decisions/categories/_eoanb_Zone_B_decision_categories.txt:44-50`, `toi/common/intelligence_agencies/00_intelligence_agencies.txt:203`, `toi/common/decisions/eoanb_KNS_decisions.txt:108`

### 20-25 · The economy screens' context_type token fails to parse, so a diplomatic gift window in the economy GUI is skipped

**Low** · `cleanup` · confirmed

- **Scenario:** The send_credit_gift_gui block in the economy screens has an unexpected context_type token. The game skips it with an error.
- **Why:** The current error.log reports 'Unexpected token: context_type, near line: 2596' in economy_and_demographics.txt. The train database error is not in this mod: the log path gfx/train_gfx_database/NSB_generic.txt (lines 385 and 631, GER and ITA) does not exist in the mod folder, so it comes from another source.
- **Fix:** Fix or remove the context_type token in the GUI. Leave the train database to whoever owns that file, and find where it is loaded from.
- **Where:** `toi/common/scripted_guis/economy_and_demographics.txt:2596`, `toi/C:/Users/white/Documents/Paradox Interactive/Hearts of Iron IV/logs/error.log (line 154)`

### 20-3 · Greek Byzantium-reform focus completions fire gre_placeholder.1, which is not defined (31 sites), so they change nothing

**Low** · `dead-trigger` · confirmed

- **Scenario:** Greek focus completions in the Byzantium reform tree fire the placeholder reward. The completion does nothing beyond marking the focus done, so the chain looks finished but nothing changes.
- **Why:** country_event = gre_placeholder.1 (bare form, 31 sites) has no definition. The lines are marked '### Placeholder', so the content was left unfinished on purpose. An undefined fire is a logged no-op.
- **Fix:** Write the real completion effects for each focus, or remove the placeholder calls until the content exists.
- **Where:** `toi/common/national_focus/greece_reforming_byzantium.txt:52`, `toi/common/national_focus/greece_reforming_byzantium.txt:67`, `toi/common/national_focus/greece_reforming_byzantium.txt:85`, `toi/common/national_focus/greece_reforming_byzantium.txt:103`

### 20-4 · Greenland reconstruction focus completions fire glr_placeholder.1, which is not defined (56 sites), so the tree gives no effect

**Low** · `dead-trigger` · confirmed

- **Scenario:** Each Greenland focus completion fires an undefined placeholder. Nothing breaks, but the tree gives no effect.
- **Why:** The file's own note says the glr_placeholder reward is a placeholder, not the real reward. xref finds 56 callers and no definition.
- **Fix:** Replace with real effects or a deliberate empty effect. Keep the list in the placeholder note.
- **Where:** `toi/common/national_focus/NA_B_grl_reconstruction_ft.txt:1-8`, `toi/common/national_focus/NA_B_grl_reconstruction_ft.txt:32`, `toi/common/national_focus/NA_B_grl_reconstruction_ft.txt:47`, `toi/common/national_focus/NA_B_grl_reconstruction_ft.txt:68`

### 20-5 · Canadian decisions and history complete or unlock CAN_Prime_Minister, a national focus that is commented out of the Canadian tree

**Low** · `dead-trigger` · confirmed

- **Scenario:** A Canadian confederation decision completes a focus that does not exist. The history file also unlocks it at start, so the tree expects a focus that is not there.
- **Why:** complete_national_focus names a focus id with no definition; the only definition in can_vic_ft.txt is commented out (line 2591). The history unlock_national_focus names the same missing id.
- **Fix:** Restore the focus in the Canadian tree, or change the decisions and the history unlock to the real one.
- **Where:** `toi/common/decisions/eoanb_CAN_decisions.txt:106`, `toi/common/decisions/eoanb_CAN_decisions.txt:235`, `toi/common/national_focus/can_vic_ft.txt:2591`, `toi/history/countries/CAN - Canada.txt:189`

### 20-13 · 59 start_civil_war sites have no check on free dynamic tags or an existing civil war

**Low** · `crash-risk` · needs a test

- **Scenario:** A civil war starts when no free dynamic tag is left, or when the country is already in a civil war. The engine's behaviour in that case is the question.
- **Why:** A count of sites only. The scanner does not see the dynamic tag pool or the target's civil-war state.
- **Fix:** Confirm the dynamic tag pool size (zz_dynamic_countries.txt) and add a has_civil_war = no guard at each site.
- **What was checked:** Nothing checked beyond the two sites; engine behaviour is unknown.
- **Where:** `toi/common/bop/CSA.txt:34`, `toi/common/bop/ITA.txt:110`

### 20-19 · Some has_government ladders in decisions have no else, so a few ideology groups get nothing from them

**Low** · `politics-assumption` · needs a test

- **Scenario:** A decision branches on the ideology group and has no else. Some groups do nothing on that path. Some of these are intended (only one ideology uses the decision).
- **Why:** A scanner count (46 ladders, 484 single ifs) that was not re-run. Whether each is intended needs the designer.
- **Fix:** Add an else that gives the uncovered groups the default effect, or note that the decision is for one ideology.
- **What was checked:** Counts and intent not checked.
- **Where:** `toi/common/decisions/_foreign_influence.txt:327`, `toi/common/decisions/_foreign_influence.txt:719`, `toi/common/decisions/eoanb_BAD_decisions.txt:864`

### 20-29 · Flags are set with no reader and read with no setter in many places; exact-name checks flag hundreds, but many are false alarms

**Low** · `cleanup` · needs a test

- **Scenario:** Flags that are set and never read keep state around; flags that are read and never set are checks that cannot succeed. The scanner ignores dynamic names, localisation and gui text, so many of these are false.
- **Why:** A whole-mod exact-name match. The counts were not re-run. The earlier ACW flag example (ACW_Civil_War_Avoided) is a real mismatch, but the counts include dynamic names the scanner cannot see.
- **Fix:** Run the flag list through a grep of the whole mod, including localisation, before removing anything.
- **What was checked:** Counts not reproduced; the method's limits are the main point.
- **Where:** `toi/common/national_focus/_RCE_oceania_generic_tree.txt:2745`, `toi/common/decisions/eoanb_USA_acw_decisions.txt:365`

### 20-6 · Achievement checks has_government = Fundamentalism with a capital F, which may never match the ideology group fundamentalism

**Low** · `dead-trigger` · needs a test

- **Scenario:** A player builds a fundamentalist government and the achievement does not unlock, if the game matches the group name case-sensitively.
- **Why:** The group is defined as fundamentalism (lower case) in 00_ideologies.txt:327. Whether has_government compares names case-sensitively is an engine detail that the files cannot show.
- **Fix:** Change to has_government = fundamentalism. Test in game with a fundamentalist country.
- **What was checked:** Confidence is unsure because the case rule of has_government is not in the docs checked.
- **Where:** `toi/common/achievements/EoaNBR_achievements.txt:1065-1068`, `toi/common/ideologies/00_ideologies.txt:327`

### Works well here

- **Focus trees use 'bypass' blocks in 812 places, so most focuses have a route to skip them; the exceptions are the ones in 20-8:** Counted in common/national_focus: 812 'bypass =' lines and 3 bypass_if_unavailable lines, out of about 11,195 focus and shared_focus blocks. The per-focus share is lower than the report's framing suggests, which is why 20-8 needs a proper scan. `toi/common/national_focus/NA_B_asa_reconstruction_ft.txt:1173`
- **Company ids are capped and the cap is written next to the id allocator, so a company id can be passed straight as a financier:** The comment and the cap in allocate_company_number make the id contract explicit. The loop gap is in 20-16. `toi/common/scripted_effects/_economy_companies.txt:76-95`
