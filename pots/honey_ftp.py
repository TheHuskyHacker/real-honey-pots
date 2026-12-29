#!/usr/bin/env python3
"""
Honey FTP - File Transfer Pot-ocol
Every file is honey. Every directory is honey. You are honey now.
"""

import socket
import threading
import random
import time

FTP_BANNER = "220 HoneyFTP Server v2.6 (Manuka Edition) - All files are honey.\r\n"

DIRECTORY_LISTING = """drwxr-xr-x  2 bee  hive  4096 Dec 29 03:14 manuka/
drwxr-xr-x  2 bee  hive  4096 Dec 29 03:14 clover/
drwxr-xr-x  2 bee  hive  4096 Dec 29 03:14 wildflower/
-rw-r--r--  1 bee  hive  32oz Dec 29 03:14 jar1.honey
-rw-r--r--  1 bee  hive  32oz Dec 29 03:14 jar2.honey
-rw-r--r--  1 bee  hive  16oz Dec 29 03:14 emergency_honey.honey
-rw-r--r--  1 bee  hive   1oz Dec 29 03:14 sample_free_taste.honey
-rw-------  1 bee  hive   TOP Dec 29 03:14 .secret_honey_recipe
-rw-r--r--  1 bee  hive  4096 Dec 29 03:14 definitely_not_a_flag.txt
-rwxr-xr-x  1 bee  hive  8192 Dec 29 03:14 deploy_more_bees.sh
drwx------  2 bear hive  4096 Dec 29 03:14 bears_only/
"""

FILE_CONTENTS = {
    "definitely_not_a_flag.txt": "flag{this_is_not_a_flag_this_is_honey_you_sweet_sweet_fool}\n\n...just kidding. It's honey all the way down.\n",
    ".secret_honey_recipe": "CLASSIFIED - EYES ONLY (bee eyes, specifically)\n\nTake flowers.\nAdd bees.\nWait.\n\nThat's it. That's the recipe.\n",
    "deploy_more_bees.sh": '#!/bin/bash\n# Deploy more bees\necho "Deploying bees..."\nfor i in $(seq 1 10000); do\n    echo "🐝 Bee $i deployed"\ndone\necho "bzzzzzzzzzzzzzz"\necho "The bees have been deployed. There is no going back."\n',
}

FTP_RESPONSES = {
    "USER": "331 Honey requires no password. But we're watching you.\r\n",
    "PASS": "230 Login successful. Welcome to the hive. 🐝\r\n",
    "SYST": "215 BeeOS Type: Honey\r\n",
    "PWD":  '257 "/honey/is/everywhere" is the current directory\r\n',
    "TYPE": "200 Type set to HONEY. All types are honey here.\r\n",
    "PASV": "227 Entering Passive Mode (honey is always passive until you steal it)\r\n",
    "QUIT": "221 Goodbye. Take some honey for the road. 🍯\r\n",
    "FEAT": "211-Features:\r\n HONEY\r\n BEES\r\n BEARS\r\n MORE_HONEY\r\n211 End\r\n",
    "CWD":  "250 Directory changed. It's still all honey though.\r\n",
    "MKD":  "257 Directory created. It has been pre-filled with honey.\r\n",
    "RMD":  "550 Cannot remove directory: it's full of honey and bees.\r\n",
    "DELE": "550 Cannot delete: honey is eternal and so are these files.\r\n",
    "STOR": "226 Upload complete. Your file has been converted to honey.\r\n",
    "SITE": "502 SITE commands not supported. This site is a jar.\r\n",
    "HELP": "214 Help yourself to some honey. That's all the help you get.\r\n",
    "NOOP": "200 NOOP acknowledged. The bees nod in approval.\r\n",
    "ABOR": "226 Transfer aborted. But the honey remains.\r\n",
}


def handle_ftp_client(client_socket, address):
    """Handle an FTP connection with aggressive honey."""
    ip, port = address
    print(f"[+] FTP connection from {ip}:{port}")

    try:
        client_socket.send(FTP_BANNER.encode())

        while True:
            data = client_socket.recv(1024).decode().strip()
            if not data:
                break

            cmd = data.split()[0].upper() if data.split() else ""
            args = " ".join(data.split()[1:]) if len(data.split()) > 1 else ""

            print(f"[FTP] {ip} -> {data}")

            if cmd == "LIST" or cmd == "NLST":
                client_socket.send(b"150 Opening honey directory listing.\r\n")
                time.sleep(0.3)
                client_socket.send(DIRECTORY_LISTING.encode())
                client_socket.send(b"226 Directory listing complete. It's all honey.\r\n")
            elif cmd == "RETR":
                filename = args
                if filename in FILE_CONTENTS:
                    client_socket.send(f"150 Opening honey stream for {filename}\r\n".encode())
                    time.sleep(0.3)
                    client_socket.send(FILE_CONTENTS[filename].encode())
                    client_socket.send(b"226 Transfer complete. Enjoy your honey.\r\n")
                else:
                    client_socket.send(f"150 Opening honey stream for {filename}\r\n".encode())
                    time.sleep(0.3)
                    honey_amount = random.choice(["8oz", "16oz", "32oz", "1 gallon"])
                    client_socket.send(
                        f"[This file has been replaced with {honey_amount} of honey]\r\n"
                        f"[Original file was consumed by bears on 2026-12-25]\r\n"
                        f"[Merry Christmas from the bees]\r\n".encode()
                    )
                    client_socket.send(b"226 Honey transfer complete.\r\n")
            elif cmd == "SIZE":
                sizes = ["32oz", "16oz", "1_jar", "enough", "not_enough", "infinite"]
                client_socket.send(f"213 {random.choice(sizes)}\r\n".encode())
            elif cmd == "QUIT":
                client_socket.send(FTP_RESPONSES["QUIT"].encode())
                break
            elif cmd in FTP_RESPONSES:
                client_socket.send(FTP_RESPONSES[cmd].encode())
            else:
                responses = [
                    f"502 '{cmd}' not understood. Try 'HONEY' instead.\r\n",
                    f"502 Command '{cmd}' replaced with honey.\r\n",
                    f"502 The bees don't know what '{cmd}' means.\r\n",
                ]
                client_socket.send(random.choice(responses).encode())

    except (ConnectionResetError, BrokenPipeError):
        print(f"[-] {ip} disconnected from FTP (fled the bees)")
    finally:
        client_socket.close()


def start_server(host="0.0.0.0", port=2121):
    """Start the Honey FTP server."""
    print(f"[*] Starting Honey FTP on {host}:{port}")
    print(f"[*] All files have been replaced with honey.")
    print(f"[*] The bees are your sysadmins now.\n")

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((host, port))
    server.listen(5)

    try:
        while True:
            client, address = server.accept()
            thread = threading.Thread(target=handle_ftp_client, args=(client, address))
            thread.daemon = True
            thread.start()
    except KeyboardInterrupt:
        print("\n[*] Honey FTP shutting down. Files remain honey.")
        server.close()


if __name__ == "__main__":
    start_server()
