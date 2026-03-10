import random

attack_spelare = ["Slag", "Spark", "Eldklot", "Heal"]
skador_spelare = [5, 10, 20] 
energi_cost = [10, 30, 40]
energi_spelare = 100




attack_zombie = ['Biter', 'Slå', 'Attack med laserpinne', 'Attack med 850 som kostar 45000']
skador_zombie = [7, 10, 15, 20]


hp_spelare = 100
hp_monster = 100

print("--- FIGHT START ---")

while hp_spelare > 0 and hp_monster > 0:
    val_spelare = random.choice([0, 1, 2, 3])
    
    if val_spelare == 3:
        hp_spelare += 10
        print(f"Du använder {attack_spelare[val_spelare]}! Monstern tar 0 skada. Men du ska heala med 10 hp.")
    else:
        skada_spelare = skador_spelare[val_spelare]
        hp_monster -= skada_spelare
        print(f"Du använder {attack_spelare[val_spelare]}! Monstern tar {skada_spelare} skada.")

        if hp_monster > 0:
            val_zombie = random.choice([0, 1, 2, 3])
            skada_zombie = skador_zombie[val_zombie]
            hp_spelare -= skada_zombie
            print(f"Monster är lite sur. Han attackerar dig med attacked: {attack_zombie[val_zombie]}. Du tar {skada_zombie} skada")
            print(f"Monstret biter dig! Du tar 15 skada.")
    
    print(f"Din HP: {hp_spelare} | Monster HP: {hp_monster}\n")

if hp_spelare > 0:
    print("Du vann!")
else:
    print("Du dog...")