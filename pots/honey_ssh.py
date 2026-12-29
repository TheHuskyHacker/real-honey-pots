#!/usr/bin/env python3
"""
Honey SSH - A honeypot that serves real honey over SSH.
When attackers connect, they don't get a shell. They get honey.
"""

import socket
import threading
import time
import random

HONEY_FACTS = [
    "Did you know? Honey never spoils. Archaeologists found 3,000-year-old honey in Egyptian tombs that was still perfectly edible.",
    "A single bee produces about 1/12th of a teaspoon of honey in its entire lifetime. Respect the hustle.",
    "Honey bees must visit about 2 million flowers to make one pound of honey. That's commitment.",
    "Honey is the only food produced by insects that humans eat. You're welcome.",
    "Bees communicate through dance. The waggle dance tells other bees where the good flowers are.",
    "A honeybee can fly up to 15 mph. That's faster than your CI/CD pipeline.",
    "The average beehive produces 60-100 pounds of honey per year. Your server produces zero. Sad.",
    "Honey has natural antibacterial properties. Unlike your code.",
    "Bees have five eyes. They've been watching you try to brute force this port.",
    "A queen bee can lay up to 2,000 eggs per day. That's more productive than your sprint.",
]

FAKE_PROMPTS = [
    "BeeOS 4.2 LTS (GNU/Hive)",
    "Welcome to HoneyBox v6.1 - A Sweeter Kind of Server",
    "Ubuntu 24.04 LTS (...just kidding, it's honey)",
    "ALERT: You have been identified as Not A Bee. Deploying honey.",
    "root@honeypot:~$ just kidding, here's some honey instead",
]

SSH_BANNER = """
╔══════════════════════════════════════════════════════╗
║           🍯 WELCOME TO HONEY SSH 🍯                ║
║                                                      ║
║  You expected a shell?                               ║
║  You get HONEY.                                      ║
║                                                      ║
║  Type 'help' for available honey commands.           ║
║  Type 'taste' for a free sample.                     ║
║  Type 'exit' if you hate honey (monster).            ║
╚══════════════════════════════════════════════════════╝
"""

HONEY_COMMANDS = {
    "help": """
Available Honey Commands:
  taste       - Receive a complimentary honey sample
  menu        - View available honey varieties
  fact        - Learn a fun honey fact
  status      - Check jar levels
  order       - Place a honey order
  subscribe   - Subscribe to Honey Facts (you can't unsubscribe)
  sudo        - Nice try. The bees don't recognize your authority.
  rm -rf /    - You can't delete honey. Honey is eternal.
  exit        - Leave (the bears will judge you)
  whoami      - You are a person who connected to a honey server.
  cat         - 🐱 meow (cats don't have clearance for honey operations)
  ls          - jar1.honey  jar2.honey  jar3.honey  bees/  DO_NOT_OPEN/
  cd bees/    - PERMISSION DENIED. The bees decide who enters.
  passwd      - Your new password is: ILoveHoney2026!
  ping        - 🏓 pong (but sticky)
  nmap        - All ports return: 🍯
""",
    "taste": "🍯 *A tiny spoon of golden manuka honey materializes* ... How is it? Don't lie.",
    "menu": """
╔═══════════════════════════════════════╗
║          TODAY'S HONEY MENU           ║
╠═══════════════════════════════════════╣
║  1. Manuka      - $2.50/oz  ★★★★★   ║
║  2. Clover      - $0.75/oz  ★★★★☆   ║
║  3. Wildflower  - $0.90/oz  ★★★★☆   ║
║  4. Buckwheat   - $1.20/oz  ★★★☆☆   ║
║  5. Acacia      - $1.80/oz  ★★★★☆   ║
║                                       ║
║  SPECIAL: Bear Bait Blend  - $3.00/oz ║
║  (Not responsible for resulting bears)║
╚═══════════════════════════════════════╝
""",
    "status": """
Jar Status Report:
  JAR-01: ████████████████░░░░ 80% (Manuka)
  JAR-02: ██████████░░░░░░░░░░ 50% (Clover) ⚠️ Resupply recommended
  JAR-03: ████████████████████ 100% (Wildflower) ✓
  JAR-04: ██░░░░░░░░░░░░░░░░░░ 10% (Buckwheat) 🐻 Bear detected nearby
  JAR-05: ░░░░░░░░░░░░░░░░░░░░ 0%  (Empty) 🐻 Bear was here.
""",
    "order": "ORDER PLACED: 1x jar of honey is being shipped to your IP address. The bees know where you live.",
    "subscribe": "✓ Subscribed to Honey Facts! You will receive a honey fact every time you breathe. You cannot unsubscribe. The bees have your email now.",
    "sudo": "[sudo] password for honey: \nNice try. The bees don't recognize your authority.\nThis incident has been reported to the queen.",
    "rm -rf /": "You cannot delete honey. Honey is eternal. Honey was here before you. Honey will be here after you. Accept the honey.",
    "exit": "Goodbye. The bears will remember you chose to leave.",
    "whoami": "You are a person who connected to a honey server on purpose. Think about that.",
    "cat": "🐱 meow (cats don't have clearance for honey operations)",
    "ls": "jar1.honey  jar2.honey  jar3.honey  bees/  DO_NOT_OPEN/  definitely_not_more_honey.tar.gz",
    "cd bees/": "PERMISSION DENIED. The bees decide who enters. You were not chosen.",
    "passwd": "Changing password for user intruder.\nNew password: ILoveHoney2026!\nRetype new password: ILoveHoney2026!\npasswd: password updated successfully\n(it's not actually a password, it's a lifestyle)",
    "ping": "PING honey.local (127.0.0.1) 56(84) bytes of honey.\n64 bytes from honey: icmp_seq=1 ttl=64 time=sweet\n64 bytes from honey: icmp_seq=2 ttl=64 time=sticky\n64 bytes from honey: icmp_seq=3 ttl=64 time=delicious",
    "nmap": "Starting Nmap 7.94 ( https://nmap.org )\nHost is up (0.00042s latency).\nPORT     STATE   SERVICE\n22/tcp   open    honey-ssh\n80/tcp   open    honey-http\n443/tcp  open    honey-https\n8080/tcp open    honey-overflow\nAll ports return: 🍯",
}


def handle_connection(client_socket, address):
    """Handle an incoming connection with maximum honey."""
    ip, port = address
    print(f"[+] New connection from {ip}:{port} - Deploying honey...")
    print(f"[+] Logging to honey.log: Intruder arrived. Preparing honey.")

    try:
        # Send banner
        client_socket.send(random.choice(FAKE_PROMPTS).encode() + b"\n")
        time.sleep(0.5)
        client_socket.send(SSH_BANNER.encode())
        client_socket.send(b"\nhoney@jar:~$ ")

        while True:
            data = client_socket.recv(1024).decode().strip().lower()
            if not data:
                break

            print(f"[*] {ip} typed: '{data}'")

            if data == "exit" or data == "quit":
                client_socket.send(HONEY_COMMANDS["exit"].encode() + b"\n")
                break
            elif data == "fact":
                fact = random.choice(HONEY_FACTS)
                client_socket.send(f"\n🐝 {fact}\n".encode())
            elif data in HONEY_COMMANDS:
                client_socket.send(f"\n{HONEY_COMMANDS[data]}\n".encode())
            else:
                responses = [
                    f"'{data}': command not found. But honey was found. Have some honey.",
                    f"'{data}' is not a honey command. The bees are confused.",
                    f"Unknown command: '{data}'. Did you mean 'taste'? Everyone means 'taste'.",
                    f"'{data}'? That's not how honey works. Type 'help' for honey commands.",
                    f"The hive mind does not understand '{data}'. It only understands honey.",
                ]
                client_socket.send(f"\n{random.choice(responses)}\n".encode())

            client_socket.send(b"\nhoney@jar:~$ ")

    except (ConnectionResetError, BrokenPipeError):
        print(f"[-] {ip} disconnected (probably went to get real honey)")
    finally:
        client_socket.close()
        print(f"[-] Connection from {ip} closed. Honey levels stable.")


def start_server(host="0.0.0.0", port=2222):
    """Start the Honey SSH server."""
    print(f"[*] Starting Honey SSH on {host}:{port}")
    print(f"[*] Honey type: Manuka (Premium)")
    print(f"[*] Jar capacity: 32oz")
    print(f"[*] Bear detection: ARMED")
    print(f"[*] Waiting for connections (and bears)...\n")

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((host, port))
    server.listen(5)

    try:
        while True:
            client, address = server.accept()
            thread = threading.Thread(target=handle_connection, args=(client, address))
            thread.daemon = True
            thread.start()
    except KeyboardInterrupt:
        print("\n[*] Shutting down Honey SSH. The jars have been sealed.")
        print("[*] The bees thank you for your service.")
        server.close()


if __name__ == "__main__":
    start_server()
