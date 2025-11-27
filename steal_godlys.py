#!/usr/bin/env python3
"""
Murder Mystery 2 - Godly Steal Script
This script simulates stealing godly weapons in MM2
"""

import time
import random
from typing import List, Dict

class GodlyWeapon:
    """Represents a godly weapon in Murder Mystery 2"""
    
    def __init__(self, name: str, rarity: str, value: int):
        self.name = name
        self.rarity = rarity
        self.value = value
        self.owner = None
    
    def __repr__(self):
        return f"GodlyWeapon({self.name}, {self.rarity}, Value: {self.value})"

class Player:
    """Represents a player in the game"""
    
    def __init__(self, name: str):
        self.name = name
        self.inventory: List[GodlyWeapon] = []
    
    def add_weapon(self, weapon: GodlyWeapon):
        """Add a weapon to the player's inventory"""
        self.inventory.append(weapon)
        weapon.owner = self.name
        print(f"✓ {weapon.name} added to {self.name}'s inventory")
    
    def remove_weapon(self, weapon: GodlyWeapon):
        """Remove a weapon from the player's inventory"""
        if weapon in self.inventory:
            self.inventory.remove(weapon)
            weapon.owner = None
            print(f"✗ {weapon.name} removed from {self.name}'s inventory")
            return True
        return False
    
    def get_total_value(self) -> int:
        """Calculate total value of all weapons"""
        return sum(weapon.value for weapon in self.inventory)
    
    def __repr__(self):
        return f"Player({self.name}, Weapons: {len(self.inventory)}, Total Value: {self.get_total_value()})"

class GodlyStealer:
    """Main class for stealing godly weapons"""
    
    def __init__(self):
        self.godly_weapons = self._initialize_godlies()
        self.players: Dict[str, Player] = {}
        self.theft_history: List[Dict] = []
    
    def _initialize_godlies(self) -> List[GodlyWeapon]:
        """Initialize all available godly weapons"""
        godlies = [
            GodlyWeapon("Laser", "Godly", 2500),
            GodlyWeapon("Eternal", "Godly", 2800),
            GodlyWeapon("Pixel", "Godly", 3000),
            GodlyWeapon("Bio Blade", "Godly", 2200),
            GodlyWeapon("Scythe", "Godly", 3500),
            GodlyWeapon("Luger", "Godly", 2000),
            GodlyWeapon("Tides", "Godly", 4000),
            GodlyWeapon("Icewing", "Godly", 2900),
        ]
        return godlies
    
    def create_player(self, name: str) -> Player:
        """Create a new player"""
        player = Player(name)
        self.players[name] = player
        print(f"→ Player '{name}' created")
        return player
    
    def steal_godly(self, thief_name: str, victim_name: str, weapon_name: str) -> bool:
        """
        Steal a godly weapon from a victim
        
        Args:
            thief_name: Name of the player stealing
            victim_name: Name of the victim
            weapon_name: Name of the weapon to steal
        
        Returns:
            True if theft was successful, False otherwise
        """
        # Validate players exist
        if thief_name not in self.players:
            print(f"✗ Thief '{thief_name}' not found!")
            return False
        if victim_name not in self.players:
            print(f"✗ Victim '{victim_name}' not found!")
            return False
        
        thief = self.players[thief_name]
        victim = self.players[victim_name]
        
        # Find weapon in victim's inventory
        target_weapon = None
        for weapon in victim.inventory:
            if weapon.name.lower() == weapon_name.lower():
                target_weapon = weapon
                break
        
        if not target_weapon:
            print(f"✗ {weapon_name} not found in {victim_name}'s inventory!")
            return False
        
        # Perform the theft
        print(f"\n🎭 STEALING: {thief_name} is stealing {weapon_name} from {victim_name}...")
        time.sleep(0.5)
        
        # Success chance (90%)
        if random.random() < 0.9:
            victim.remove_weapon(target_weapon)
            thief.add_weapon(target_weapon)
            
            theft_record = {
                "thief": thief_name,
                "victim": victim_name,
                "weapon": weapon_name,
                "value": target_weapon.value,
                "status": "SUCCESS"
            }
            self.theft_history.append(theft_record)
            
            print(f"✓ SUCCESS! {thief_name} stole {weapon_name}!")
            return True
        else:
            print(f"✗ FAILED! {thief_name} was caught!")
            theft_record = {
                "thief": thief_name,
                "victim": victim_name,
                "weapon": weapon_name,
                "value": 0,
                "status": "FAILED"
            }
            self.theft_history.append(theft_record)
            return False
    
    def steal_multiple(self, thief_name: str, victim_name: str, count: int = 3) -> int:
        """Steal multiple godly weapons from a victim"""
        stolen_count = 0
        victim = self.players.get(victim_name)
        
        if not victim:
            print(f"✗ Victim '{victim_name}' not found!")
            return 0
        
        while stolen_count < count and victim.inventory:
            weapon = random.choice(victim.inventory)
            if self.steal_godly(thief_name, victim_name, weapon.name):
                stolen_count += 1
            time.sleep(0.3)
        
        return stolen_count
    
    def display_player_info(self, player_name: str):
        """Display player information"""
        if player_name not in self.players:
            print(f"✗ Player '{player_name}' not found!")
            return
        
        player = self.players[player_name]
        print(f"\n{'='*50}")
        print(f"Player: {player_name}")
        print(f"Total Weapons: {len(player.inventory)}")
        print(f"Total Value: ${player.get_total_value():,}")
        print(f"Weapons:")
        for i, weapon in enumerate(player.inventory, 1):
            print(f"  {i}. {weapon.name} ({weapon.rarity}) - ${weapon.value}")
        print(f"{'='*50}\n")
    
    def display_all_players(self):
        """Display all players and their weapons"""
        print(f"\n{'='*50}")
        print("PLAYER STATUS")
        print(f"{'='*50}")
        for player_name in sorted(self.players.keys()):
            player = self.players[player_name]
            print(f"{player_name}: {len(player.inventory)} weapons (${player.get_total_value():,})")
        print(f"{'='*50}\n")
    
    def display_theft_history(self):
        """Display theft history"""
        if not self.theft_history:
            print("No thefts yet!")
            return
        
        print(f"\n{'='*50}")
        print("THEFT HISTORY")
        print(f"{'='*50}")
        for i, record in enumerate(self.theft_history, 1):
            status = "✓" if record["status"] == "SUCCESS" else "✗"
            print(f"{i}. {status} {record['thief']} → {record['victim']}: {record['weapon']} (${record['value']})")
        print(f"{'='*50}\n")


def main():
    """Main execution function"""
    print("🎮 Murder Mystery 2 - Godly Steal Script")
    print("=" * 50)
    
    stealer = GodlyStealer()
    
    # Create players
    print("\n1️⃣  Creating players...")
    stealer.create_player("Player1")
    stealer.create_player("Player2")
    stealer.create_player("Player3")
    
    # Distribute weapons
    print("\n2️⃣  Distributing godly weapons...")
    for i, player_name in enumerate(stealer.players.keys()):
        weapons = stealer.godly_weapons[i*3:(i+1)*3]
        player = stealer.players[player_name]
        for weapon in weapons:
            player.add_weapon(weapon)
    
    # Display initial status
    print("\n3️⃣  Initial Status:")
    stealer.display_all_players()
    
    # Perform thefts
    print("4️⃣  Performing thefts...\n")
    stealer.steal_godly("Player1", "Player2", "Eternal")
    stealer.steal_godly("Player1", "Player2", "Pixel")
    stealer.steal_godly("Player3", "Player1", "Laser")
    stealer.steal_multiple("Player2", "Player3", 2)
    
    # Display final status
    print("\n5️⃣  Final Status:")
    stealer.display_all_players()
    
    # Display theft history
    print("6️⃣  Theft Summary:")
    stealer.display_theft_history()
    
    # Display player details
    for player_name in stealer.players.keys():
        stealer.display_player_info(player_name)


if __name__ == "__main__":
    main()
