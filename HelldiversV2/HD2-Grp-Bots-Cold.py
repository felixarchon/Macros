#Macropad, Hotkeys - Helldivers 2 - Early Automaton Group Build
from HD2_Stratagem_List_v2 import SupportWeapons, Sentries, Orbitals, Missions, Backpacks, Eagles, Functions

none = (0x000000, '', [])

app = {
    'name' : 'HD2 - Bots Cold',
    'macros' : [
        # 1st row ----------
        SupportWeapons.ExpendableAntiTank,
        SupportWeapons.Nova,
        Backpacks.ShieldGenerator,

        # 2nd row ----------
        Sentries.Rocket,
        Sentries.AutoCannon,
        SupportWeapons.Railgun,

        # 3rd row ----------
        Orbitals.RailCannon,
        Orbitals.Precision,
        Eagles.Bomb_500kg,

        # 4th row ----------
        Missions.Resupply,
        Functions.WW_LEFT,
        Missions.Reinforce,
        
        # Encoder button ---
        Functions.DropBackpack,
    ]
}