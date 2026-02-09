#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Mystery Adventure Bot - RPG Edition dengan Warna & ASCII Art
Petualangan mencari harta karun dengan sentuhan RPG yang dramatis!
"""

import random
import time
import sys
from typing import List, Dict, Optional

# ============================================================================
# ANSI COLOR CODES
# ============================================================================

class Colors:
    """ANSI color codes untuk terminal"""
    RESET = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    
    # Foreground colors
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    
    # Bright colors
    BRIGHT_RED = '\033[91m'
    BRIGHT_GREEN = '\033[92m'
    BRIGHT_YELLOW = '\033[93m'
    BRIGHT_BLUE = '\033[94m'
    BRIGHT_MAGENTA = '\033[95m'
    BRIGHT_CYAN = '\033[96m'
    BRIGHT_WHITE = '\033[97m'
    
    # Background colors
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'
    BG_BLUE = '\033[44m'

# ============================================================================
# ASCII ART COLLECTION
# ============================================================================

ASCII_TITLE = f"""{Colors.BRIGHT_YELLOW}
╔══════════════════════════════════════════════════════╗
║                                                      ║
║        ⚔️  MYSTERY ADVENTURE BOT: RPG EDITION  ⚔️    ║
║                                                      ║
║          Cari Harta Karun Terbesar di Dunia!       ║
║                                                      ║
╚══════════════════════════════════════════════════════╝
{Colors.RESET}"""

ASCII_WIZARD_NPC = f"""{Colors.BRIGHT_MAGENTA}
    👑 WIZARD PENYIHIR TUA 👑
    ╭─────────────────╮
    │  ( o_o )  ∿∿∿  │
    │   (╔═╗)    〰   │
    │    ║░║    ∿∿∿  │
    │    ║░║  ░░∿░░  │
    │    ╚═╝    〰    │
    │   / │ \\   ∿∿∿  │
    │  /  │  \\        │
    ╰─────────────────╯
{Colors.RESET}"""

ASCII_WARRIOR_NPC = f"""{Colors.BRIGHT_RED}
    ⚔️  PRAJURIT PEMBERANI  ⚔️
    ╭─────────────────╮
    │   \\(^_^)/      │
    │    ║░░║   ⚔️   │
    │    ║░░║        │
    │   /║░░║\\       │
    │   / ║ \\  \\     │
    │  /  │  \\ \\     │
    │     │   \\ \\    │
    ╰─────────────────╯
{Colors.RESET}"""

ASCII_GUARDIAN_NPC = f"""{Colors.BRIGHT_CYAN}
    🛡️  PENJAGA HARTA  🛡️
    ╭─────────────────╮
    │    ( ◉_◉ )      │
    │    ║█████║       │
    │    ║█████║  ⚡  │
    │   /║█████║\\     │
    │  / ║  │  ║ \\    │
    │    ║  │  ║      │
    │   /║  │  ║\\     │
    ╰─────────────────╯
{Colors.RESET}"""

ASCII_DRAGON_BOSS = f"""{Colors.BRIGHT_RED}
        ╔═══════════════════════════════╗
        ║   🐉 NAGA PENJAGA HARTA 🐉   ║
        ║                               ║
        ║      /\\___/\\___/\\            ║
        ║     (  ◉_◉_◉  ) 💥           ║
        ║      \\ ═════════ /            ║
        ║       /║ │ │ │║\\             ║
        ║      / ║ │ │ │║ \\            ║
        ║        ╚═════════╝            ║
        ║                               ║
        ║  HP: ████████████ (100/100)  ║
        ║  SERANGAN: MEMBARA DAHSYAT   ║
        ╚═══════════════════════════════╝
{Colors.RESET}"""

ASCII_TREASURE_CHEST = f"""{Colors.BRIGHT_YELLOW}
        ╔═════════════════════════════╗
        ║      💎 HARTA KARUN 💎      ║
        ║                             ║
        ║        ┌─────────┐          ║
        ║        │ $$$$$$$$ │          ║
        ║        │ $$$$$$$$ │  ✨✨✨  ║
        ║        │ $$$$$$$$ │          ║
        ║        └─────────┘          ║
        ║                             ║
        ║    EMAS SENILAI 1 JUTA!     ║
        ╚═════════════════════════════╝
{Colors.RESET}"""

ASCII_VICTORY = f"""{Colors.BRIGHT_GREEN}
╔═════════════════════════════════════════════╗
║                                             ║
║             🏆 KEMENANGAN! 🏆              ║
║                                             ║
║        ANDA ADALAH LEGENDA SEJATI!         ║
║  HARTA KARUN TERBESAR ADALAH MILIK ANDA!  ║
║                                             ║
╚═════════════════════════════════════════════╝
{Colors.RESET}"""

ASCII_DEFEAT = f"""{Colors.BRIGHT_RED}
╔═════════════════════════════════════════════╗
║                                             ║
║              💀 GAME OVER 💀               ║
║                                             ║
║           KESEHATAN ANDA HABIS!             ║
║        COBA LAGI UNTUK MENCARI LAGI!        ║
║                                             ║
╚═════════════════════════════════════════════╝
{Colors.RESET}"""

# ============================================================================
# ENEMY/BOSS CLASS
# ============================================================================

class Enemy:
    """Class untuk musuh/boss"""
    def __init__(self, name: str, hp: int, attack_power: int, defense: int):
        self.name = name
        self.max_hp = hp
        self.hp = hp
        self.attack_power = attack_power
        self.defense = defense
        self.is_alive = True
        
    def take_damage(self, damage: int) -> int:
        """Terima damage"""
        actual_damage = max(1, damage - self.defense)
        self.hp -= actual_damage
        if self.hp <= 0:
            self.hp = 0
            self.is_alive = False
        return actual_damage
    
    def attack(self) -> int:
        """Serangan musuh"""
        return random.randint(int(self.attack_power * 0.7), int(self.attack_power * 1.3))
    
    def get_health_bar(self) -> str:
        """Dapatkan health bar visual"""
        filled = int((self.hp / self.max_hp) * 15)
        bar = "█" * filled + "░" * (15 - filled)
        return bar

# ============================================================================
# PLAYER CLASS
# ============================================================================

class Player:
    """Class untuk pemain dengan sistem RPG"""
    def __init__(self, name: str):
        self.name = name
        self.level = 1
        self.exp = 0
        self.exp_needed = 100
        self.health = 100
        self.max_health = 100
        self.mana = 50
        self.max_mana = 50
        self.gold = 0
        self.inventory: List[str] = []
        self.skills = {
            "slash": {"damage": 15, "mana": 0, "name": "Slash"},
            "power_attack": {"damage": 25, "mana": 20, "name": "Power Attack"},
            "heal": {"heal": 40, "mana": 30, "name": "Heal"},
            "fireball": {"damage": 35, "mana": 40, "name": "Fireball"},
        }
        self.attack_power = 18
        self.defense = 2
        
    def take_damage(self, damage: int) -> int:
        """Terima damage"""
        actual_damage = max(1, damage - self.defense)
        self.health -= actual_damage
        return actual_damage
    
    def heal(self, amount: int):
        """Menyembuhkan kesehatan"""
        self.health = min(self.max_health, self.health + amount)
        
    def use_mana(self, amount: int) -> bool:
        """Gunakan mana"""
        if self.mana >= amount:
            self.mana -= amount
            return True
        return False
    
    def restore_mana(self, amount: int):
        """Pulih mana"""
        self.mana = min(self.max_mana, self.mana + amount)
    
    def gain_exp(self, amount: int):
        """Dapatkan experience"""
        self.exp += amount
        if self.exp >= self.exp_needed:
            self.level_up()
            
    def level_up(self):
        """Level up"""
        self.exp = 0
        self.exp_needed = int(self.exp_needed * 1.5)
        self.level += 1
        self.max_health += 20
        self.health = self.max_health
        self.max_mana += 10
        self.mana = self.max_mana
        self.attack_power += 3
        self.defense += 1
        
    def get_health_bar(self) -> str:
        """Dapatkan health bar visual"""
        filled = int((self.health / self.max_health) * 15)
        bar = "█" * filled + "░" * (15 - filled)
        return bar
    
    def get_mana_bar(self) -> str:
        """Dapatkan mana bar visual"""
        filled = int((self.mana / self.max_mana) * 10)
        bar = "█" * filled + "░" * (10 - filled)
        return bar

# ============================================================================
# MAIN GAME CLASS
# ============================================================================

class TreasureHuntRPG:
    """Game utama dengan sistem RPG"""
    def __init__(self):
        self.player: Optional[Player] = None
        self.game_over = False
        self.victory = False
        self.story_progress = 0
        
    def print_colored(self, text: str, color: str = Colors.WHITE):
        """Print teks dengan warna"""
        print(f"{color}{text}{Colors.RESET}")
        
    def print_with_delay(self, text: str, color: str = Colors.WHITE, delay: float = 0.02):
        """Print teks dengan jeda dan warna"""
        for char in text:
            sys.stdout.write(f"{color}{char}{Colors.RESET}" if char not in ['\n', ' '] else char)
            sys.stdout.flush()
            time.sleep(delay)
        print()
        
    def print_header(self, text: str, color: str = Colors.BRIGHT_YELLOW):
        """Print header"""
        print()
        self.print_colored("="*70, color)
        self.print_colored(f"  {text}", color)
        self.print_colored("="*70, color)
        print()
        
    def display_status(self):
        """Tampilkan status pemain"""
        print()
        self.print_colored("-" * 70, Colors.CYAN)
        
        # Name dan Level
        line1 = (f"👤 {self.player.name} | ⭐ Level {self.player.level} | "
                f"EXP: {self.player.exp}/{self.player.exp_needed}")
        self.print_colored(line1, Colors.BRIGHT_CYAN)
        
        # Health dan Mana
        health_bar = self.player.get_health_bar()
        mana_bar = self.player.get_mana_bar()
        self.print_colored(
            f"❤️  HP: {health_bar} {self.player.health}/{self.player.max_health}",
            Colors.BRIGHT_RED
        )
        self.print_colored(
            f"💎 MP: {mana_bar} {self.player.mana}/{self.player.max_mana}",
            Colors.BRIGHT_BLUE
        )
        
        # Gold dan Inventory
        line2 = f"💰 Emas: {self.player.gold} | 🎒 Barang: {len(self.player.inventory)}"
        self.print_colored(line2, Colors.BRIGHT_YELLOW)
        
        self.print_colored("-" * 70, Colors.CYAN)
        print()
        
    def display_battle_status(self, enemy: Enemy):
        """Tampilkan status pertarungan"""
        print()
        self.print_colored("┌─────────────────────────────────────────────────────────────────┐", Colors.BRIGHT_RED)
        
        # Player status
        player_health_bar = self.player.get_health_bar()
        player_line = (
            f"│ {Colors.BRIGHT_CYAN}{self.player.name}{Colors.RESET} | "
            f"HP: {player_health_bar} | "
            f"{self.player.health}/{self.player.max_health}"
        )
        print(player_line[:70] + "│")
        
        # Enemy status
        enemy_health_bar = enemy.get_health_bar()
        enemy_line = (
            f"│ {Colors.BRIGHT_RED}{enemy.name}{Colors.RESET} | "
            f"HP: {enemy_health_bar} | "
            f"{enemy.hp}/{enemy.max_hp}"
        )
        print(enemy_line[:70] + "│")
        
        self.print_colored("└─────────────────────────────────────────────────────────────────┘", Colors.BRIGHT_RED)
        print()
        
    def get_input(self, prompt: str = "> ") -> str:
        """Dapatkan input dari pemain"""
        return input(f"{Colors.BRIGHT_YELLOW}{prompt}{Colors.RESET}").strip().lower()
        
    def start_game(self):
        """Mulai permainan"""
        print(ASCII_TITLE)
        time.sleep(1)
        
        self.print_with_delay(
            "Selamat datang, penjelajah berani...",
            Colors.BRIGHT_YELLOW,
            delay=0.03
        )
        time.sleep(1)
        
        print()
        player_name = input(f"{Colors.BRIGHT_CYAN}👤 Siapa nama Anda? {Colors.RESET}").strip()
        if not player_name:
            player_name = "Penjelajah Misterius"
            
        self.player = Player(player_name)
        time.sleep(1)
        
        self.print_with_delay(
            f"\n✨ Baik, {player_name}! Persiapkan diri Anda untuk petualangan yang luar biasa...",
            Colors.BRIGHT_YELLOW,
            delay=0.03
        )
        time.sleep(2)
        
        self.intro_story()
        
    def intro_story(self):
        """Cerita pembukaan"""
        self.print_header("BAB 1: AWAL MULA PETUALANGAN", Colors.BRIGHT_YELLOW)
        
        self.print_with_delay(
            "Anda bangun di tepi sebuah jurang yang dalam. Udara terasa sejuk dan misterius.\n"
            "Legenda mengatakan bahwa di tempat ini, tersimpan HARTA KARUN TERBESAR "
            "yang pernah ada di dunia...\n",
            Colors.BRIGHT_WHITE,
            delay=0.02
        )
        time.sleep(1)
        
        print(ASCII_WIZARD_NPC)
        time.sleep(1)
        
        self.print_with_delay(
            f"{Colors.BRIGHT_MAGENTA}Wizard Penyihir Tua:{Colors.RESET} \"Selamat datang, penjelajah. "
            "Aku sudah menunggumu selama bertahun-tahun...\"\n",
            Colors.BRIGHT_WHITE,
            delay=0.02
        )
        time.sleep(1)
        
        self.print_with_delay(
            "\"Ada dua jalur yang bisa kamu pilih untuk mencari harta karun:\n\n"
            "📍 JALUR 1: LEMBAH CODING - Jalur pendek tapi penuh misteri dan teka-teki\n"
            "📍 JALUR 2: GUNUNG BUG - Jalur panjang tapi lebih penuh tantangan dan hadiah\n\n"
            "Pilihan mana yang kamu ambil?\"",
            Colors.BRIGHT_MAGENTA,
            delay=0.02
        )
        time.sleep(1)
        
        self.path_selection()
        
    def path_selection(self):
        """Pemilihan jalur"""
        self.display_status()
        
        print()
        self.print_colored("Pilih jalur petualanganmu:", Colors.BRIGHT_YELLOW)
        self.print_colored("1. Lembah Coding (Mudah)", Colors.BRIGHT_CYAN)
        self.print_colored("2. Gunung Bug (Sulit)", Colors.BRIGHT_RED)
        
        choice = self.get_input("\nPilihan (1/2): ")
        
        if choice == "1":
            self.valley_quest()
        elif choice == "2":
            self.mountain_quest()
        else:
            self.print_colored("❌ Pilihan tidak valid!", Colors.BRIGHT_RED)
            self.path_selection()
            
    def valley_quest(self):
        """Jalur Lembah Coding"""
        self.story_progress = 1
        self.print_header("⚡ JALUR LEMBAH CODING ⚡", Colors.BRIGHT_CYAN)
        
        self.print_with_delay(
            "Anda melangkah ke lembah yang berkilau dengan cahaya biru.\n"
            "Suasana sunyi dan penuh misteri...\n",
            Colors.BRIGHT_CYAN,
            delay=0.02
        )
        time.sleep(1)
        
        self.print_with_delay(
            "Tiba-tiba, seekor Guardian muncul dari balik batu!",
            Colors.BRIGHT_RED,
            delay=0.05
        )
        time.sleep(1)
        
        print(ASCII_GUARDIAN_NPC)
        time.sleep(1)
        
        self.print_with_delay(
            f"{Colors.BRIGHT_CYAN}Guardian Kode:{Colors.RESET} \"Siapa yang berani memasuki lembah kami?!\n"
            "Jawab pertanyaanku dan kamu bisa melanjutkan...\"\n",
            Colors.BRIGHT_WHITE,
            delay=0.02
        )
        time.sleep(1)
        
        # Quiz
        self.valley_riddle()
        
    def valley_riddle(self):
        """Teka-teki Lembah"""
        self.display_status()
        
        self.print_colored(
            "❓ Guardian bertanya: Apa bahasa pemrograman untuk game ini?",
            Colors.BRIGHT_YELLOW
        )
        print()
        self.print_colored("1. Python", Colors.BRIGHT_CYAN)
        self.print_colored("2. JavaScript", Colors.BRIGHT_CYAN)
        self.print_colored("3. Java", Colors.BRIGHT_CYAN)
        
        choice = self.get_input("\nJawaban (1/2/3): ")
        
        # Randomness - kadang jawaban lain juga boleh
        luck = random.randint(1, 10)
        
        if choice == "1" or (luck > 6 and choice in ["2", "3"]):
            self.print_colored("✅ BENAR! Guardian terkesan dengan pengetahuanmu!", Colors.BRIGHT_GREEN)
            self.player.gain_exp(50)
            self.player.gold += 100
            self.player.inventory.append("Kristal Biru")
            time.sleep(1)
            self.encounter_boss()
        else:
            self.print_colored("❌ SALAH! Guardian marah dan menyerang!", Colors.BRIGHT_RED)
            time.sleep(1)
            self.battle(Enemy("Guardian Lembah", 40, 12, 1))
            
    def mountain_quest(self):
        """Jalur Gunung Bug"""
        self.story_progress = 2
        self.print_header("⛰️  JALUR GUNUNG BUG ⛰️", Colors.BRIGHT_RED)
        
        self.print_with_delay(
            "Anda mulai mendaki gunung yang menakutkan.\n"
            "Batu-batu aneh berbentuk error bertebaran di mana-mana...\n",
            Colors.BRIGHT_RED,
            delay=0.02
        )
        time.sleep(1)
        
        self.print_with_delay(
            "Tiba-tiba, seorang prajurit pemberani keluar dari gua!",
            Colors.BRIGHT_YELLOW,
            delay=0.05
        )
        time.sleep(1)
        
        print(ASCII_WARRIOR_NPC)
        time.sleep(1)
        
        self.print_with_delay(
            f"{Colors.BRIGHT_RED}Prajurit Pemberani:{Colors.RESET} \"Oi, penjelajah! Perjalanan ini sangat berbahaya.\n"
            "Tapi jika kamu cukup kuat, ikuti aku ke puncak kemuliaan!\"\n",
            Colors.BRIGHT_WHITE,
            delay=0.02
        )
        time.sleep(1)
        
        # Random encounter
        self.mountain_encounter()
        
    def mountain_encounter(self):
        """Pertemuan di gunung"""
        self.display_status()
        
        events = [
            self.mountain_event_demon,
            self.mountain_event_treasure,
            self.mountain_event_merchant
        ]
        random.choice(events)()
        
    def mountain_event_demon(self):
        """Event: Demonic Monster"""
        self.print_colored(
            "Tiba-tiba, dari dalam gunung keluar makhluk mengerikan!",
            Colors.BRIGHT_RED
        )
        time.sleep(1)
        print(ASCII_DRAGON_BOSS)
        time.sleep(1)
        self.battle(Enemy("Demonic Guardian", 60, 20, 2))
        if self.player.health > 0:
            self.encounter_boss()
        
    def mountain_event_treasure(self):
        """Event: Treasure discovery"""
        self.print_colored(
            "Anda menemukan sebuah peti harta karun!",
            Colors.BRIGHT_YELLOW
        )
        time.sleep(1)
        print(ASCII_TREASURE_CHEST)
        time.sleep(1)
        self.player.gold += 300
        self.player.inventory.extend(["Permata Merah", "Permata Biru", "Emas Batangan"])
        self.print_colored("✨ Anda mendapatkan: 300 emas + 3 permata!", Colors.BRIGHT_GREEN)
        time.sleep(1)
        self.encounter_boss()
        
    def mountain_event_merchant(self):
        """Event: Mysterious merchant"""
        self.print_colored(
            "Seorang pedagang misterius menawarkan bantuan...",
            Colors.BRIGHT_MAGENTA
        )
        time.sleep(1)
        self.print_colored(
            f"{Colors.BRIGHT_MAGENTA}Pedagang:{Colors.RESET} \"Saya punya ramuan kesehatan (+50 HP) dan mantra kuno.\n"
            "Kamu mau membeli? Harga: 50 emas\"\n",
            Colors.BRIGHT_WHITE
        )
        
        print()
        self.print_colored("1. Beli ramuan", Colors.BRIGHT_CYAN)
        self.print_colored("2. Beli mantra", Colors.BRIGHT_CYAN)
        self.print_colored("3. Lewati", Colors.BRIGHT_CYAN)
        
        choice = self.get_input("\nPilihan (1/2/3): ")
        
        if choice == "1" and self.player.gold >= 50:
            self.player.gold -= 50
            self.player.inventory.append("Ramuan Kesehatan")
            self.print_colored("✅ Ramuan dibeli!", Colors.BRIGHT_GREEN)
        elif choice == "2" and self.player.gold >= 50:
            self.player.gold -= 50
            self.player.inventory.append("Mantra Kuno")
            self.print_colored("✅ Mantra dibeli!", Colors.BRIGHT_GREEN)
        else:
            self.print_colored("Anda melanjutkan perjalanan...", Colors.BRIGHT_YELLOW)
            
        time.sleep(1)
        self.encounter_boss()
        
    def battle(self, enemy: Enemy):
        """Sistem pertarungan"""
        self.print_header(f"⚔️  PERTARUNGAN VS {enemy.name.upper()} ⚔️", Colors.BRIGHT_RED)
        time.sleep(1)
        
        round_num = 1
        
        while self.player.health > 0 and enemy.is_alive:
            self.display_battle_status(enemy)
            
            self.print_colored(f"┌─ PUTARAN {round_num} ─┐", Colors.BRIGHT_YELLOW)
            print()
            self.print_colored("Aksi Anda:", Colors.BRIGHT_YELLOW)
            self.print_colored("1. Slash (15 damage)", Colors.BRIGHT_CYAN)
            self.print_colored("2. Power Attack (25 dmg, 20 MP)", Colors.BRIGHT_RED)
            self.print_colored("3. Fireball (35 dmg, 40 MP)", Colors.BRIGHT_MAGENTA)
            self.print_colored("4. Heal (40 HP, 30 MP)", Colors.BRIGHT_GREEN)
            self.print_colored("5. Gunakan item", Colors.BRIGHT_YELLOW)
            
            choice = self.get_input("\nPilihan aksi (1-5): ")
            
            player_damage = 0
            
            if choice == "1":
                player_damage = random.randint(12, 18)
                self.print_colored(f"\n⚔️  Anda menggunakan Slash! Damage: {player_damage}", Colors.BRIGHT_CYAN)
                
            elif choice == "2":
                if self.player.use_mana(20):
                    player_damage = random.randint(20, 30)
                    self.print_colored(f"\n💥 Anda menggunakan Power Attack! Damage: {player_damage}", Colors.BRIGHT_RED)
                else:
                    self.print_colored("❌ Mana tidak cukup!", Colors.BRIGHT_RED)
                    continue
                    
            elif choice == "3":
                if self.player.use_mana(40):
                    player_damage = random.randint(30, 40)
                    self.print_colored(f"\n🔥 Anda menggunakan Fireball! Damage: {player_damage}", Colors.BRIGHT_MAGENTA)
                else:
                    self.print_colored("❌ Mana tidak cukup!", Colors.BRIGHT_RED)
                    continue
                    
            elif choice == "4":
                if self.player.use_mana(30):
                    heal_amount = 40
                    self.player.heal(heal_amount)
                    self.print_colored(f"\n✨ Anda menggunakan Heal! +{heal_amount} HP", Colors.BRIGHT_GREEN)
                else:
                    self.print_colored("❌ Mana tidak cukup!", Colors.BRIGHT_RED)
                    continue
                    
            else:
                self.print_colored("❌ Aksi tidak valid!", Colors.BRIGHT_RED)
                continue
            
            # Enemy takes damage
            if player_damage > 0:
                actual_damage = enemy.take_damage(player_damage)
                time.sleep(0.5)
                
            # Enemy counter attack
            if enemy.is_alive:
                enemy_damage = enemy.attack()
                player_actual_damage = self.player.take_damage(enemy_damage)
                self.print_colored(
                    f"\n💥 {enemy.name} menyerang! Damage: {player_actual_damage}",
                    Colors.BRIGHT_RED
                )
                time.sleep(1)
            
            round_num += 1
            print()
            
            # Check if player died
            if self.player.health <= 0:
                self.player_defeat()
                return
                
        # Enemy defeated
        if not enemy.is_alive:
            self.print_header(f"🏆 KEMENANGAN! 🏆", Colors.BRIGHT_GREEN)
            exp_reward = 100
            gold_reward = 50
            self.player.gain_exp(exp_reward)
            self.player.gold += gold_reward
            self.print_colored(f"✨ +{exp_reward} EXP, +{gold_reward} emas", Colors.BRIGHT_GREEN)
            time.sleep(2)
            
    def encounter_boss(self):
        """Pertemuan dengan boss final"""
        self.print_header("🐉 BOSS FINAL: PENJAGA HARTA KARUN 🐉", Colors.BRIGHT_RED)
        
        self.print_with_delay(
            "Ketika Anda mencoba meninggalkan, tanah bergemuruh dahsyat!\n"
            "Dari dalam bumi, muncul NAGA ABADI penjaga harta karun...\n",
            Colors.BRIGHT_RED,
            delay=0.02
        )
        time.sleep(2)
        
        print(ASCII_DRAGON_BOSS)
        time.sleep(2)
        
        self.print_with_delay(
            f"{Colors.BRIGHT_RED}NAGA: \"SIAPA YANG BERANI MENGAMBIL MILIKKU?!\"\n"
            f"     \"KAMU HARUS MELEWATI DIRIKU DULU!\"{Colors.RESET}\n",
            Colors.BRIGHT_WHITE,
            delay=0.05
        )
        time.sleep(2)
        
        boss = Enemy("NAGA PENJAGA HARTA", 100, 25, 3)
        
        if self.story_progress == 1:
            # Lembah - boss agak mudah
            boss.max_hp = 70
            boss.hp = 70
            boss.attack_power = 18
            
        self.battle(boss)
        
        if self.player.health > 0:
            self.victory_ending()
            
    def victory_ending(self):
        """Ending kemenangan"""
        if self.player.health <= 0:
            return
            
        self.victory = True
        print(ASCII_VICTORY)
        
        self.print_with_delay(
            f"\n✨ Selamat, {self.player.name}!",
            Colors.BRIGHT_GREEN,
            delay=0.03
        )
        time.sleep(1)
        
        self.print_with_delay(
            "Anda telah menemukan HARTA KARUN TERBESAR!",
            Colors.BRIGHT_YELLOW,
            delay=0.02
        )
        time.sleep(1)
        
        print()
        print(ASCII_TREASURE_CHEST)
        time.sleep(1)
        
        # Final stats
        print()
        self.print_colored("=" * 70, Colors.BRIGHT_GREEN)
        self.print_colored(f"👤 Nama: {self.player.name}", Colors.BRIGHT_CYAN)
        self.print_colored(f"⭐ Level Akhir: {self.player.level}", Colors.BRIGHT_YELLOW)
        self.print_colored(f"💰 Total Emas: {self.player.gold + 1000000}", Colors.BRIGHT_YELLOW)
        self.print_colored(f"🎒 Total Barang: {len(self.player.inventory) + 1}", Colors.BRIGHT_CYAN)
        self.print_colored(f"❤️  Kesehatan Akhir: {self.player.health}/{self.player.max_health}", Colors.BRIGHT_GREEN)
        self.print_colored("=" * 70, Colors.BRIGHT_GREEN)
        
        self.print_colored("\n🎊 ANDA ADALAH LEGENDA PENCARI HARTA KARUN! 🎊", Colors.BRIGHT_MAGENTA)
        print()
        
        self.game_over = True
        
    def player_defeat(self):
        """Pemain kalah"""
        print(ASCII_DEFEAT)
        self.print_colored("\n💀 Kesehatan Anda habis! Game Over!", Colors.BRIGHT_RED)
        self.game_over = True
        
    def run(self):
        """Jalankan game dengan loop"""
        play_again = True
        
        while play_again:
            self.start_game()
            
            if self.game_over:
                print()
                choice = self.get_input(
                    f"{Colors.BRIGHT_YELLOW}Ingin main lagi? (y/n): "
                )
                play_again = choice.lower() == 'y'
                
                if play_again:
                    self.game_over = False
                    self.victory = False
                    
        print()
        self.print_colored(
            "Terima kasih telah bermain Mystery Adventure Bot: RPG Edition!",
            Colors.BRIGHT_MAGENTA
        )
        self.print_colored(
            "Sampai jumpa, penjelajah sejati! Semoga harta karun menanti Anda lagi...",
            Colors.BRIGHT_MAGENTA
        )
        print()

# ============================================================================
# MAIN FUNCTION
# ============================================================================

if __name__ == "__main__":
    game = TreasureHuntRPG()
    game.run()
