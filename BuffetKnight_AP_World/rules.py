from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import (CollectionState, LocationProgressType)
from worlds.generic.Rules import add_rule, set_rule

if TYPE_CHECKING:
    from .world import BKWorld


def set_all_rules(world: BKWorld) -> None:
    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_all_event_rules(world)
    set_completion_condition(world)

def set_all_entrance_rules(world: BKWorld) -> None:
    
    #====== Skills ========
    def skill_bomb(state: CollectionState) -> bool:
        return state.has("Have_Bomb", world.player)

    def skill_heal(state: CollectionState) -> bool:
        return state.has("Have_Heal", world.player)

    def skill_shock(state: CollectionState) -> bool:
        return state.has("Have_Shock", world.player)
    
    def skill_bounce(state: CollectionState) -> bool:
        return state.has("Have_Bounce", world.player)
    
    def skill_shell(state: CollectionState) -> bool:
        return state.has("Have_Shell", world.player)

    def all_skills_base(state: CollectionState) -> bool:
        return skill_bomb(state) and skill_heal(state) and skill_shock(state) and skill_bounce(state) and skill_shell(state)

    def all_skill_upgrades(state: CollectionState) -> bool:
        return state.has_all(("Have_Heal_Upgrade", "Have_Bomb_Upgrade", "Have_Bounce_Upgrade", "Have_Shock_Upgrade", "Have_Shell_Upgrade"), world.player)

    #====== Game Progression =======
    def all_ingredients_collected(state: CollectionState) -> bool:
        return state.has_all(("Ambrosial Herb", "Fiery Pepper", "Celestial Sugar", "M.S.G.", "Abyssal Salt"), world.player)

    def reached_pre_end_game(state: CollectionState) -> bool:
       return state.has("Demon_Chef_Defeated", world.player) 
    
    #====== Area Access ========
    def can_access_overworld_2(state: CollectionState) -> bool:
        if world.options.hard_mode:
            return state.has_any(("Have_Bomb", "Have_Shell", "Have_Bounce", "Reaper's Meal Ticket",
                                  "Dungeon_2_Access",
                                  ), world.player)
        else:
            return state.has_any(("Have_Bomb", "Have_Shell", "Have_Bounce", "Reaper's Meal Ticket", ), world.player)

    def can_access_overworld_3(state: CollectionState) -> bool:
        # Geyser Access to Sky Area
        if world.options.hard_mode:
            return True
        else:
            return skill_bomb(state)

    def can_access_casino_dungeon(state: CollectionState) -> bool:
        return skill_bomb(state)

    def can_access_secret_dungeon(state: CollectionState) -> bool:
        #Cheese, Reach Music Rocks, Reach stone pillars
        return can_access_overworld_2(state) and skill_bomb(state) and skill_shock(state)

    #===== Reaching the End ========
    def swamp_endgame_access(state: CollectionState) -> bool:
           if world.options.goal == 1: return False
           if not reached_pre_end_game(state): return False
           if not state.has("Gastronomancy Essence", world.player): return False
           return True

    def casino_endgame_access(state: CollectionState) -> bool:
            #Accesible in Advanced Mode
            if not all_ingredients_collected(state): return False
            if not all_skills_base(state): return False #Progress through Casino Dungeon
            if not all_skill_upgrades(state): return False #Progress through Casino Dungeon
            if not state.has("Gastronomancy_Potion_Get", world.player): return False #Witch End 
            if not state.has("Forbidden_Insight_Get", world.player): return False #All Relics
            return True

    set_rule(world.get_entrance("Overworld_2_Connection"), can_access_overworld_2)
    set_rule(world.get_entrance("Overworld_3_Connection"), can_access_overworld_3)

    set_rule(world.get_entrance("Desert_Dungeon_Entrance"), lambda state: state.has("Desert_Dungeon_Entry_Permission", world.player))
    set_rule(world.get_entrance("Desert_Dungeon_Gate"), lambda state: state.has_all(("Temple Key 1", "Temple Key 2"), world.player))
    set_rule(world.get_entrance("Desert_Boss_Gate"), lambda state: state.has("Meat Effigy", world.player))

    set_rule(world.get_entrance("Factory_Dungeon_Entrance"), lambda state: state.has("Factory Key", world.player))
    set_rule(world.get_entrance("Ocean_Dungeon_Entrance"), lambda state: state.has("Note in a Bottle", world.player))

    set_rule(world.get_entrance("Tower_Dungeon_Entrance"), lambda state: state.has("Mysterious_Fried_Chicken_Get", world.player))
    set_rule(world.get_entrance("Tower_Dungeon_Boss_Door"), lambda state: state.has("Tower Master Key", world.player))

    set_rule(world.get_entrance("Casino_Dungeon_Entrance"), can_access_casino_dungeon)

    set_rule(world.get_entrance("Castle_Vault_Entrance"), skill_bomb)
    set_rule(world.get_entrance("Hermit_Cave_Entrance"), lambda state: state.has_any(("Stainless Steel Knife", "Ultimaxcalibur(TM)"), world.player))

    set_rule(world.get_entrance("Poison_Cave_Entrance"), lambda state: state.has_all(("Have_Bomb", "Have_Heal"), world.player))
    set_rule(world.get_entrance("Desert_Pit_Entrance"), skill_bomb)
    set_rule(world.get_entrance("Sky_Nest_Entrance"), lambda state: state.has_all(("Have_Bomb", "Have_Bounce"), world.player))


    set_rule(world.get_entrance("Swamp_Endgame_Entrance"), swamp_endgame_access)
    set_rule(world.get_entrance("Casino_Endgame_Entrance"), casino_endgame_access)

    #Secret Dungeon
    set_rule(world.get_entrance("Secret_Dungeon_Entrance"), can_access_secret_dungeon)
 

def set_all_location_rules(world: BKWorld) -> None:
    
     #====== Skills ========
    def skill_bomb(state: CollectionState) -> bool:
        return state.has("Have_Bomb", world.player)

    def skill_heal(state: CollectionState) -> bool:
        return state.has("Have_Heal", world.player)

    def skill_shock(state: CollectionState) -> bool:
        return state.has("Have_Shock", world.player)
    
    def skill_bounce(state: CollectionState) -> bool:
        return state.has("Have_Bounce", world.player)
    
    def skill_shell(state: CollectionState) -> bool:
        return state.has("Have_Shell", world.player)

    ore_array = ["Mineral Ore 1","Mineral Ore 2","Mineral Ore 3","Mineral Ore 4","Mineral Ore 5","Mineral Ore 6","Mineral Ore 7","Mineral Ore 8","Mineral Ore 9"]

    def blacksmith_ore_2(state: CollectionState) -> bool:
        ore_count = 0
        for item in ore_array:
            if state.has(item, world.player): ore_count += 1
        return ore_count >= 2

    def blacksmith_ore_5(state: CollectionState) -> bool:
        ore_count = 0
        for item in ore_array:
            if state.has(item, world.player): ore_count += 1
        return ore_count >= 5

    def blacksmith_ore_9(state: CollectionState) -> bool:
        ore_count = 0
        for item in ore_array:
            if state.has(item, world.player): ore_count += 1
        return ore_count >= 9

    set_rule(world.get_location("Town_Blacksmith_Weapon_Upgrade_1"), blacksmith_ore_2)
    set_rule(world.get_location("Town_Blacksmith_Weapon_Upgrade_2"), blacksmith_ore_5)

    set_rule(world.get_location("Swamp_Potion_Upgrade_1"), lambda state: state.has("Fruitful Essence", world.player))
    set_rule(world.get_location("Swamp_Potion_Upgrade_2"), lambda state: state.has("Molten Essence", world.player))
    set_rule(world.get_location("Swamp_Potion_Upgrade_3"), lambda state: state.has("Bubble Gum Essence", world.player))
    set_rule(world.get_location("Swamp_Potion_Upgrade_4"), lambda state: state.has("Voltaic Essence", world.player))
    set_rule(world.get_location("Swamp_Potion_Upgrade_5"), lambda state: state.has("Ocean Essence", world.player))

    set_rule(world.get_location("Wasteland_Field_1_North"), lambda state: state.has_any(("Witch's Brew", "Have_Bounce"), world.player))

    set_rule(world.get_location("Forest_Field_Pond"), skill_shock)
    set_rule(world.get_location("Forest_Field_Tree"), lambda state: state.has_any(("Have_Bomb", "Have_Bounce"), world.player))


    set_rule(world.get_location("Desert_Field_Pond"), lambda state: state.has_any(("Have_Bomb", "Witch's Brew"), world.player))
    set_rule(world.get_location("Desert_Field_Ledge"), lambda state: state.has_any(("Have_Bomb", "Have_Bounce"), world.player))
    set_rule(world.get_location("Desert_Field_Centre_Buried"), skill_bomb)

    set_rule(world.get_location("Desert_Camp_Leader"), lambda state: state.has("Red Juicy Tomato", world.player))

    set_rule(world.get_location("Mountain_Field_1_Tree"), lambda state: state.has_any(("Have_Bomb", "Have_Bounce"), world.player))
    set_rule(world.get_location("Mountain_Field_2_Ledge"), lambda state: state.has_all(("Have_Bomb", "Have_Bounce"), world.player))

    set_rule(world.get_location("Sky_Town_Cafe"), lambda state: state.has("Stinky Berry", world.player))
    set_rule(world.get_location("Sky_House"), lambda state: state.has("Bag of Crunchy Chips", world.player))

    set_rule(world.get_location("City_Field_1_Waterfall"), lambda state: state.has_all(("Have_Bomb", "Have_Shell"), world.player))
    set_rule(world.get_location("City_Hermit_Weapon_Upgrade"), blacksmith_ore_9)

    set_rule(world.get_location("City_Sewers_Lab"), lambda state: state.has("Witch's Brew", world.player))
    set_rule(world.get_location("Factory_Dungeon_5_Upper_Floor"), skill_bomb)

    set_rule(world.get_location("Beach_Field_1"), skill_bounce)
    set_rule(world.get_location("Beach_Field_3_Secretary"), lambda state: state.has("Jolly Meal Delivery", world.player))

    set_rule(world.get_location("Tower_Ground_Boss_Key"), lambda state: state.has("Storage Key", world.player))

    #Advanced Logic
    if world.options.hard_mode:
        set_rule(world.get_location("Beach_Field_Crossroads"), True)
        set_rule(world.get_location("Fishing_Prize"), lambda state: state.has_any(("Have_Shock","Dungeon_3_Access"), world.player))
        set_rule(world.get_location("City_Sewers_North"), lambda state: state.has_any(("Have_Shock","Dungeon_3_Access"), world.player))
        
        set_rule(world.get_location("Forest_Field_Cave"), lambda state: state.has_any(("Have_Bomb","Dungeon_2_Access"), world.player))
        set_rule(world.get_location("Forest_Field_Civet"), lambda state: state.has_any(("Have_Bomb","Dungeon_2_Access"), world.player))
        set_rule(world.get_location("Forest_Field_Beach"), lambda state: state.has_any(("Have_Bomb","Dungeon_2_Access"), world.player))
        set_rule(world.get_location("Town_Cave"), lambda state: state.has_any(("Have_Bomb","Dungeon_2_Access"), world.player))
        set_rule(world.get_location("Wasteland_Field_2_South"), lambda state: state.has_any(("Have_Bomb","Dungeon_2_Access"), world.player))
        set_rule(world.get_location("Desert_Tunnel"), lambda state: state.has_any(("Have_Bomb","Dungeon_2_Access"), world.player))
        set_rule(world.get_entrance("Sea_Clam_Cave_Entrance"), lambda state: state.has_any(("Have_Shell","Dungeon_5_Access"), world.player))

        def mountain_challenge_cave_access(state) -> bool:
            access = False
            treasure = True
            if state.has("Have_Bounce_Upgrade", world.player):
                access = True
                treasure = True
            if state.has_all(("Ultimaxcalibur(TM)", "Shish-Kebab"), world.player):
                access = True
                treasure = True
            if state.has("Dungeon_3_Access", world.player): #Maybe too difficult?
                #access = True
                #treasure = True
                pass
            return access and treasure
        
        set_rule(world.get_location("Mountain_Challenge_Cave"), mountain_challenge_cave_access)

        def desert_challenge_cave_access(state) -> bool:
            access = False
            treasure = False
            if state.has("Have_Bomb_Upgrade", world.player):
                access = True
                treasure = True
            if state.has("Have_Bomb", world.player): treasure = True
            if state.has("Dungeon_2_Access", world.player): access = True
            if state.has_all(("Ultimaxcalibur(TM)", "Shish-Kebab"), world.player): access = True

            return access and treasure
        
        set_rule(world.get_location("Desert_Challenge_Cave"), desert_challenge_cave_access)

        #Unchanged 
        set_rule(world.get_location("Mountain_Field_Cave"), skill_bomb)
        set_rule(world.get_location("Beach_Cave_1"), skill_bomb)
        set_rule(world.get_entrance("Sewer_Den_Entrance"), skill_shock)

    else:
        set_rule(world.get_location("Beach_Field_Crossroads"), skill_bomb)
        set_rule(world.get_location("Fishing_Prize"), skill_shock)
        set_rule(world.get_location("City_Sewers_North"), skill_shock)
        set_rule(world.get_location("Forest_Field_Cave"), skill_bomb)
        set_rule(world.get_location("Forest_Field_Civet"), skill_bomb)
        set_rule(world.get_location("Forest_Field_Beach"), skill_bomb)
        set_rule(world.get_location("Town_Cave"), skill_bomb)
        set_rule(world.get_location("Wasteland_Field_2_South"), skill_bomb)
        set_rule(world.get_location("Desert_Tunnel"), skill_bomb)
        set_rule(world.get_location("Mountain_Field_Cave"), skill_bomb)
        set_rule(world.get_location("Beach_Cave_1"), skill_bomb)
        set_rule(world.get_entrance("Sewer_Den_Entrance"), skill_shock)
        set_rule(world.get_entrance("Sea_Clam_Cave_Entrance"), skill_shell)
        set_rule(world.get_location("Mountain_Challenge_Cave"), lambda state: state.has("Have_Bounce_Upgrade", world.player))
        set_rule(world.get_location("Desert_Challenge_Cave"), lambda state: state.has("Have_Bomb_Upgrade", world.player))


    #Force exclude locations (MISSABLE)
    world.get_location("Stomach_Dungeon_Cave").progress_type = LocationProgressType.EXCLUDED
    world.get_location("Stomach_Dungeon_Intestines").progress_type = LocationProgressType.EXCLUDED

    if world.options.exclude_secret:
        world.get_location("Secret_Gallery").progress_type = LocationProgressType.EXCLUDED
        world.get_location("Secret_End").progress_type = LocationProgressType.EXCLUDED

    #Fixed locations - not included
    #set_rule(world.get_location("Swamp_Ingredients_Gathered"), all_ingredients_collected)
    #set_rule(world.get_location("Swamp_Witch_Relics_Gathered"), lambda state: state.has_all(["Relic Fragment 1", "Relic Fragment 2", "Relic Fragment 3", "Relic Fragment 4", "Relic Fragment 5", "Relic Fragment 6"], world.player))
    #set_rule(world.get_location("Swamp_Witch_End_Game"), lambda state: state.has_all(["Endgame_Reached", "Gastronomancy Essence"], world.player))

    #Completely disabled
    #set_rule(world.get_location("City_Fast_Food_Purchase"), True)

def set_all_event_rules(world: BKWorld) -> None:

    set_rule(world.get_location("Event_Desert_Dungeon_Entry_Permission"), lambda state: state.has("Red Juicy Tomato", world.player))
    set_rule(world.get_location("Event_Gastronomancy_Potion_Get"), lambda state: state.has_all(("Demon_Chef_Defeated", "Gastronomancy Essence"), world.player))
    set_rule(world.get_location("Event_Forbidden_Insight_Get"), lambda state: state.has_all(("Relic Fragment 1","Relic Fragment 2","Relic Fragment 3","Relic Fragment 4","Relic Fragment 5"), world.player))
    set_rule(world.get_location("Event_Mysterious_Fried_Chicken_Get"), lambda state: state.has_all(("Ambrosial Herb","Fiery Pepper","Celestial Sugar","M.S.G.","Abyssal Salt"), world.player))

    set_rule(world.get_location("Event_Bomb_Upgrade"), lambda state: state.has_all(("Chilli Bomb", "Molten Potion"), world.player))
    set_rule(world.get_location("Event_Heal_Upgrade"), lambda state: state.has_all(("Heartful Fruit", "Fruitful Potion"), world.player))
    set_rule(world.get_location("Event_Bounce_Upgrade"), lambda state: state.has_all(("Bouncy Gum", "Bubble Gum Potion"), world.player))
    set_rule(world.get_location("Event_Shock_Upgrade"), lambda state: state.has_all(("Lemon Shock", "Voltaic Potion"), world.player))
    set_rule(world.get_location("Event_Shell_Upgrade"), lambda state: state.has_all(("Chitin Shell", "Oceanic Potion"), world.player))

    set_rule(world.get_location("Event_Bomb"), lambda state: state.has_any(("Chilli Bomb", "Molten Potion"), world.player))
    set_rule(world.get_location("Event_Heal"), lambda state: state.has_any(("Heartful Fruit", "Fruitful Potion"), world.player))
    set_rule(world.get_location("Event_Bounce"), lambda state: state.has_any(("Bouncy Gum", "Bubble Gum Potion"), world.player))
    set_rule(world.get_location("Event_Shock"), lambda state: state.has_any(("Lemon Shock", "Voltaic Potion"), world.player))
    set_rule(world.get_location("Event_Shell"), lambda state: state.has_any(("Chitin Shell", "Oceanic Potion"), world.player))

def set_completion_condition(world: BKWorld) -> None:
    world.multiworld.completion_condition[world.player] = lambda state: state.has("Endgame_Reached", world.player)
