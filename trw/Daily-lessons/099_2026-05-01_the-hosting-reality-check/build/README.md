# Build - The Hosting Reality Check

This is an IDEA lesson, so the build is two reusable assets:

1. **`hosting-decision-rubric.md`**: a scoring sheet. It tells you whether each project belongs on managed cloud, a VPS or bare metal, and it includes a "you own the uptime" checklist plus a one-line client-proposal version.
2. **`vps-reality-check.sh`**: a **read-only** health check for your VPS (for example the n8n box behind flow.titanstudy.com). It reports RAM/swap, recent out-of-memory kills, disk usage, Docker restart policies and memory limits, n8n log pruning, firewall, SSH password login, pending reboots and whether your URL plus `/healthz` answer.

Run it on the server:
```bash
scp vps-reality-check.sh root@YOUR_SERVER_IP:/root/
ssh root@YOUR_SERVER_IP 'bash /root/vps-reality-check.sh https://flow.titanstudy.com'
```
It exits with code 0 if there are no FAIL lines and 1 if there are, so you can also run it from cron (a scheduler on Linux) or from an n8n "Execute Command" node.
