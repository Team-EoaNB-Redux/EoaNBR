# Economy Documenation
### Written by Strat
This file contains the documenation for the various effects, triggers, and modifiers.

Attempting to use an effect or a trigger in the wrong scope may result in anything from weird results to breaking the system. Please don't do that.

Presume by default that tooltips are done for you. Also that all temp-variables that get used in one of these scripted effects below get set to 0 after firing the effect.

The location of (almost all of) these effects, triggers, and modifiers are under: <br>
`common/scripted_effects/_economy_effects_documentation.txt`
<br>
`common/scripted_triggers/_economy_triggers_documentation.txt`
<br>
`common/modifier_definitions/00_economy_modifiers.txt`

## Effects
A list of effects that can be used in events, focus tree completion rewards, decision completion effects, and many other places.
<table>
    <tr>
        <th>Name</th>
        <th>Parameters</th>
        <th>Examples</th>
        <th>Description</th>
        <th>Notes</th>
        <th>Scope</th>
    </tr>
    <tr>
        <td> inherit_economy - NOT IMPLEMENTED</td>
        <td> <code> scope_temp = SCOPE </code> <br> (Optional) Which scope to copy. Default is PREV <br> <code> replace_temp = 0/1 </code> <br> (Optional) Whether to replace to simply add. Default is replace. Non-zero values simply add. </td>
        <td> <code> set_temp_variable = { scope_temp = GER } <br> inherit_economy = yes </code> </td>
        <td> Adds/Replaces all of the relavant country-level economic data (like debt and GDP graphs) as well as building/project construction to the currently scoped country.</td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> start_famine </td>
        <td> <code> x_temp = float </code> <br> How bad the famine is, from 0 to 1. 0.25 is about as bad as Ireland in the 1840s. </td>
        <td> <code> 113 = { set_temp_variable = { x_temp = 0.25 } start_famine = yes } </code> </td>
        <td> Starts a famine in a state. It kills up to 1% of peasants and workers a month (at 1), and fades by 0.05 a month. </td>
        <td> Famines also start by themselves where peasants are very poor. </td>
        <td> State </td>
    </tr>
    <tr>
        <td> add_hardship </td>
        <td> <code> x_temp = float </code> <br> How much to add, from 0 to 1, or to take away. At 1 it's as bad as Ireland after the Great Famine. </td>
        <td> <code> 113 = { set_temp_variable = { x_temp = 0.3 } add_hardship = yes } </code> </td>
        <td> Makes more people leave a state for other states and other countries, peasants included. It fades by 0.04 a year. </td>
        <td> Famines add to it by themselves. </td>
        <td> State </td>
    </tr>
    <tr>
        <td> economic_crisis_shock </td>
        <td> shock_temp <br> crisis_cause_temp (optional) <br> crisis_quiet_temp (optional) </td>
        <td> <code> hidden_effect = { set_temp_variable = { shock_temp = 60 } economic_crisis_shock = yes } </code> </td>
        <td> Something shakes the economy. How bad the crisis gets is the shock (0 to 100, 70 is the Panic of 1857) times the country's weaknesses. </td>
        <td> A sound economy barely feels one, so you don't have to check anything first. <code> crisis_quiet_temp = 1 </code> if your own event tells the player. When to use it: Vision/world_systems_design.md, section 10. </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> economic_crisis_ease </td>
        <td> ease_temp </td>
        <td> <code> set_temp_variable = { ease_temp = 5 } economic_crisis_ease = yes </code> </td>
        <td> Takes points of severity (0 to 100) off a crisis. Negative makes it worse. </td>
        <td> Has its own tooltip. Does nothing without a crisis. Ask with <code> has_economic_crisis </code> or <code> has_severe_economic_crisis </code>. </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> economy_mania_start </td>
        <td> mania_temp <br> mania_months_temp </td>
        <td> <code> hidden_effect = { set_temp_variable = { mania_temp = 60 } set_temp_variable = { mania_months_temp = 18 } economy_mania_start = yes } </code> </td>
        <td> Investors get carried away: they borrow more, and share prices rise far above what companies are worth. </td>
        <td> That's what crises grow from. A strong one may end in a crash by itself. Nothing happens during a crisis. </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> slavery_abolish </td>
        <td>  </td>
        <td> <code> slavery_abolish = yes </code> </td>
        <td> Bans slavery: replaces the country's slavery law with Slavery Banned. </td>
        <td> Everyone is free at the next monthly update. The old <code> usa_slavery_law </code> idea does nothing in the economy, so call this wherever content ends slavery. </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> state_slavery_end <br> state_slavery_allow </td>
        <td>  </td>
        <td> <code> 383 = { state_slavery_end = yes } </code> </td>
        <td> Makes a state a Free State: its slaves are freed, and nobody can be enslaved there whatever its country's law says. <code> state_slavery_allow </code> undoes it, without enslaving anyone. </td>
        <td> In history files, set <code> free_state = 1 </code> instead. </td>
        <td> State </td>
    </tr>
    <tr>
        <td> add_state_homeland <br> remove_state_homeland </td>
        <td> <code> type_temp = token:culture_x </code> </td>
        <td> <code> 113 = { set_temp_variable = { type_temp = token:culture_irish } add_state_homeland = yes } </code> </td>
        <td> Makes a state a homeland of a culture, or stops it being one. A culture never assimilates in its homeland. </td>
        <td> The starting homelands are in <code>redux-eco-sim/tools/homelands_1857.csv</code>. To check one: <code>check_variable = { homeland@token:culture_irish = 1 }</code> in the state. </td>
        <td> State </td>
    </tr>
    <tr>
        <td> add_treasury </td>
        <td> <code> x_temp = float </code> <br> Amount to add/subtract to treasury. </td>
        <td> <code> set_temp_variable = { x_temp = 500 } <br> add_treasury = yes </code> </td>
        <td> Adds or subtracts money to your treasury. Subtracting treasury beyond negatives will add debt. </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> add_months_of_income </td>
        <td> <code> x_temp = float </code> <br> Months of revenue to add/subtract to treasury. </td>
        <td> <code> set_temp_variable = { x_temp = 0.5 } <br> add_months_of_income = yes </code> </td>
        <td> Adds or subtracts money to your treasury. The amount is based off of the national revenue. Subtracting treasury beyond negatives will add debt. </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> add_treasury_gdp </td>
        <td> <code> x_temp = float </code> <br> Percentage of yearly GDP to add to your treasury. 1.0 = 1.0% </td>
        <td> <code> set_temp_variable = { x_temp = 4.0 } <br> add_treasury_gdp = yes </code> </td>
        <td> Adds a % of your yearly gdp to your treasury. Subtracting treasury beyond negatives will add debt. </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> set_treasury </td>
        <td> <code> x_temp = float </code> <br> Amount to set treasury to. </td>
        <td> <code> set_temp_variable = { x_temp = 500 } <br> set_treasury = yes </code> </td>
        <td> Sets your treasury to this amount. Setting treasury to a negative value will add debt and reset treasury to 0. </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> set_budget - NOT IMPLEMENTED </td>
        <td> <code> upper_tax_temp = integer <br> middle_tax_temp = integer <br> lower_tax_temp = integer <br> sales_tax_temp = integer <br> corporate_tax_temp = integer <br> import_tariff_temp = integer <br> export_tariff_temp = integer <br> <br> military_spending_temp = integer <br> construction_spending_temp = integer <br> import_subsidies_temp = integer <br> export_subsidies_temp = integer <br> research_subsidies_temp = integer </code> <br> What to set each slider. Sliders go from 0 to 100. Set the value to a negative value to set it to 0. Zero values are ignored. </td>
        <td> <code> set_temp_variable = { upper_tax_temp = -1 } <br> set_temp_variable = { construction_spending_temp = 100 } <br> set_budget = yes </code> </td>
        <td> Sets the sliders in your budget. Does not cost political power. Setting values beyond the minimum/maximum will get them auto-corrected to the minimum/maximum. </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> adjust_budget - NOT IMPLEMENTED </td>
        <td> <code> upper_tax_temp = integer <br> middle_tax_temp = integer <br> lower_tax_temp = integer <br> sales_tax_temp = integer <br> corporate_tax_temp = integer <br> import_tariff_temp = integer <br> export_tariff_temp = integer <br> <br> military_spending_temp = integer <br> construction_spending_temp = integer <br> import_subsidies_temp = integer <br> export_subsidies_temp = integer <br> research_subsidies_temp = integer </code> <br> How much to adjust each slider. Sliders go from 0 to 100. Negative values will decrease the slider. </td>
        <td> <code> set_temp_variable = { upper_tax_temp = 50 } <br> set_temp_variable = { middle_tax_temp = 25 } <br> adjust_budget = yes </code> </td>
        <td> Adjusts the sliders in your budget. Does not cost political power. Adjusting values beyond the minimum/maximum will get them auto-corrected to the minimum/maximum. </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> set_debt </td>
        <td> <code> x_temp = float </code> <br> Debt amount to set (in thousands). </td>
        <td> <code> set_temp_variable = { x_temp = 500 } <br> add_debt = yes </td>
        <td> Sets the amount of debt. Does not affect treasury. Automatically converts into debt level. Checks for bankruptcy on addition.</td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> set_debt_to_gdp </td>
        <td> <code> x_temp = float </code> <br> Debt percentage to set (1.0 = 1.0%). </td>
        <td> <code> set_temp_variable = { x_temp = 50 } <br> set_debt_to_gdp = yes </td>
        <td> Sets the amount of debt. Does not affect treasury. Automatically converts into debt level. Checks for bankruptcy on addition.</td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> add_debt </td>
        <td> <code> x_temp = float </code> <br> Amount of debt to add/remove (in thousands). </td>
        <td> <code> set_temp_variable = { x_temp = 500 } <br> add_debt = yes </code> </td>
        <td> Adds or removes debt. Does not affect treasury. Automatically converts into debt level. Checks for bankruptcy on addition.</td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> add_debt_to_gdp </td>
        <td> <code> x_temp = float </code> <br> Amount of debt to add/remove (1.0 = 1.0%). </td>
        <td> <code> set_temp_variable = { x_temp = 5 } <br> add_debt_to_gdp = yes </code> </td>
        <td> Adds or removes debt. Does not affect treasury. Automatically converts into debt level. Checks for bankruptcy on addition.</td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> borrow_money </td>
        <td> <code> x_temp = float </code> <br> Amount of money to borrow (in thousands). Only positive float values accepted. </td>
        <td> <code> set_temp_variable = { x_temp = 500 } <br> borrow_money = yes </code> </td>
        <td> Adds this amount of debt to the country. Also adds to your treasury. Automatically converts into debt level. </td>
        <td> Bankruptcy clears your treasury. </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> repay_debt </td>
        <td> <code> x_temp = float </code> <br> Amount of money to repay (in thousands). Only positive float values accepted. </td>
        <td> <code> set_temp_variable = { x_temp = 500 } <br> repay_debt = yes </code> </td>
        <td> Removes this amount of debt from the countyr. Also subtracts from your treasury. Does not remove more than your treasury. </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> inherit_debt </td>
        <td> <code> country_temp = tag </code> <br> Country whose debt will be copied to THIS. <br> <code> portion_temp = float </code> <br> Portion of country_temp's debt to be copied. <br> <code> replace_debt_temp = 0/1 </code> <br> Set to 1 to replace the debt of THIS instead of adding to it. <br> <code> remove_debt_temp = 0/1 </code> <br> Set to 1 to remove the debt from country_temp instead of merely copying it. </td>
        <td> <code> set_temp_variable = { country_temp = MEX } <br> set_temp_variable = { portion_temp = 1 } <br> set_temp_variable = { remove_debt_temp = 1 } <br> inherit_debt = yes </code> </td>
        <td> Duplicates the debt of country_temp to THIS. If replace_debt_temp is set, then it replaces the debt instead. ONLY affects the debt of country_temp if remove_debt_temp is set. </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> adjust_trade </td>
        <td> <code> resource_temp = token:resource </code> <br> Resource to adjust. To set, use token:resource_token. <br> <code> x_temp = float </code> <br> Amount to add/subtract to treasury. <br> <code> stop_at_zero_temp = 0/1 </code> Set to non-zero value to allow reductions in exports/imports to go past 0 </td>
        <td> <code> set_temp_variable = { resource_temp = token:resource_consumer_goods } <br> set_temp_variable = { x_temp = 20 } <br> adjust_trade = yes </code> </td>
        <td> Adjusts trade offers. Positive values increase imports/decrease exports while negative values increase exports/decrease imports. </td>
        <td> Resource tokens are found both under common/resources/00_resources.txt and common/ideas/_economy_tokens.txt <br> <br> If AI trade is enabled, then this is practically redundant.</td>
        <td> Country </td>
    </tr>
    <tr>
        <td> improve_economic_situation </td>
        <td> </td>
        <td> <code> improve_economic_situation = yes </code> </td>
        <td> Improves the economic situation by one level. </td>
        <td> Economic situation is found under common/ideas/0_eoanb_state_country.txt </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> worsen_economic_situation </td>
        <td> </td>
        <td> <code> worsen_economic_situation = yes </code> </td>
        <td> Worsens the economic situation by one level. </td>
        <td> Economic situations are found under common/ideas/0_eoanb_state_country.txt </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> set_economic_situation </td>
        <td> <code> situation_temp = token:economic_situation </code> <br> Economic situation to set </td>
        <td> <code> set_temp_variable = { situation_temp = token:depression } <br> set_economic_situation = yes </code> </td>
        <td> Sets the economic situation to the given level. </td>
        <td> Economic situations are found under common/ideas/0_eoanb_state_country.txt </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> program_start </td>
        <td> <code> pg_sector = token:industry </code> <br> The industry, or 0 for the whole economy <br> <code> pg_goal = int </code> <br> 1 Jobs, 2 Growth, 3 Cut Imports <br> <code> pg_recipient = int </code> <br> Who owns what's built: 0 private investors, -1 the state, or a company's id <br> <code> pg_payment = float </code> <br> Money a month <br> <code> pg_months = int </code> </td>
        <td> <code> set_temp_variable = { pg_sector = token:steel_foundry } <br> set_temp_variable = { pg_goal = 1 } <br> set_temp_variable = { pg_recipient = -1 } <br> set_temp_variable = { pg_payment = 50 } <br> set_temp_variable = { pg_months = 36 } <br> program_start = yes <br> budget_update = yes </code> </td>
        <td> Starts a development program (M18). Gives <code>pg_id</code>, its id, or 0 if it didn't start: all programs together can take <code>global.government_investment_max</code> of GDP, and some laws forbid them. </td>
        <td> Replaces change_development_fund. </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> program_end </td>
        <td> <code> pg_id = int </code> <br> The program, from the country's <code>programs</code> array </td>
        <td> <code> set_temp_variable = { pg_id = programs^0 } <br> program_end = yes <br> budget_update = yes </code> </td>
        <td> Cancels a development program and refunds what it hasn't spent. </td>
        <td> It stays on the player's list until program_remove. </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> change_infrastructure_investment </td>
        <td> <code> percent_change_temp = float </code> <br> Change, in % of GDP </td>
        <td> <code> set_temp_variable = { percent_change_temp = 1 } <br> change_infrastructure_investment = yes </code> </td>
        <td> Changes the infrastructure line, a share of GDP a month that builds railways where states are short of transport and ports on the coast while the market is short of shipping, whatever they earn (M09). Between 0 and <code>global.government_investment_max</code>. </td>
        <td> 0 for everyone until U1. </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> proj_create </td>
        <td> <code> project_token_temp = token:project_token </code> <br> Project to create <br> <code> project_state_temp = STATE </code> <br> (Potentially Required) If project is a state-project, then provide a state <br> <code> relative_temp = float </code> <br> (Potentially Required) If project has relative cost, then provide a scaling for its completion requirements </td>
        <td> <code> set_temp_variable = { project_token_temp = token:work_programs } <br> proj_create = yes </code> </td>
        <td> Creates a project. </td>
        <td> List of projects can be found under common/ideas/_economy_projects_tokens.txt </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> proj_cancel - NOT IMPLEMENTED </td>
        <td> <code> project_token_temp = token:project_token </code> <br> Project to create <br> <code> project_state_temp = STATE </code> <br> (Potentially Required) If project is a state-project, then provide a state. </td>
        <td> <code> set_temp_variable = { project_token_temp = token:work_programs } <br> proj_cancel = yes </code> </td>
        <td> Cancels a project currently in progress. If project doesn't exist, then the effect does nothing. </td>
        <td> List of projects can be found under common/ideas/_economy_projects_tokens.txt </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> proj_complete - NOT IMPLEMENTED </td>
        <td> <code> project_token_temp = token:project_token </code> <br> Project to create <br> <code> project_state_temp = STATE </code> <br> (Potentially Required) If project is a state-project, then provide a state. </td>
        <td> <code> set_temp_variable = { project_token_temp = token:work_programs } <br> proj_complete = yes </code> </td>
        <td> Completes a project currently in progress. Its effects fire immediately. Does not fire the effects if the project didn't exist. </td>
        <td> List of projects can be found under common/ideas/_economy_projects_tokens.txt </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> proj_clear - NOT IMPLEMENTED </td>
        <td> </td>
        <td> <code> proj_clear = yes </code> </td>
        <td> Cancels all projects currently in-progress. </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> add_population - NOT IMPLEMENTED </td>
        <td> <code> x_temp = float </code> <br> Population (in thousands) to add </td>
        <td> <code> set_temp_variable = { x_temp = 12.3 } <br> add_population = yes </code> </td>
        <td> Adds population to the state whilst updating various population-related values. </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> migrate_population - NOT IMPLEMENTED </td>
        <td> <code> x_temp = float </code> <br> Population (in thousands) to leave from this state <br> <code> state_temp = STATE </code> <br> State for pops to migrate to <br> <code> culture_temp = token:culture_token </code> <br> (Optional) Which culture to migrate <br> <code> religion_temp = token:religion_token </code> <br> (Optional) Which religion to migrate <br> <code> ignore_demographics = 0 or 1 </code> <br> (Optional) If non-zero, will only migrate population and ignore moving culture/religion </td>
        <td> <code> set_temp_variable = { x_temp = 12.3 } <br> set_temp_variable = { state_temp = 12 } <br> migrate_population = yes </code> </td>
        <td> Migrates pops from the currently scoped state to another state. Carries over culture & religion by default. <br> If amount is greater than population present, will migrate all. <br> Migrating with culture & religion set will cap migration amount to min(culture, religion) </td>
        <td> Culture and Religion tokens are under common/ideas/_eoanbr_demographic_tokens.txt </td>
        <td> State </td>
    </tr>
    <tr>
        <td> construct_x_building </td>
        <td> <code> x_temp = integer </code> <br> (Optional) Amount of buildings of the given type to build. Default is 1. <br> <code> financier_temp = SCOPE </code> (Optional) The entity that is financing this construction. Default, 0, is local, a state scope is a corporation (if present), country scope is government. <br> <code> building_token = token:building </code> <br> Building type to be built. <br> <code> production_method_temp = integer </code> <br> (Optional) Production method for the building to be set to. Default is latest available. Use -1 for basic production method. </td>
        <td> <code> set_temp_variable = { x_temp = 1 } <br> set_temp_variable = { financer_temp = ROOT } <br> set_temp_variable = { building_token = token:building_consumer_goods_factory } <br> set_temp_variable = { production_method_temp = -1 } <br> construct_x_buildings = yes </code> </td>
        <td> Starts construction of the given building type in the state. Does NOT allow Rice Paddies/Subsistence Farms. If provided a production method that is too advanced (that you don't have tech for  or the building doesn't support) or simple (that the building doesn't support), then it will auto adjust. However, if there is not a valid PM available, then the building will not start construction. Negative values do NOT work.. </td>
        <td> Building tokens can be found under common/ideas/_economy_tokens.txt </td>
        <td> State </td>
    </tr>
    <tr>
        <td> remove_x_buildings </td>
        <td> <code> x_temp = integer </code> <br> (Optional) Amount of buildings of the given type to remove. Default is 1. <br> <code> building_token = token:building </code> <br> Building type to be removed. </td>
        <td> <code> set_temp_variable = { x_temp = 1 } <br> set_temp_variable = { building_token = token:building_consumer_goods_factory } <br> remove_x_buildings = yes </code> </td>
        <td> Removes X buildings from the state. Does NOT allow removal of Rice Paddies/Subsistence Farms. Negative values do NOT work. Any building which reaches size 0 will be removed from the state. </td>
        <td> Building tokens can be found under common/ideas/_economy_tokens.txt </td>
        <td> State </td>
    </tr>
    <tr>
        <td> cancel_building_construction - NOT IMPLEMENTED </td>
        <td> <code> building_token = token:building </code> <br> (Optional) Which building to stop construction of. Default is to stop all construction in a state. </td>
        <td> set_temp_variable = { building_token = token:building_consumer_goods_factory } <br> cancel_building_construction = yes </code> </td>
        <td> Cancels the construction of one or all buildings in a state. Does not refund construction.. </td>
        <td> Building tokens can be found under common/ideas/_economy_tokens.txt </td>
        <td> State </td>
    </tr>
    <tr>
        <td> upgrade_production_method - NOT IMPLEMENTED </td>
        <td> <code> building_token = token:building </code> <br> Building type to be upgraded. <br> <code> financier_temp = SCOPE </code> (Optional) The entity that is financing this upgrade. Default, 0, is local, a state scope is a corporation (if present), country scope is government. </td>
        <td> <code> set_temp_variable = { financier_temp = ROOT } <br> set_temp_variable = { building_token = token:building_consumer_goods_factory } <br> upgrade_production_method = yes </code> </td>
        <td> Starts the upgrade of a building's production method. Does not start upgrading if the financier doesn't have the tech. </td>
        <td> Building tokens can be found under common/ideas/_economy_tokens.txt. Do not worry about the financier just yet. Production Method upgrades haven't been implemented yet, so this effect currently just increases a building's production method by 1. </td>
        <td> State </td>
    </tr>
    <tr>
        <td> set_production_method - NOT IMPLEMENTED </td>
        <td> <code> building_token = token:building </code> <br> Which building's production method is to be changed. <br> <code> production_method_temp = integer </code> <br> (Optional) Production method for the building to be set to. Default is latest available. Use -1 for basic production method. </td>
        <td> <code> set_temp_variable = { building_token = token:building_consumer_goods_factory } <br> set_production_method = yes </code> </td>
        <td> Changes the production method of a building. There is no upgrade process nor cost. </td>
        <td> Building tokens can be found under common/ideas/_economy_tokens.txt </td>
        <td> State </td>
    </tr>
    <tr>
        <td> set_land_quality / change_land_quality </td>
        <td> <code> land_quality_temp = float </code> <br> The new land quality, or the change to it. 1 is ordinary land. </td>
        <td> <code> set_temp_variable = { land_quality_temp = 0.1 } <br> change_land_quality = yes </code> </td>
        <td> Sets or changes the state's land quality. It scales the land's carrying capacity for subsistence and the output of every farm in the state. </td>
        <td> Never goes below 0. Takes effect at the next monthly tick. </td>
        <td> State </td>
    </tr>
    <tr>
        <td> set_crop_eligible </td>
        <td> <code> industry_token = token:farm </code> <br> A farm that uses arable land. <br> <code> crop_eligible_temp = 0/1 </code> <br> 1 if its crop grows in the state, 0 if it doesn't. </td>
        <td> <code> set_temp_variable = { industry_token = token:cotton_plantation } <br> set_temp_variable = { crop_eligible_temp = 1 } <br> set_crop_eligible = yes </code> </td>
        <td> Lets a crop grow in the state, or stops it. Farms can't be built where their crop doesn't grow, but existing ones keep running. </td>
        <td> Crop farms and livestock ranches grow everywhere unless history or this effect forbids them. Rice paddies and the cotton, luxuries and rubber plantations grow only where history or this effect allows them. History sets it with <code> set_variable = { crop_eligible@token:rice_paddy = 1 } </code>. </td>
        <td> State </td>
    </tr>
    <tr>
        <td> add_x_deposit / remove_x_deposit </td>
        <td> <code> r_token = token:good </code> <br> An RGO's good: wood, coal, iron, copper, valuables, oil, rubber, aluminum, tungsten, chromium, titanium, silicon, rare_earths, chemicals, food, fiber or luxuries. <br> <code> x_temp = integer </code> <br> Levels to add or remove. </td>
        <td> <code> set_temp_variable = { r_token = token:coal } <br> set_temp_variable = { x_temp = 5 } <br> add_x_deposit = yes </code> </td>
        <td> Adds worked levels to the state's RGO, with known deposits to match, or removes them along with their known deposits. Use it where vanilla content would use <code> add_resource </code>, which the economy no longer reads. </td>
        <td> Free, and at once. The known deposits nobody works and the potential deposits don't change. </td>
        <td> State </td>
    </tr>
    <tr>
        <td> add_known_deposits / add_potential_deposits </td>
        <td> <code> r_token = token:good </code> <br> An RGO's good. <br> <code> x_temp = integer </code> <br> Levels to add. </td>
        <td> <code> set_temp_variable = { r_token = token:oil } <br> set_temp_variable = { x_temp = 10 } <br> add_known_deposits = yes </code> </td>
        <td> Adds deposits that are found but not worked yet (known), or not found yet (potential). Building the RGO, or prospecting, turns them into the next stage. </td>
        <td> History sets them with <code> set_variable = { known_deposits@token:coal = 10 } </code> and <code> potential_deposits@token:coal </code>, and the worked size with <code> set_variable = { coal_size = 3 } </code>. Known deposits include the worked ones. </td>
        <td> State </td>
    </tr>
    <tr>
        <td> set_deposit_quality / change_deposit_quality </td>
        <td> <code> r_token = token:good </code> <br> An RGO's good. <br> <code> deposit_quality_temp = float </code> <br> The new quality, or the change to it. 1 is an ordinary deposit. </td>
        <td> <code> set_temp_variable = { r_token = token:iron } <br> set_temp_variable = { deposit_quality_temp = 1.2 } <br> set_deposit_quality = yes </code> </td>
        <td> Sets or changes the quality of the state's deposit of a good. It scales the RGO's output there, from the same inputs and workers. </td>
        <td> Never goes below 0. Takes effect at the next monthly tick. History sets it with <code> set_variable = { deposit_quality@token:iron = 1.2 } </code>. </td>
        <td> State </td>
    </tr>
    <tr>
        <td> add_manufacturing_base </td>
        <td> <code> x_temp = integer </code> <br> Factories to add, or remove if negative. </td>
        <td> <code> set_temp_variable = { x_temp = 1 } <br> add_manufacturing_base = yes </code> <br> From a state: <code> owner = { set_temp_variable = { x_temp = 1 } add_manufacturing_base = yes } </code> </td>
        <td> Use it wherever content would build or remove a civilian factory, military factory or dockyard, which are offmap now and follow the Manufacturing Base (M08). It adds x_temp factories' worth of base at the civilian economy's contracted share: +1 adds 10 base at 10%, which is about one more factory in use. The split decides the factory type. </td>
        <td> Free. The contracts' targets change at once, and HOI4's factories follow at the usual pace, at least one a month. Works in country history too. Don't use <code> add_building_construction </code>, <code> remove_building </code> or <code> add_offsite_building </code> for factories: HOI4 can't build them on the map, and the Manufacturing Base owns every offmap factory. </td>
        <td> Country </td>
    </tr>
</table>

## Triggers
A list of triggers that can be used in limits, focus tree triggers, and anywhere else where conditions are located. All of these are GREATER THAN, so if you want LESS THAN OR EQUALS then do `trigger = no`

NONE OF THESE ARE IMPLEMENTED
<table>
    <tr>
        <th>Name</th>
        <th>Parameters</th>
        <th>Examples</th>
        <th>Description</th>
        <th>Notes</th>
        <th>Scope</th>
    </tr>
    <tr>
        <td> has_debt </td>
        <td> <code> x_temp = float </code> <br> (Optional) Amount of debt. Default is 0. </td>
        <td> <code> set_temp_variable = { x_temp = 200 } <br> has_debt = yes </code> </td>
        <td> Checks if the amount of debt that the current scope has is greater than the given value. </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> has_debt_to_gdp </td>
        <td> <code> x_temp = float </code> <br> (Optional) Amount of debt as a % of GDP. Default is 0. </td>
        <td> <code> set_temp_variable = { x_temp = 0.5 } <br> has_debt_to_gdp = yes </code> </td>
        <td> Checks if the debt to GDP ratio of the current scope is greater than the given percentage value. </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> has_treasury </td>
        <td> <code> x_temp = float </code> <br> (Optional) Treasury amount. Default is 0. </td>
        <td> <code> set_temp_variable = { x_temp = 200 } <br> has_treasury = yes </code> </td>
        <td> Checks if the treasury that the current scope has is greater than the given value.</td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> has_months_of_income </td>
        <td> <code> x_temp = float </code> <br> (Optional) Treasury amount in months of income. Default is 0. </td>
        <td> <code> set_temp_variable = { x_temp = 2 } <br> has_months_of_income = yes </code> </td>
        <td> Checks if treasury amount of the current scope is greater than the revenue multiplied by the given value.</td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> has_revenue </td>
        <td> <code> x_temp = float </code> <br> (Optional) Revenue amount. Default is 0. </td>
        <td> <code> set_temp_variable = { x_temp = 1200 } <br> has_revenue = yes </code> </td>
        <td> Checks if the revenue of the current scope is greater than the given value.</td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> has_spending </td>
        <td> <code> x_temp = float </code> <br> (Optional) Spending amount. Default is 0. </td>
        <td> <code> set_temp_variable = { x_temp = 1200 } <br> has_spending = no # Less than or equal to 1200 in spending </code> </td>
        <td> Checks if the spending of the current scope is greater than the given value.</td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> has_net_budget </td>
        <td> <code> x_temp = float </code> <br> (Optional) Net Budget amount. Default is 0. </td>
        <td> <code> set_temp_variable = { x_temp = 0 } <br> has_net_budget = yes  # Checks if budget balance is positive </code> </td>
        <td> Checks if the net budget of the current scope is greater than the given value.</td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> has_investment_income </td>
        <td> <code> x_temp = float </code> <br> (Optional) Income amount. Default is 0. </td>
        <td> <code> set_temp_variable = { x_temp = 1200 } <br> has_investment_income = yes </code> </td>
        <td> Checks if the investment fund's income is greater than the given value.</td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> has_investment_spending </td>
        <td> <code> x_temp = float </code> <br> (Optional) Spending amount. Default is 0. </td>
        <td> <code> set_temp_variable = { x_temp = 1200 } <br> has_investment_spending = yes </code> </td>
        <td> Checks if the investment fund's spending is greater than the given value.</td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> has_trade </td>
        <td> <code> x_temp = float </code> <br> (Optional) Trade amount. Default is 0. <br> <code> resource_temp = token:resource_token </code> <br> Resource to evaluate. </td>
        <td> <code> set_temp_variable = { x_temp = 250 } <br> set_temp_variable = { resource_temp = token:resource_food } <br> has_trade = yes # Importing more than 250 food </code> </td>
        <td> Checks if the current scope has more than the given amount of trade for a specific good. Positive is importing, negative is exporting. Be careful with checking exports because this checks if the value is GREATER THAN so it has inverse behavior with exporting goods.</td>
        <td> Resource tokens are found both under common/resources/00_resources.txt and common/ideas/_economy_tokens.txt</td>
        <td> Country </td>
    </tr>
    <tr>
        <td> has_offers </td>
        <td> <code> x_temp = float </code> <br> (Optional) Offers amount. Default is 0. <br> <code> resource_temp = token:resource_token </code> <br> Resource to evaluate. </td>
        <td> <code> set_temp_variable = { x_temp = -100 } <br> set_temp_variable = { resource_temp = token:resource_luxury_goods } <br> has_trade = no # Exporting more than 100 luxury goods </code> </td>
        <td> Checks if the current scope has more than the given amount of offers for a specific good. Positive is importing, negative is exporting. Be careful with checking exports because this checks if the value is GREATER THAN so it has inverse behavior with exporting goods.</td>
        <td> Resource tokens are found both under common/resources/00_resources.txt and common/ideas/_economy_tokens.txt</td>
        <td> Country </td>
    </tr>
    <tr>
        <td> has_balance </td>
        <td> <code> x_temp = float </code> <br> (Optional) Balance amount. Default is 0. <br> <code> resource_temp = token:resource_token </code> <br> Resource to evaluate. </td>
        <td> <code> set_temp_variable = { resource_temp = token:resource_food } <br> has_balance = yes # Positive balance of food </code> </td>
        <td> Checks if the current scope has a greater balance of a given resource than the given value.</td>
        <td> Resource tokens are found both under common/resources/00_resources.txt and common/ideas/_economy_tokens.txt</td>
        <td> Country </td>
    </tr>
    <tr>
        <td> has_relative_price </td>
        <td> <code> x_temp = float </code> <br> (Optional) Relative Price amount. Default is 0. Values typically range from -1 to 1. <br> <code> resource_temp = token:resource_token </code> <br> Resource to evaluate. </td>
        <td> <code> set_temp_variable = { x_temp = 0.2 } <br> set_temp_variable = { resource_temp = token:resource_services } <br> has_relative_price = yes # 20% more expensive </code> </td>
        <td> Checks if the current scope has a higher relative price of a given resource than the given value. Positive is more expensive, negative is less expensive than base price.</td>
        <td> Resource tokens are found both under common/resources/00_resources.txt and common/ideas/_economy_tokens.txt</td>
        <td> Country </td>
    </tr>
    <tr>
        <td> has_relative_balance </td>
        <td> <code> x_temp = float </code> <br> (Optional) Relative Balance amount. Default is 0. Values typically range from -1 to 1. <br> <code> resource_temp = token:resource_token </code> <br> Resource to evaluate. </td>
        <td> <code> set_temp_variable = { x_temp = 0.2 } <br> set_temp_variable = { resource_temp = token:resource_industrial_goods } <br> has_relative_balance = yes # 20% more supply than demand </code> </td>
        <td> Checks if the current scope has a higher relative balance of a given resource than the given value.</td>
        <td> Resource tokens are found both under common/resources/00_resources.txt and common/ideas/_economy_tokens.txt</td>
        <td> Country </td>
    </tr>
    <tr>
        <td> has_consumer_confidence </td>
        <td> <code> x_temp = float </code> <br> (Optional) Consumer Confidence amount. Default is 0. Base Consumer Confidence value is 100. </td>
        <td> <code> set_temp_variable = { x_temp = 125 } <br> has_consumer_confidence = yes # Consumer spending is 25% more than their earnings </code> </td>
        <td> Checks if the current scope has a higher consumer confidence than the given value.</td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> has_investment_confidence </td>
        <td> <code> x_temp = float </code> <br> (Optional) Investment Confidence amount. Default is 0. Base Investment Confidence value is 100. </td>
        <td> <code> set_temp_variable = { x_temp = 75 } <br> has_investment_confidence = no # Investors are scared </code> </td>
        <td> Checks if the current scope has a higher investment confidence than the given value.</td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> has_banking_confidence </td>
        <td> <code> x_temp = float </code> <br> (Optional) Banking Confidence amount. Default is 0. Base Banking Confidence value is 25. </td>
        <td> <code> set_temp_variable = { x_temp = 50 } <br> has_banking_confidence = yes </code> </td>
        <td> Checks if the current scope has a higher banking confidence than the given value.</td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> has_buildings </td>
        <td> <code> x_temp = integer </code> <br> (Optional) Size of building. Default is 0. <br> <code> building_temp = token:building_token </code> <br> Building to check. </td>
        <td> <code> set_temp_variable = { x_temp = 5 } <br> set_temp_variable = { building_temp = token:building_lumber_mill } <br> has_buildings = yes </code> </td>
        <td> Checks if the current state has a building of a given type (or any) and potentially a size greater than the given value.</td>
        <td> Building tokens can be found under common/ideas/_economy_tokens.txt </td>
        <td> State </td>
    </tr>
    <tr>
        <td> has_construction </td>
        <td> <code> building_temp = token:building_token </code> <br> (Optional) Building to check. </td>
        <td> <code> set_temp_variable = { building_temp = token:building_lumber_mill } <br> has_construction = yes </code> </td>
        <td> Checks if the current state has a building (or specific building) under construction.</td>
        <td> Building tokens can be found under common/ideas/_economy_tokens.txt </td>
        <td> State </td>
    </tr>
    <tr>
        <td> has_arable_land </td>
        <td> <code> x_temp = integer </code> <br> (Optional) Arable Land amount. Default is 0. </td>
        <td> <code> set_temp_variable = { x_temp = 25 } <br> has_arable_land = yes </code> </td>
        <td> Checks if the current state as more arable land than the given value.</td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> has_available_arable_land </td>
        <td> <code> x_temp = integer </code> <br> (Optional) Arable Land amount. Default is 0. </td>
        <td> <code> has_available_arable_land = yes # Any arable land available </code> </td>
        <td> Checks if the current state as more arable land available than the given value.</td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> has_deposits </td>
        <td> <code> x_temp = integer </code> <br> (Optional) Deposits amount. Default is 0. </td>
        <td> <code> set_temp_variable = { x_temp = 5 } <br> has_deposits = yes </code> </td>
        <td> Checks if the current state as more deposits than the given value.</td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> has_free_deposits </td>
        <td> <code> x_temp = integer </code> <br> (Optional) Deposits amount. Default is 0. </td>
        <td> <code> has_free_deposits = no # No free deposits available to exploit </code> </td>
        <td> Checks if the current state as more free deposit slots than the given value.</td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> has_spare_industrial_capacity </td>
        <td> <code> x_temp = float </code> <br> (Optional) Spare capacity. Default is 0. </td>
        <td> <code> set_temp_variable = { x_temp = 1.5 } <br> has_spare_industrial_capacity = yes </code> </td>
        <td> Checks if the current state has more extra industrial capacity in excess of its usage than the given value.</td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> has_profitability </td>
        <td> <code> x_temp = float </code> <br> (Optional) Profitability percentage. Default is 0. <br> <code> building_temp = token:building_token </code> <br> Building to evaluate. </td>
        <td> <code> set_temp_variable = { x_temp = 0.2 } <br> set_temp_variable = { building_temp = token:building_lumber_mill } <br> has_profitability = yes </code> </td>
        <td> Checks if the given building has profitability in excess of the given value.</td>
        <td> Building tokens can be found under common/ideas/_economy_tokens.txt </td>
        <td> State </td>
    </tr>
    <tr>
        <td> has_productivity </td>
        <td> <code> x_temp = float </code> <br> (Optional) Productivity amount. Default is 0. <br> <code> building_temp = token:building_token </code> <br> Building to evaluate. </td>
        <td> <code> set_temp_variable = { x_temp = 2.5 } <br> set_temp_variable = { building_temp = token:building_lumber_mill } <br> has_profitability = no # Unproductive lumber mill </code> </td>
        <td> Checks if the given building has higher productivity than the given value.</td>
        <td> Building tokens can be found under common/ideas/_economy_tokens.txt </td>
        <td> State </td>
    </tr>
    <tr>
        <td> has_wage </td>
        <td> <code> x_temp = float </code> <br> (Optional) Wage amount. Default is 0. </td>
        <td> <code> set_temp_variable = { x_temp = 5.0 } <br> has_wage = yes </code> </td>
        <td> Checks if the current state has a higher wage than the given value.</td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> has_building_count </td>
        <td> <code> x_temp = integer </code> <br> (Optional) Non-Subsistence Building amount. Default is 0. </td>
        <td> <code> set_temp_variable = { x_temp = 25 } <br> has_building_count = yes </code> </td>
        <td> Checks if the current state's building count is more than the given value. Building count is the number of non-subsistence farm buildings (unrelated to HOI4-style buildings)</td>
        <td> </td>
        <td> Country/State </td>
    </tr>
    <tr>
        <td> has_gdp </td>
        <td> <code> x_temp = float </code> <br> (Optional) GDP amount. Default is 0. </td>
        <td> <code> set_temp_variable = { x_temp = 255 } <br> has_gdp = yes </code> </td>
        <td> Checks if the current scope's GDP amount is greater than the given value.</td>
        <td> </td>
        <td> Country/State </td>
    </tr>
    <tr>
        <td> has_gdp_per_c </td>
        <td> <code> x_temp = float </code> <br> (Optional) GDP/c amount. Default is 0. </td>
        <td> <code> set_temp_variable = { x_temp = 2.4 } <br> has_gdp_per_c = yes </code> </td>
        <td> Checks if the current scope's GDP per capita (GDP per pop) is greater than the given value.</td>
        <td> </td>
        <td> Country/State </td>
    </tr>
    <tr>
        <td> has_gdp_growth </td>
        <td> <code> x_temp = float </code> <br> (Optional) GDP Growth percentage. Default is 0. </td>
        <td> <code> set_temp_variable = { x_temp = 0.03 } <br> has_gdp_growth = yes </code> </td>
        <td> Checks if the current scope has a greater yearly GDP growth than the given value.</td>
        <td> </td>
        <td> Country/State </td>
    </tr>
    <tr>
        <td> has_average_wealth </td>
        <td> <code> x_temp = float </code> <br> (Optional) Wealth level. Default is 0.</td>
        <td> <code> set_temp_variable = { x_temp = 21.5 } <br> has_average_wealth = yes </code> </td>
        <td> Checks if the current scope's average wealth (called standard of living before M03) is higher than the given value.</td>
        <td> </td>
        <td> Country/State </td>
    </tr>
    <tr>
        <td> has_workforce </td>
        <td> <code> x_temp = float </code> <br> (Optional) Workforce amount. Default is 0.</td>
        <td> <code> set_temp_variable = { x_temp = 312.01 } <br> has_workforce = yes </code> </td>
        <td> Checks if the current scope's workforce amount is more than the given value.</td>
        <td> </td>
        <td> Country/State </td>
    </tr>
    <tr>
        <td> has_upper_class </td>
        <td> <code> x_temp = float </code> <br> (Optional) Upper class amount. Default is 0.</td>
        <td> <code> set_temp_variable = { x_temp = 2.4 } <br> has_upper_class = yes </code> </td>
        <td> Checks if the current scope's upper class amount is more than the given value.</td>
        <td> </td>
        <td> Country/State </td>
    </tr>
    <tr>
        <td> has_available_workforce </td>
        <td> <code> x_temp = float </code> <br> (Optional) Available Workforce amount. Default is 0.</td>
        <td> <code> set_temp_variable = { x_temp = 85.5 } <br> has_available_workforce = yes </code> </td>
        <td> Checks if the current scope's aristocrat amount is more than the given value.</td>
        <td> </td>
        <td> Country/State </td>
    </tr>
    <tr>
        <td> has_peasants </td>
        <td> <code> x_temp = float </code> <br> (Optional) Peasant amount. Default is 0.</td>
        <td> <code> set_temp_variable = { x_temp = 1020 } <br> has_peasants = yes </code> </td>
        <td> Checks if the current scope's peasant amount is more than the given value.</td>
        <td> </td>
        <td> Country/State </td>
    </tr>
    <tr>
        <td> has_unemployed </td>
        <td> <code> x_temp = float </code> <br> (Optional) Unemployed amount. Default is 0.</td>
        <td> <code> set_temp_variable = { x_temp = 12.2 } <br> has_unemployed = yes </code> </td>
        <td> Checks if the current scope's unemployment is more than the given value.</td>
        <td> </td>
        <td> Country/State </td>
    </tr>
    <tr>
        <td> has_unemployed_percent </td>
        <td> <code> x_temp = float </code> <br> (Optional) Unemployed percentage. Default is 0.</td>
        <td> <code> set_temp_variable = { x_temp = 0.05 } <br> has_unemployed_percent = yes </code> </td>
        <td> Checks if the current scope's unemployment percentage is more than the given value (from 0 to 1).</td>
        <td> </td>
        <td> Country/State </td>
    </tr>
    <tr>
        <td> has_employed </td>
        <td><code> x_temp = float </code> <br> (Optional) Employed amount. Default is 0.</td>
        <td> <code> set_temp_variable = { x_temp = 250 } <br> has_employed = yes </code> </td>
        <td> Checks if the current scope's employment is more than the given value.</td>
        <td> </td>
        <td> Country/State </td>
    </tr>
    <tr>
        <td> has_supply </td>
        <td> <code> x_temp = float </code> <br> (Optional) Supply amount. Default is 0. <br> <code> resource_temp = token:resource_token </code> <br> Resource to evaluate. </td>
        <td> <code> set_temp_variable = { x_temp = 100 } <br> set_temp_variable = { resource_temp = token:resource_electricity } <br> has_supply = yes </code> </td>
        <td> Checks if the current scope's supply of a specific good is more than the given value.</td>
        <td> </td>
        <td> Country/State </td>
    </tr>
    <tr>
        <td> has_demand </td>
        <td> <code> x_temp = float </code> <br> (Optional) Demand amount. Default is 0. <br> <code> resource_temp = token:resource_token </code> <br> Resource to evaluate. </td>
        <td> <code> set_temp_variable = { x_temp = 500 } <br> set_temp_variable = { resource_temp = token:resource_services } <br> has_demand = yes </code> </td>
        <td> Checks if the current scope's demand of a specific good is more than the given value.</td>
        <td> </td>
        <td> Country/State </td>
    </tr>
    <tr>
        <td> has_production </td>
        <td> <code> x_temp = float </code> <br> (Optional) Production amount. Default is 0. <br> <code> resource_temp = token:resource_token </code> <br> Resource to evaluate. </td>
        <td> <code> set_temp_variable = { x_temp = 0 } <br> set_temp_variable = { resource_temp = token:resource_raw_materials } <br> has_production = yes </code> </td>
        <td> Checks if the current scope's production of a specific good is more than the given value.</td>
        <td> </td>
        <td> Country/State </td>
    </tr>
</table>

## Modifiers
A list of modifiers that can be used in ideas and dynamic modifiers. Each of the example values here can be seen as "equally powerful," to give an idea of the strength of each modifier.
<table>
    <tr>
        <th>Name</th>
        <th>Parameters</th>
        <th>Examples</th>
        <th>Description</th>
        <th>Notes</th>
        <th>Scope</th>
    </tr>
    <tr>
        <td> treasury_gain_monthly </td>
        <td> </td>
        <td> <code> modifier = { treasury_gain_monthly = 750 } </code> <br> Will grant an extra 750$ per month as an extra revenue </td>
        <td> How much cash as a flat value a country should be getting as a bonus, appears as an aggregate positive balance "modifiers" under the other section of the revenues side of the country budget screen </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> treasury_gain_monthly_per_kc </td>
        <td> </td>
        <td> <code> modifier = { treasury_gain_monthly_per_kc = 2 } </code> <br> Will give an increase of 2$ per 1k population as an extra revenue per month </td>
        <td> How many currency units (i.e. dollars, pounds, marks, yen, francs) a country should get per 1000 inhabitants, appears as an aggregate positive balance "modifiers" under the other section of the revenues side of the country budget screen </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> treasury_gain_monthly_per_gdp </td>
        <td> </td>
        <td> <code> modifier = { treasury_gain_monthly_per_gdp = 0.02 } </code> <br> Will give an increase of 2% worth of monthly GDP as an extra revenue per month </td>
        <td> How many currency units (i.e. dollars, pounds, marks, yen, francs) a country should get as a percent of monthly GDP, appears as an aggregate positive balance "modifiers" under the other section of the revenues side of the country budget screen </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> treasury_cost_monthly </td>
        <td> </td>
        <td> <code> modifier = { treasury_gain_monthly = 750 } </code> <br> Will cost an extra 750$ per month as an extra expenditure </td>
        <td> How much cash as a flat value a country should be losing as a malus, appears as an aggregate negative balance "modifiers" under the other section of the expenditures side of the country budget screen </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> treasury_cost_monthly_per_kc </td>
        <td> </td>
        <td> <code> modifier = { treasury_cost_monthly_per_kc = 2 } </code> <br> Will cost an extra 2$ per 1k population as an extra expenditure per month </td>
        <td> How many currency units (i.e. dollars, pounds, marks, yen, francs) a country should lose per 1000 inhabitants, appears as an aggregate negative balance "modifiers" under the other section of the expenditures side of the country budget screen </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> treasury_cost_monthly_per_gdp </td>
        <td> </td>
        <td> <code> modifier = { treasury_cost_monthly_per_gdp = 0.02 } </code> <br> Will cost an extra 2% worth of monthly GDP as an extra expenditure per month </td>
        <td> How many currency units (i.e. dollars, pounds, marks, yen, francs) a country should lose as a percent of monthly GDP, appears as an aggregate negative balance "modifiers" under the other section of the expenditures side of the country budget screen </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> [Type]_max_modifier </td>
        <td> Integer <br> Flat number to add to the maximum allowed slider value </td>
        <td> <code> modifier = { income_tax_max_modifier = -10.0 } </code> </td>
        <td> Adjusts the maximum allowed slider value for this budget item. Base max values for all items is 100. </td>
        <td> The different [type]s are: upper_strata_income_tax, middle_strata_income_tax, lower_strata_income_tax, income_tax, sales_tax, corporate_tax, import_tariff, export_tariff, military_spending, research_spending, construction_spending, and subsidies_spending </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> [Type]_max_factor </td>
        <td> Percentage <br> Percentage factor to adjust the maximum allowed slider value </td>
        <td> <code> modifier = { income_tax_max_factor = -0.25 } </code> </td>
        <td> Adjusts the maximum allowed slider value for this budget item. Applies after flat modifiers are applied. </td>
        <td> The different [type]s are: upper_strata_income_tax, middle_strata_income_tax, lower_strata_income_tax, income_tax, sales_tax, corporate_tax, import_tariff, export_tariff, military_spending, research_spending, construction_spending, and subsidies_spending </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> [Type]_min_modifier </td>
        <td> Integer <br> Flat number to add to the minimum allowed slider value </td>
        <td> <code> modifier = { import_tariff_min_modifier = 120.0 } </code> </td>
        <td> Adjusts the minimum allowed slider value for this budget item. Base min values for non-tariff items is 0. Tariffs are -100. </td>
        <td> The different [type]s are: upper_strata_income_tax, middle_strata_income_tax, lower_strata_income_tax, income_tax, sales_tax, corporate_tax, import_tariff, export_tariff, military_spending, research_spending, construction_spending, and subsidies_spending </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> [Type]_min_factor </td>
        <td> Percentage <br> Percentage factor to adjust the minimum allowed slider value </td>
        <td> <code> modifier = { subsidies_min_factor = 0.25 } </code> </td>
        <td> Adjusts the minimum allowed slider value for this budget item. Applies after flat modifiers are applied. This factor uses the *remaining* value, so if the min is 10, and 90 remaining, then a factor of 0.5 will result in adding 45 to the min value (working off of the 90 remaining).</td>
        <td> The different [type]s are: upper_strata_income_tax, middle_strata_income_tax, lower_strata_income_tax, income_tax, sales_tax, corporate_tax, import_tariff, export_tariff, military_spending, research_spending, construction_spending, and subsidies_spending </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> banking_confidence_modifier </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> consumer_confidence_modifier </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> investment_confidence_modifier </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> tax_efficiency_factor </td>
        <td> 1, at most 2 </td>
        <td> <code> modifier = { tax_efficiency_factor = 0.05 } </code> <br> 5% more of the taxes owed is collected </td>
        <td> Share of the taxes owed that the government collects, before administrative capacity. Every country starts at 1, and bureaucracy laws lower it </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> corruption_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> bureaucratic_efficiency_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> administration_cost_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> military_equipment_cost_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> military_payroll_cost_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> interest_rate_modifier </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> interest_rate_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> domestic_interest_rate_modifier </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> domestic_interest_rate_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> foreign_interest_rate_modifier </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> foreign_interest_rate_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> upper_class_investment_contribution_factor </td>
        <td> </td>
        <td> </td>
        <td> Share of the upper class's income that goes into the investment pool. </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> sector_capital_mobility </td>
        <td> </td>
        <td> </td>
        <td> Added to <code>global.sector_capital_mobility_base</code> (0.2): the share of sectors' retained earnings that goes to the general investment pool instead of staying with the sector (M09, spec §13.2). For the financial-system laws. </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> bureaucratic_strain_factor </td>
        <td> </td>
        <td> </td>
        <td> Adds to the bureaucratic jobs the country needs per head. For the bureaucracy law. </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> slavery_banned </td>
        <td> </td>
        <td> </td>
        <td> Yes/no. Frees every slave. Set by the law that bans slavery; without it, slavery is allowed. </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> enslavement_allowed </td>
        <td> </td>
        <td> </td>
        <td> Yes/no. People can be enslaved. Set by Slave Trade and Colonial Slavery. </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> slave_trade_allowed </td>
        <td> </td>
        <td> </td>
        <td> Yes/no. Slaves can be bought from and sold to other countries. Set by Slave Trade. Without it, slaves are only sold between the country's own states. </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> slave_trade_banned </td>
        <td> </td>
        <td> </td>
        <td> Yes/no. Nobody is enslaved or traded with other countries, whatever the law says. Set by the Slave Trade Treaty: call slave_treaty_sign, not add_ideas. </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> slavery_colonies_only </td>
        <td>  </td>
        <td>  </td>
        <td> Yes/no. Nobody can be a slave in the country's core states. Set by Colonial Slavery. </td>
        <td>  </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> slavery_emancipation </td>
        <td>  </td>
        <td>  </td>
        <td> Share of the remaining slaves freed a year, on top of 2% of their number when it began. Their children are born free. Gradual Emancipation has 6%. </td>
        <td>  </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> labor_bargaining_power </td>
        <td>  </td>
        <td>  </td>
        <td> Adds to workers' bargaining power in every state, which runs from -1 to 1 and falls with the share of workers who are slaves. High: wages rise even while some are out of work. Low: they don't rise even when hands are short. </td>
        <td> Meant for unions, laws and events. Nothing uses it yet. </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> marginalized_culture_qualifications_factor </td>
        <td> </td>
        <td> </td>
        <td> Adds to the multiplier on qualification gains for marginalised cultures (base -50%). </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> non_accepted_culture_qualifications_factor </td>
        <td> </td>
        <td> </td>
        <td> Adds to the multiplier on qualification gains for cultures that are neither primary nor promoted (base -10%). </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> peasant_qualifications_factor </td>
        <td> </td>
        <td> </td>
        <td> Adds to the multiplier on peasants' qualification gains. For serfdom (-100%) and estate society (-50%). </td>
        <td> </td>
        <td> Country </td>
    </tr>
<tr>
        <td> government_investment_efficiency_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> industry_construction_speed_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> industry_construction_cost_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> industry_upgrade_speed_factor - NOT IMPLEMENTED </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> industry_upgrade_cost_factor - NOT IMPLEMENTED </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> building_input_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> building_output_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> building_throughput_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> building_attractiveness_modifier </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> building_attractiveness_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> building_industrial_capacity_use_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> building_[type]_input_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> building_[type]_output_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> building_[type]_throughput_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> building_[type]_attractiveness_modifier </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> building_[type]_attractiveness_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> building_[type]_industrial_capacity_use_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> building_subsistence_agriculture_input_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> building_subsistence_agriculture_output_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> building_subsistence_farm_input_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> building_subsistence_farm_output_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> building_rice_paddy_input_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> building_rice_paddy_output_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> building_transport_industrial_capacity_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> building_transport_shipping_capacity_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> Country </td>
    </tr>
    <tr>
        <td> local_building_construction_speed_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> local_building_construction_cost_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> local_building_upgrade_speed_factor - NOT IMPLEMENTED </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> local_building_upgrade_cost_factor - NOT IMPLEMENTED </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> local_building_input_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> local_building_output_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> local_building_throughput_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> local_building_attractiveness_modifier </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> local_building_attractiveness_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> local_building_industrial_capacity_use_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> local_building_[type]_input_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> local_building_[type]_output_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> local_building_[type]_throughput_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> local_building_[type]_attractiveness_modifier </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> local_building_[type]_attractiveness_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> local_building_[type]_industrial_capacity_use_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> local_building_subsistence_agriculture_input_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> local_building_subsistence_agriculture_output_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> local_building_subsistence_farm_input_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> local_building_subsistence_farm_output_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> local_building_rice_paddy_input_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> local_building_rice_paddy_output_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> local_building_transport_industrial_capacity_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
    <tr>
        <td> local_building_transport_shipping_capacity_factor </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> </td>
        <td> State </td>
    </tr>
</table>

## Variables (Read-Only)
This is a list of variables that you can use if you want to grab a value from the economy system. Presume that they are read-only because if you change them at all, it could break things.
## Banking, base money and currency (M11–M12)

These content effects live in `_economy_effects_documentation.txt`. All use country scope. Ordinary money is real 1857 pounds at the economy scale (1,000 = GBP 1M); legacy government debt parameters use 1,000 times that unit.

| Effect | Inputs | Behaviour |
|---|---|---|
| `mint_base_money` | `x_temp`: requested positive nominal quantity; output `minted_temp`: actual nominal issuance | Market leader only. Law effectiveness scales the request; commodity backing caps issuance. Adds actual base money and credits treasury with actual / `price_level`. Initial seeding is not minting revenue. |
| `set_policy_rate` | `x_temp`: annual percent | Clamped to 0-30. Changes the bank's policy rate; its lending rate refreshes next month. |
| `lend_emergency_liquidity` | `x_temp`: real money | Solvent banks only, capped at 25% of performing loans less assistance already outstanding. The market issuer creates base money and bank reserves, without a treasury grant or extra capital. Assistance pays policy-rate interest and repays from excess liquidity, retiring base money. |
| `set_minting_level` | `x_temp`: 0-4 | Sets how much the market leader mints: 0, 1, 3, 5 or 10% of its coins a year. Paid monthly through the budget. |
| `currency_print_money` | None | Market leader only, once every 12 months; check `can_print_money`. Prints 10% of the coins into the treasury, weakens the currency, shakes banking confidence across the market, and suspends the monetary law's gold requirement for 12 months. |
| `buy_gold_reserves` | `x_temp`: real money; output `gold_spent_temp` | Market leader only, capped by the treasury. Turns treasury cash into physical reserves. |
| `bail_out_bank` | None | Pays `bank_bailout_cost` (refreshed by `bank_bailout_update`), or what the treasury has, into bank capital. Check `can_bail_out_banks`. |
| `recapitalize_bank` | `x_temp`: real money | Moves positive treasury cash into bank capital, capped by that cash. It does not borrow from the failed bank. |
| `default_debt` | `x_temp`: legacy government debt units; `country_temp`: creditor, or 0 for all | Same selection and caps as `remove_debt`, but writes foreign principal off against creditor bank capital. Use for bankruptcy or repudiation. Use `repay_debt` for treasury-funded repayment. |
| `join_market` | `x_temp`: country tag | Joins the destination's market. A market leader brings its members and full base stock; a member moves its GDP share. Converts base money at the ratio of price levels. Physical valuables move without currency conversion; country banks and their loans remain in place. |
| `leave_market` | None | Leaves with the country's GDP share of money and physical valuables, preserving the previous price level and exchange rate (including P < 1). Subject membership still follows the overlord's market. |

`reserve_ratio_modifier` is a fraction: 0.2 means a 20% reserve requirement. `bank_capital_requirement_modifier` adds to the default 0.08 capital requirement. `banking_confidence_modifier` sets the reserve target as a percentage of the country's real base-money share. `bank_update`, `bank_borrow` and the other bank internals are not content APIs. M12 supplies monetary-law coefficients; M13 supplies player controls and other financial-law coefficients.


M12 debt amounts remain borrower-real legacy `_k` units at the content API. The creditor's `money_lent_k@borrower` is in creditor-real units; it need not equal `debt_to_bank_k@creditor`. `add_debt`, `borrow_money`, repayment/removal, `default_debt` and `inherit_debt` convert using structural exchange rates. Foreign principal erodes with creditor inflation, not borrower inflation. Directly editing just one ledger is unsupported.

`currency_backing_requirement` is an absolute fraction; `currency_mint_effectiveness_factor` adds to 1; `currency_exchange_sensitivity_modifier` adds to 0.25. The market leader's modifiers govern its whole currency. Emergency liquidity keeps its separate M11 collateral cap. `currency_monthly` and its helpers are internals, not content APIs. Market wrappers preserve monetary pressure and do not apply an inflation haircut on joining.

For validation, `effect finance_tests = yes` includes five reversible currency checks; `effect eco_currency_report = yes` reports the current issuer, price level, exchange rate, reserves, trade and foreign ledgers without recomputing them.


## M13 government controls

All effects below run in country scope. They enforce law restrictions; none changes a law. Budget changes are forecasts until the monthly financial commitment. Do not call `government_budget_commit` or `government_transfers_monthly` from content.

| Effect | Temp inputs | Behaviour |
|---|---|---|
| `set_budget_adjustment` | `line_temp`, `level_temp` | Set a 0–4 adjustment and refresh the forecast. |
| `set_good_tariff` | `good_temp`, `level_temp`, `export_temp` | A definition good, level 0–4, and 0 import / 1 export. |
| `toggle_sales_tax_good` | `good_temp` | Toggle exemption for one good. Defaults to all goods taxable. |
| `toggle_sector_subsidy` | `sector_temp` | Toggle one industry's subsidy eligibility. Laws can prevent payment. |
| `set_sector_target` | `sector_temp`, `x_temp` | Utilisation 0–100; negative clears the override. Law-restricted. |
| `set_policy_rate` | `x_temp` | Annual percent 0–30; law-restricted. |
| `set_reserve_requirement` | `x_temp` | Fraction .01–1; law-restricted, refreshes lending capacity. |
| `mint_base_money` | `x_temp` | Nominal issuance request; returns `minted_temp`, respecting law/backing limits. |

The Budget tab's buttons set the level variables themselves and call `budget_update`. Content should use `set_budget_adjustment`.

Line ids: 0 income tax, 1 asset tax, 2 corporate tax, 3 sales tax, 4 operations, 5 procurement, 6 maintenance, 7 personnel, 8 patronage, 9 intelligence, 10 bureaucracy, 11 construction, 12 law/order, 13 education, 14 healthcare, 15 welfare, 16 public works, 17 research, 18 infrastructure, 19 sector subsidies, 20 development fund.

The legacy `change_*` budget effects now use the sign of `percent_change_temp` to move one adjustment, with no click PP fee. Legacy general tariff changes move every good one step. For exact settings, use the wrappers above. Endpoint modifier names, units and defaults are documented in the M13 milestone and `budget_clamp`; never infer pounds-per-person from a per-thousand coefficient.

## M17 branches and monopolies

Call these from the country's scope. Companies are ids in the country's `companies` array.

| Effect | Temp inputs | Behaviour |
|---|---|---|
| `company_nationalize` | `company_temp` | The government buys a company here. A foreign branch is cut off from its parent, which gets the price unless the countries are at war, and the parent's country gets the `nationalized_our_companies` opinion. |
| `company_state_buy_out` | `fs_state`, `fs_b` (the industry) | The government buys half of what a state's local owners have of an industry. A state company in that industry takes it over, founded if there's none. Gives `cid`, the company, or 0. |
| `company_state_downsize` | `fs_state`, `fs_b` | Takes down up to one level of an industry that the government's companies own in a state, with no refund. Gives `fs_down_size`, what it took down. Update the state and the sectors afterwards, like `eco_ui_state_downsize` does. |
| `state_category_upgrade_start` | state scope | Its controller's government starts paying to move the state up a category, if `state_category_upgrade_check` finds nothing in the way (`uc_why` 0). For a free upgrade right away, use `increase_state_category`. |
| `state_category_upgrade_stop` | state scope | Stops it. What was paid is lost. |
| `state_building_start` | state scope; `sb_b`: `token:infrastructure`, `token:air_base`, `token:anti_air_building` or `token:radar_station` | Its controller's government starts paying for a level of it, if `state_building_check` finds nothing in the way (`sb_why` 0). |
| `state_building_stop` | state scope; `sb_b` | Stops it. What was paid is lost. |
| `state_building_add` | state scope; `sb_b` | A level of it, free and right away. |
| `state_homes_order` | state scope | Its owner's government starts paying for public homes there: 5% of what the state needs, over 12 months. `state_homes_order_quote` says what they'd cost (`ho_size`, `ho_cost`, `ho_bill`) and why it can't (`ho_why`). |
| `state_homes_order_stop` | state scope | Stops it. Finished homes stay. |
| `state_settlement_order` | state scope | Its owner's government starts paying for everyone who moves there, and twice as many are drawn. `state_settlement_quote` says how many more people have land or a job there (`se_room`, thousands), what a thousand settlers cost (`se_each`) and why it can't (`se_why`). |
| `state_settlement_stop` | state scope | Stops it. People who already came are paid for until the owner's next turn, up to three months. |
| `state_land_sell` | state scope | Sells idle farmland, up to a tenth of the state's, to the country's investors. The price goes to the treasury. `state_land_quote` gives `sl_size`, `sl_price` and `sl_why`. |
| `state_forest_policy_set` | state scope; `x_temp`: 0 automatic, 1 Clear, 2 Keep, 3 Regrow | What happens to the state's forest. Laws can still forbid clearing. |
| `company_branches_cut_off` | `co_home`: a country, or 0 for all | Every branch here of that country's companies becomes an independent public company. Their parents get nothing. |
| `company_grant_monopoly` | `company_temp` | Gives a company the monopoly of its primary industry here. Does nothing if another company has it. |
| `company_revoke_monopoly` | `company_temp` | Ends its monopoly. |

| Modifier | What it does |
|---|---|
| `foreign_company_limit` | Added to the share of an industry foreign branches can hold here (0.25). At 1 there's no limit. |
| `profit_repatriation` | Added to the share of their dividends branches can send home (0.6). |
