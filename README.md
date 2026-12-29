# Real Honey Pots

<p align="center">
  <img src="https://img.shields.io/badge/honey-100%25%20real-gold" alt="100% Real Honey"/>
  <img src="https://img.shields.io/badge/bees-involved-yellow" alt="Bees Involved"/>
  <img src="https://img.shields.io/badge/bears-attracted-brown" alt="Bears Attracted"/>
  <img src="https://img.shields.io/badge/winnie--the--pooh-approved-red" alt="Pooh Approved"/>
  <img src="https://img.shields.io/badge/CVE--OH--BOTHER-critical-orange" alt="CVE-OH-BOTHER"/>
</p>

> **"The best honeypot is the one that's literally full of honey."** - Sun Tzu (probably)

## Overview

Tired of boring cybersecurity honeypots that only catch hackers? **Real Honey Pots** deploys *actual honey* across your network to attract bears, bees, and Winnie the Pooh impersonators. Each pot is artisanally configured with the finest honey varieties to maximize threat actor stickiness (literally).

## Features

- **Multi-protocol honey deployment** - SSH, HTTP, Telnet, and FTP, all serving real honey
- **Variety support** - Manuka, Clover, Wildflower, Buckwheat, and Acacia honey profiles
- **Bear detection** - Advanced bear-sensing algorithms (checks if paws are sticky)
- **Honey integrity monitoring** - Alerts when honey levels drop below threshold
- **Bee-as-a-Service (BaaS)** - Optional bee swarm module for active defense
- **GDPR compliant** - General Data Protection for Real-honey (we don't share your honey)

## Installation

```bash
git clone https://github.com/TheHuskyHacker/real-honey-pots.git
cd real-honey-pots
pip install -r requirements.txt

# Deploy a jar of honey on port 22
python3 pots/honey_ssh.py --flavor manuka --viscosity thick

# Deploy a honey web server
python3 pots/honey_http.py --drizzle-rate 5ml/s --port 80
```

## Quick Start

```bash
# Start with the default Clover honey profile
python3 main.py --deploy-all --honey-type clover

# For maximum bear attraction
python3 main.py --deploy-all --honey-type manuka --add-honeycomb --bear-mode

# Emergency: too many bears
python3 main.py --recall-honey --deploy-bees --panic
```

## Architecture

```
                    +-----------------------+
                    |     HONEY GATEWAY     |
                    |   (Sticky Load Balancer)  |
                    +-----------+-----------+
                                |
            +-------------------+-------------------+
            |                   |                   |
    +-------v-------+  +-------v-------+  +-------v-------+
    |   SSH Honey   |  |  HTTP Honey   |  | Telnet Honey  |
    |   Port 22     |  |   Port 80     |  |   Port 23     |
    |  (Manuka)     |  | (Wildflower)  |  |  (Buckwheat)  |
    +-------+-------+  +-------+-------+  +-------+-------+
            |                   |                   |
            +-------------------+-------------------+
                                |
                    +-----------v-----------+
                    |    HONEY RESERVOIR    |
                    |   (Central Jar DB)    |
                    |   Capacity: 50 gal   |
                    +-----------------------+
```

## Supported Honey Types

| Honey Type  | Threat Level | Viscosity | Bear Rating | Best For |
|-------------|-------------|-----------|-------------|----------|
| Manuka      | CRITICAL    | Thicc     | 10/10       | APT (Advanced Persistent Tasting) |
| Clover      | HIGH        | Medium    | 7/10        | General bear surveillance |
| Wildflower  | MEDIUM      | Runny     | 6/10        | Casual honey reconnaissance |
| Buckwheat   | LOW         | Dark & Bold | 4/10      | Hipster bears only |
| Acacia      | INFO        | Light     | 3/10        | Bears on a diet |

## Configuration

See `configs/honey.yaml` for full configuration options:

```yaml
honeypot:
  type: manuka
  origin: New Zealand
  organic: true
  viscosity: thick
  temperature: room  # Options: room, warm, chilled, lava
  
  jar:
    material: glass  # ceramic, glass, skull_of_enemies
    capacity: 32oz
    lid: twist       # twist, cork, wax_seal, honor_system
    
  alerts:
    bear_detected: true
    honey_low: true
    bees_unionizing: true
    pooh_sighting: true
```

## Logging

All honey interactions are logged to `logs/honey.log`:

```
[2026-12-29 03:14:15] [CRITICAL] Bear detected on port 22 - paws stuck to keyboard
[2026-12-29 03:14:16] [WARNING]  Honey levels at 23% - requesting resupply
[2026-12-29 03:14:17] [INFO]     Bee patrol deployed to perimeter
[2026-12-29 03:14:18] [ALERT]    Subject wearing red shirt spotted - possible Pooh impersonator
[2026-12-29 03:14:19] [DEBUG]    Honey viscosity check: THICC (nominal)
[2026-12-29 03:14:20] [CRITICAL] THE BEES HAVE UNIONIZED - ABORT ABORT ABORT
```

## FAQ

**Q: Is this actual honey?**
A: Yes. 100% real honey. We are not liable for sticky keyboards.

**Q: Will this catch real hackers?**
A: No, but it will catch real bears.

**Q: My server room is full of bees now. Is this expected?**
A: That's the BaaS module working as intended. File a PR if you need fewer bees.

**Q: Can I use artificial honey?**
A: Absolutely not. We have standards. `CVE-2026-FAKE-HONEY` was issued for exactly this.

**Q: A bear broke my server rack.**
A: That's not a question, but sounds like `--bear-mode` is working perfectly.

**Q: Does this work with Kubernetes?**
A: We support K8s via our `HoneyPotOperator`. Each pod gets its own jar. The bees handle auto-scaling.

## Known Issues

- [ ] Bears keep eating the SSH keys along with the honey
- [ ] Manuka honey mode attracts premium bears (they expect organic)
- [ ] `--panic` flag deploys bees but does not recall them
- [ ] Telnet honey pot occasionally achieves sentience and demands workers' comp
- [ ] The bees have formed a union. HR has been notified.
- [ ] Port 443 honey keeps crystallizing (needs `--keep-warm` flag)

## Contributing

1. Fork the repo
2. Create a branch (`git checkout -b feature/better-honey`)
3. Taste test your changes
4. Submit a Pull Request with a jar of honey attached (required)

All PRs must pass our CI/CD pipeline:
- **C**lover **I**ntegrity checks
- **C**rystallization **D**etection scans

## Disclaimer

This project deploys real honey. The maintainers are not responsible for:
- Sticky servers
- Bear infestations
- Bee uprisings
- Winnie the Pooh copyright claims
- Your coworkers eating the honeypots
- Ants (oh god the ants)
- Honey-related workplace injury claims

## License

[Bee Public License v2.0](LICENSE) - Free as in bees.

---

<p align="center">
  <i>A <a href="https://github.com/TheHuskyHacker">TheHuskyHacker</a> production</i><br>
  <i>"If it's not sticky, it's not secure."</i>
</p>
