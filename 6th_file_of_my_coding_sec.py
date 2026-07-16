"""
====================================
         MINI RPG v1.6
====================================

Developer : Saksham
Engine    : Python 3

Description:
Mini RPG is a text-based survival game
where you battle dangerous zombies,
earn coins and XP, level up, collect
weapons, open mystery chests, defeat
bosses, and become stronger with
every fight.

Current Features:
✓ Zombie rarity system
✓ Different zombie damage & rewards
✓ Boss Zombie (Zombie King)
✓ Weapon system
✓ Weapon equip menu
✓ Chest loot system
✓ Inventory system
✓ Shop system
✓ Level-locked weapons
✓ XP & Level system
✓ Health system
✓ Statistics menu
✓ Help menu
✓ ASCII title screen

Planned Features:
• Zombie Health System
• Turn-Based Combat
• Shield Effects
• Medkit Inventory System
• Better Battle Effects

Version: 1.6
Status : Stable Release

====================================
"""
import random
import time
inventory = []
player_weapons = []
boss_defeated = []
player = {
    "health" : 100,
    "coins" : 0,
    "xp" : 0,
    "level" : 1
}
shop_items = {
    1: {"name": "❤️ medkit", "price": 25, "level": 1},
    2: {"name": "⚪ iron sword", "price": 50, "level": 1},
    3: {"name": "🔵 steel sword", "price": 100, "level": 3},
    4: {"name": "🟣 diamond sword", "price": 200, "level": 6},
    5: {"name": "🟠 dragon blade", "price": 500, "level": 10}
}
loot = [
    "⚪ iron sword",
    "⚪ iron sword",
    "⚪ iron sword",
    "⚪ iron sword",

    "🔵 steel sword",
    "🔵 steel sword",
    "🔵 steel sword",

    "🟣 diamond sword",

    "🟠 dragon blade",
    
    "❤️ medkit",
    "❤️ medkit",
    "❤️ medkit",

    "🛡️ magic shield"
]
zombie_pool = [
    "🧟 Walker",
    "🧟 Walker",
    "🧟 Walker",
    "🧟 Walker",
    "🧟 Walker",
    
    "☣️ Toxic Zombie",
    "☣️ Toxic Zombie",
    "☣️ Toxic Zombie",
    
    "🩻 Skeleton",
    "🩻 Skeleton",

    "👹 Mutant"
]
zombie_stats = {
    "🧟 Walker": {"damage": 10, "reward":10},
    "☣️ Toxic Zombie": {"damage": 15, "reward": 20},
    "🩻 Skeleton": {"damage": 20, "reward": 30},
    "👹 Mutant": {"damage": 30, "reward": 50}
}
current_zombie = random.choice(list(zombie_stats.keys()))
weapon = [
    "⚪ iron sword",
    "🔵 steel sword",
    "🟣 diamond sword",
    "🟠 dragon blade"
]
weapon_stats = {
    "👊 Fists": {"damage": 10, "reward": 15},
    "⚪ iron sword": {"damage": 20, "reward": 20},
    "🔵 steel sword": {"damage": 30, "reward": 30},
    "🟣 diamond sword": {"damage": 45, "reward": 45},
    "🟠 dragon blade": {"damage": 70, "reward": 70} 
}
boss_zombie = [
    "👑ZOMBIE KING"
]
boss_stats = {
    "👑ZOMBIE KING": {"damage": 50, "reward": 200, "xp": 50}
}
equipped_weapon = "👊 Fists"
def slow_print(text, delay=0.03):
    for latter in text:
            print(latter, end="", flush=True)
            time.sleep(delay)
    print()
time.sleep(1)
slow_print("Wait we are initializing the game")
time.sleep(3)
print(r">>============================================================================================================================<<")
print(r"||                                                                                                                            ||")
print(r"||      __  __ ___ _   _ ___   ____  ____   ____    __      ___      __     __      __   __    __     __      __              ||")
print(r"||     |  \/  |_ _| \ | |_ _| |  _ \|  _ \ / ___|   \ \    / / |    / /     \ \    / /  /_ |   / /    / /_    / /             ||")
print(r"||     | |\/| || ||  \| || |  | |_) | |_) | |  _     \ \  / /| |   / /       \ \  / /    | |  / /_   | '_ \  | '_ \           ||")
print(r"||     | |  | || || |\  || |  |  _ <|  __/| |_| |     \ \/ / | |__/ /         \ \/ /     | | | '_ \  | (_) | | (_) |          ||")
print(r"||     |_|  |_|___|_| \_|___| |_| \_\_|    \____|      \__/  |_____/           \__/      |_|  \___/   \___/   \___/           ||")
print(r"||                                                                                                                            ||")
print(r"||                                      🚀 VERSION 1.6 🚀                                                                    ||")
print(r"||                                                                                                                            ||")
print(r">>============================================================================================================================<<")
while True:
    print("══════════════════════════════")
    print("       📃MAIN MENU")
    print("⚔️ fight     💊 heal")
    print("📦 chest     🎒 inventory")
    print("🛡️ equip     📊 stats")
    print("❓ help      🚪 exit")
    print("🛒 shop")
    print("══════════════════════════════")
    choice = input("⚔️ Adventurer, what is your next move: ").lower()
    if choice == "fight":
        current_zombie = random.choice(zombie_pool)
        damage = weapon_stats[equipped_weapon]["damage"]
        zombie_damage = zombie_stats[current_zombie]["damage"]
        zombie_reward = zombie_stats[current_zombie]["reward"]
        protection = damage // 10
        zombie_damage -= protection
        if zombie_damage < 1:
            zombie_damage = 1
        slow_print("🚨ZOMBIE ATTACK!🚨")
        slow_print(f"{current_zombie} appeared!")
        player["health"] -= zombie_damage
        print(f"❤️ Health: {player['health']}/100")
        player["coins"] += zombie_reward
        player["xp"] += 10
        if player["xp"] >= 100:
            player["level"] += 1
            player["xp"] -= 100

            slow_print("🎉 level up!")
            slow_print(f"🥇 you reached Level {player['level']}!")
            player["coins"] += 50
            print("🎁 +50 bonus coins")  
            boss_damage = boss_stats["👑ZOMBIE KING"]["damage"]
            boss_reward = boss_stats["👑ZOMBIE KING"]["reward"]
            boss_xp = boss_stats["👑ZOMBIE KING"]["xp"]
        if player["level"] % 5 == 0 and player["level"] not in boss_defeated:
            boss_damage = boss_stats["👑ZOMBIE KING"]["damage"]
            boss_reward = boss_stats["👑ZOMBIE KING"]["reward"]
            boss_xp = boss_stats["👑ZOMBIE KING"]["xp"]
            slow_print("🚨 BOSS ENCOUNTER!")
            slow_print("👑 ZOMBIE KING HAS APPEARED!")
            player["health"] -= boss_damage
            if player["health"] <= 0:
                print("💀 YOU WERE DESTROYED BY THE ZOMBIE KING!")
                break
            print(f"❤️ Health: {player['health']}/100")
            player["coins"] += boss_reward
            player["xp"] += boss_xp

            while player["xp"] >= 100:
                player["xp"] -= 100
                player["level"] += 1
                slow_print(f"🎉 LEVEL UP! Level {player['level']}")
            boss_defeated.append((player["level"] // 5) * 5)
        print(f"💰 Coins: {player['coins']}")
        print(f"🧟 zombie dealt {zombie_damage} damage!")
        print(f"⚔️ weapon: {equipped_weapon}")
        print(f"💥your dealt: {damage} damage!")
        print(f"💰 coins earned: {zombie_reward}")
        print("🏆ZOMBIE DEFEATED!")
        if player["health"] <= 20 and player["health"] > 0:
            print("⚠️ WARNING! Health Critical!")
            print("💊 Use heal soon!")
        if player["health"] <= 0:
            print("💀YOU DIED!")
            print("🧟 The zombies won...")
            break
    elif choice == "equip":
        player_weapons.clear()

        for item in inventory:
            if item in weapon:
                player_weapons.append(item)
        player_weapons = list(set(player_weapons))
        if len(player_weapons) == 0:
            print("❌ you have no weapons!")
        elif len(player_weapons) == 1:
            equipped_weapon = player_weapons[0]
            print(f"⚔️ Auto equipped: {equipped_weapon}")
        else:
            print("choose a weapon: ")
            for i, weapon_name in enumerate(player_weapons):
                dmg = weapon_stats[weapon_name]["damage"]
                print(f"{i + 1}. {weapon_name} ({dmg} DMG)")
            try:
                choice_num = int(input("select weapon number: "))

                if 1 <= choice_num <= len(player_weapons):
                    equipped_weapon = player_weapons[choice_num - 1]
                    print(f"⚔️ Equipped: {equipped_weapon}")
                else:
                    print("❌ invalid weapon number")
            
            except ValueError:
                print("❌ Please enter an number!")
    elif choice == "heal":
        if "❤️ medkit" in inventory:
            inventory.remove("❤️ medkit")

            player["health"] += 20

            if player["health"] > 100:
                player["health"] = 100
            
            slow_print("💊MEDKIT USED!")
            print("+20 HEALTH")
            print(f"🩹 Medkit left: {inventory.count('❤️ medkit')}")
        else:
            print("❌ you dont have any medkits!")
    elif choice == "stats":
        print(f"health : {player['health']}/100")
        print(f"coins : {player['coins']}")
        print(f"⭐ xp: {player['xp']}/100")
        print(f"🥇 level: {player['level']}")
        print(f"weapon: {equipped_weapon}")
        print(f"🎒 Items: {inventory}")
    elif choice == "chest":
        if player["coins"] >= 20:
            player["coins"] -= 20

            loot_found = random.choice(loot)
            inventory.append(loot_found)

            slow_print("📦 Opening chest....")
            time.sleep(1)
            slow_print("✨ Something is inside....")
            time.sleep(1)
            print(f"🎉 you found: {loot_found}")
        else:
            slow_print("💰Not enough money!")
            time.sleep(2)
            print("Chest cost: 20 coins")
    elif choice == "inventory":
        player_weapons.clear()

        for item in inventory:
            if item in weapon:
                player_weapons.append(item)
        if len(inventory) == 0:
            slow_print("🎒 your inventory is empty")
        else:
            item_count = {}

            for item in inventory:
                item_count[item] = item_count.get(item, 0) + 1
            print("════ INVENTORY ════")

            for item, count in item_count.items():
                print(f"{item} x {count}")

            print("═══════════════════")
            print(f"🎒items: {len(inventory)}")
    elif choice == "help":
        slow_print("🆘COMMANDS AVAILABLE: ")
        print("fight - if you enter this command you will fight a zombie")
        time.sleep(0.5)
        print("heal - if you enter this command you will heal yourself ")
        time.sleep(0.5)
        print("stats - if you enter this command you able to see your health and coins")
        time.sleep(0.5)
        print("exit - if you enter this command you exit the game")
        time.sleep(0.5)
        print("MINI RPG - TERMS & CONDITIONS")
        print("⚠️ WARNING:")
        time.sleep(0.5)
        print("Zombies do not follow human rights.")
        print("Health Was Limit To 100 so if you heal at 100 it not becoms 120 it remains 100")

        print("📜 RULES:")

        print("This game is made for learning and entertainment.")
        print("Zombies may attack at any time.")
        print("The developer is not responsible for:")
        print("Lost health ❤️")
        print("Lost coins 💰")
        print("Zombie-related injuries 🧟")
        print("Progress is not saved between sessions.")
        print("BUG REPORTING:")
        print("Bugs may exist in early versions.")
        print("If you find one, report it to the Chief Engineer.")
        print("Rage quitting is allowed.")
        print("Future updates may add, remove, or balance features.")
        print("Have fun and enjoy the game!")
    elif choice == "shop":

        slow_print("🛒 Welcome to the shop!")
        for number, item in shop_items.items():
            print(f"{number}. {item['name']} - {item['price']} coins (Lv {item['level']})")

        print("6. Exit Shop")

        try:
            select = int(input("select item number: "))
        except ValueError:
            print("❌ Enter a valid number!")
            continue
        if select == 6:
            print("🚪 Leaving shop...")
        elif select in shop_items:
            item = shop_items[select]
            if player["level"] >= item["level"]:
                if player["coins"] >= item["price"]:
                    player["coins"] -= item["price"]
                    inventory.append(item["name"])
                    slow_print(f"✅ You bought {item['name']}")
                else:
                    print("❌ Not enough coins!")
            else:
                print(f"🔒 Unlock at level {item['level']}")
        else:
            print("❌ invalid choice")
    elif choice == "exit":
        slow_print("🙏thanks for playing!")
        break
    else:
        print("❌invalid choice")