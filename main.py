#!/usr/bin/env python3
"""
Real Honey Pots - Main Deployment Script
Deploys actual honey across your network infrastructure.
"""

import argparse
import sys
import time
import random

HONEY_TYPES = {
    "manuka":     {"origin": "New Zealand",  "viscosity": "thicc",      "bear_rating": 10, "price_per_oz": 2.50},
    "clover":     {"origin": "United States", "viscosity": "medium",    "bear_rating": 7,  "price_per_oz": 0.75},
    "wildflower": {"origin": "Various",       "viscosity": "runny",     "bear_rating": 6,  "price_per_oz": 0.90},
    "buckwheat":  {"origin": "Canada",        "viscosity": "dark_bold", "bear_rating": 4,  "price_per_oz": 1.20},
    "acacia":     {"origin": "Hungary",       "viscosity": "light",     "bear_rating": 3,  "price_per_oz": 1.80},
}

BEAR_SPECIES = [
    "Grizzly Bear (Ursus arctos horribilis)",
    "Black Bear (Ursus americanus)",
    "Polar Bear (Ursus maritimus) — HOW DID IT GET HERE",
    "Winnie the Pooh (Ursus fictitious)",
    "Bear Grylls (Homo adventurus)",
    "Chicago Bear (Ursus disappointus)",
    "Build-A-Bear (Ursus stuffedicus)",
    "Care Bear (Ursus emotionalis)",
    "Paddington Bear (Ursus marmaladus)",
    "Yogi Bear (Ursus pic-a-nic)",
]

BEE_WARNINGS = [
    "The bees are content. For now.",
    "Bee morale is HIGH. Honey production nominal.",
    "NOTICE: Bees have requested a 401(k) plan.",
    "WARNING: Bees have elected a shop steward.",
    "ALERT: Bees are drafting a collective bargaining agreement.",
    "CRITICAL: THE BEES HAVE UNIONIZED. HR HAS BEEN NOTIFIED.",
    "DEFCON 1: BEES HAVE SEIZED THE MEANS OF POLLINATION.",
]


def print_banner():
    banner = r"""
    ____             __   __  __                         ____        __
   / __ \___  ____ _/ /  / / / /___  ____  ___  __  __ / __ \____  / /______
  / /_/ / _ \/ __ `/ /  / /_/ / __ \/ __ \/ _ \/ / / // /_/ / __ \/ __/ ___/
 / _, _/  __/ /_/ / /  / __  / /_/ / / / /  __/ /_/ // ____/ /_/ / /_(__  )
/_/ |_|\___/\__,_/_/  /_/ /_/\____/_/ /_/\___/\__, //_/    \____/\__/____/
                                              /____/
                   ~ If it's not sticky, it's not secure ~
    """
    print(banner)


def deploy_honey(honey_type, ports, add_honeycomb=False, bear_mode=False):
    """Deploy honey to specified ports."""
    honey = HONEY_TYPES.get(honey_type)
    if not honey:
        print(f"[ERROR] Unknown honey type: {honey_type}")
        print(f"[ERROR] Available types: {', '.join(HONEY_TYPES.keys())}")
        print(f"[ERROR] We have standards. No fake honey.")
        sys.exit(1)

    print(f"\n[*] Initializing Real Honey Pot deployment...")
    print(f"[*] Honey Type:    {honey_type.title()}")
    print(f"[*] Origin:        {honey['origin']}")
    print(f"[*] Viscosity:     {honey['viscosity']}")
    print(f"[*] Bear Rating:   {'🐻' * honey['bear_rating']}")
    print(f"[*] Est. Cost:     ${honey['price_per_oz'] * 32:.2f} per jar (32oz)")

    if add_honeycomb:
        print(f"[+] Honeycomb module: ENABLED (extra crunchy)")

    if bear_mode:
        print(f"[+] Bear mode: ENABLED")
        print(f"[+] Bear attractant pheromones: DEPLOYED")
        print(f"[+] Pic-a-nic baskets: STAGED")
        print(f"[!] WARNING: You have elected to attract bears on purpose.")
        print(f"[!] WARNING: This is a terrible idea and we support it fully.")

    print()

    for port in ports:
        time.sleep(0.3)
        service = {22: "SSH", 80: "HTTP", 23: "Telnet", 21: "FTP", 443: "HTTPS"}.get(port, "Unknown")
        jar_id = f"JAR-{random.randint(1000, 9999)}"
        print(f"[+] Port {port:>5} ({service:>6}): Deploying {honey_type} honey... "
              f"jar_id={jar_id} capacity=32oz status=STICKY ✓")

    print(f"\n[*] All jars deployed successfully.")
    print(f"[*] Total honey deployed: {len(ports) * 32}oz ({len(ports)} jars)")
    print(f"[*] Estimated time until first bear: {random.randint(1, 48)} hours")

    # Bee status report
    bee_status = random.choice(BEE_WARNINGS)
    print(f"\n[BEE STATUS] {bee_status}")


def recall_honey():
    """Emergency honey recall."""
    print("\n[!!!] EMERGENCY HONEY RECALL INITIATED")
    print("[!!!] Attempting to retrieve all deployed jars...")
    time.sleep(0.5)
    print("[!!!] JAR-4821: Retrieved (mostly intact, some bear tooth marks)")
    time.sleep(0.3)
    print("[!!!] JAR-7733: Retrieved (crystallized, needs reheating)")
    time.sleep(0.3)
    print("[!!!] JAR-1156: MISSING (last seen heading north with a bear)")
    time.sleep(0.3)
    print("[!!!] JAR-9042: Retrieved (bees have claimed it as sovereign territory)")
    time.sleep(0.3)
    print("[!!!] Recall complete. 75% honey recovery rate.")
    print("[!!!] The other 25% belongs to the bears now. We don't negotiate.")


def deploy_bees():
    """Deploy the Bee-as-a-Service (BaaS) defense module."""
    print("\n[BAAS] Initializing Bee-as-a-Service module...")
    time.sleep(0.3)
    print("[BAAS] Loading bee firmware v3.14.bee...")
    time.sleep(0.3)
    print("[BAAS] Calibrating stingers...")
    time.sleep(0.3)
    print("[BAAS] Syncing with hive mind...")
    time.sleep(0.3)
    print("[BAAS] ==========================================")
    print("[BAAS]  DEPLOYED: 10,000 bees (worker class)")
    print("[BAAS]  DEPLOYED: 500 bees (guard class)")
    print("[BAAS]  DEPLOYED: 1 queen (management)")
    print("[BAAS] ==========================================")
    print("[BAAS] Perimeter defense: ACTIVE")
    print("[BAAS] Buzz intensity: MAXIMUM")
    print("[BAAS]")
    print("[BAAS] NOTE: Bees cannot be recalled once deployed.")
    print("[BAAS] NOTE: This is a feature, not a bug.")
    print("[BAAS] NOTE: Good luck.")


def panic():
    """PANIC MODE."""
    print("\n" + "!" * 60)
    print("!!! PANIC MODE ACTIVATED !!!")
    print("!" * 60)
    time.sleep(0.5)
    print("\n[PANIC] Deploying emergency bees...")
    deploy_bees()
    time.sleep(0.3)
    print("\n[PANIC] Recalling honey (bears are coming)...")
    recall_honey()
    time.sleep(0.3)
    print("\n[PANIC] Sending distress signal to local beekeepers...")
    time.sleep(0.3)
    print("[PANIC] Alerting park rangers...")
    time.sleep(0.3)
    print("[PANIC] Updating LinkedIn status to 'Open to Work'...")
    time.sleep(0.3)
    print("[PANIC] Writing goodbye letter to server rack...")
    time.sleep(0.3)

    bear = random.choice(BEAR_SPECIES)
    print(f"\n[PANIC] STATUS: A {bear} has been detected in the server room.")
    print(f"[PANIC] STATUS: It is eating the RAM.")
    print(f"[PANIC] STATUS: It seems happy.")
    print(f"\n[PANIC] Recommendation: Accept your fate. The honey was worth it.")


def main():
    parser = argparse.ArgumentParser(
        description="Real Honey Pots - Deploy actual honey across your network",
        epilog="Remember: If it's not sticky, it's not secure."
    )
    parser.add_argument("--deploy-all", action="store_true", help="Deploy honey to all standard ports")
    parser.add_argument("--honey-type", default="clover", choices=HONEY_TYPES.keys(),
                        help="Type of real honey to deploy (default: clover)")
    parser.add_argument("--ports", nargs="+", type=int, default=None,
                        help="Specific ports to deploy honey on")
    parser.add_argument("--add-honeycomb", action="store_true", help="Include honeycomb for extra crunch")
    parser.add_argument("--bear-mode", action="store_true", help="Maximize bear attraction (dangerous)")
    parser.add_argument("--recall-honey", action="store_true", help="Emergency honey recall")
    parser.add_argument("--deploy-bees", action="store_true", help="Deploy BaaS defense module")
    parser.add_argument("--panic", action="store_true", help="EVERYTHING IS ON FIRE (or covered in honey)")

    args = parser.parse_args()

    print_banner()

    if args.panic:
        panic()
        return

    if args.recall_honey:
        recall_honey()

    if args.deploy_bees:
        deploy_bees()

    if args.deploy_all or args.ports:
        ports = args.ports if args.ports else [22, 80, 443, 23, 21]
        deploy_honey(args.honey_type, ports, args.add_honeycomb, args.bear_mode)
    elif not args.recall_honey and not args.deploy_bees:
        parser.print_help()
        print("\n[*] No honey deployed. The bears are disappointed.")


if __name__ == "__main__":
    main()
