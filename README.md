<div align="center">

<img alt="Isabella Pinheiro" src="assets/banner.png" width="100%">

![Student](https://img.shields.io/badge/Student-ADS_%40_UFPR-C1A0AC?style=flat-square&labelColor=2A2330)
![Focus](https://img.shields.io/badge/Focus-Security_%26_Infrastructure-C1A0AC?style=flat-square&labelColor=2A2330)
![Certified](https://img.shields.io/badge/Certified-CompTIA_Security%2B-C1A0AC?style=flat-square&labelColor=2A2330)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-C1A0AC?style=flat-square&logo=linkedin&logoColor=F0D9E4&labelColor=2A2330)](https://www.linkedin.com/in/isabella-pinheiro-cruz)
[![GitHub](https://img.shields.io/badge/GitHub-Repositories-C1A0AC?style=flat-square&logo=github&logoColor=F0D9E4&labelColor=2A2330)](https://github.com/isabella18pgdc?tab=repositories)

English · [Português](README.pt-BR.md)

</div>

## About me

I'm a Systems Analysis and Development student at UFPR, in Curitiba, graduating in 2028. I worked in HR before moving into IT, and today I study information security and network infrastructure.

I learn by building labs. So far I have a firewall home lab with OPNsense and a traffic analysis lab with Wireshark and nmap, and each repository documents how I set it up and what I learned.

I read English fluently, my conversation is intermediate (EF SET B1), and I'm studying German.

## Tech stack

### Languages and databases

<img src="assets/icons/languages.png" alt="Languages" height="52">

`Python` · `C` · `Java` · `JavaScript` · `SQL (MySQL, PostgreSQL)`

### Networking and firewall

<img src="assets/icons/network.png" alt="Networking" height="52">

`OPNsense` · `pfSense` · `VirtualBox` · `SSH`

### Security tools

<img src="assets/icons/security.png" alt="Security" height="52">

`Wireshark` · `nmap` · `tcpdump`

Basics: `Splunk` · `Google Chronicle` · `Suricata`

### Systems and tools

<img src="assets/icons/tools.png" alt="Tools" height="52">

`Linux (Ubuntu Server)` · `Windows` · `Git` · `GitHub` · `GitLab` · `Markdown`

### Foundations

`TCP/IP` · `VLANs` · `DHCP` · `DNS` · `Network segmentation` · `Firewall rules` · `Hardening` · `NIST CSF` · `NIST RMF` · `Incident response` · `Log analysis` · `Access control` · `MFA`

Basics: `VPN` · `LGPD` · `ISO 27001` · `COBIT`

## Featured projects

<p align="center">
  <a href="https://github.com/isabella18pgdc/homelab-firewall"><img src="assets/projects/homelab-firewall-en.png" alt="homelab-firewall" width="49%"></a>
  <a href="https://github.com/isabella18pgdc/wireshark-port-scan"><img src="assets/projects/wireshark-port-scan-en.png" alt="wireshark-port-scan" width="49%"></a>
</p>
<p align="center">
  <a href="https://github.com/isabella18pgdc/fila-impressora-c"><img src="assets/projects/fila-impressora-c-en.png" alt="fila-impressora-c" width="49%"></a>
  <a href="https://github.com/isabella18pgdc/brute-force-medusa"><img src="assets/projects/brute-force-medusa-en.png" alt="brute-force-medusa" width="49%"></a>
</p>
<p align="center">
  <a href="https://github.com/isabella18pgdc/malware-defense-lab"><img src="assets/projects/malware-defense-lab-en.png" alt="malware-defense-lab" width="49%"></a>
  <a href="https://github.com/isabella18pgdc/guardai-agent"><img src="assets/projects/guardai-agent-en.png" alt="guardai-agent" width="49%"></a>
</p>

<details>
<summary><b>homelab-firewall</b> · details</summary>

- OPNsense firewall protecting an Ubuntu Server inside VirtualBox
- Two networks: a host-only one to manage the firewall and an isolated internal network (LAB-LAN), where the server only talks through the firewall
- Interfaces, static IP on the LAN, DHCP server and filtering rules, with connectivity tests between the machines
- Every step documented in Markdown, with screenshots

</details>

<details>
<summary><b>wireshark-port-scan</b> · details</summary>

- Traffic captures in Wireshark inside the home lab, with SSH access to the server
- Port scan simulated with nmap and the scan pattern identified in the captures

</details>

<details>
<summary><b>fila-impressora-c</b> · details</summary>

- Data Structures I assignment at UFPR, done in pairs
- Print requests read from a text file into queues linked by priority

</details>

<details>
<summary><b>brute-force-medusa</b> · details</summary>

- SSH brute-force attack with Medusa from Kali against the Ubuntu Server in my home lab
- A weak password was found in about 20 seconds; I then turned on fail2ban, which banned the attacker's IP after 3 tries
- A strong password made the dictionary attack find nothing
- Everything in an isolated host-only network, against my own VM

</details>

<details>
<summary><b>malware-defense-lab</b> · details</summary>

- Studied two simple malware samples, a keylogger and a ransomware, running both in an isolated environment to see how they behave
- Wrote two Python detectors: one checks the Windows registry Run keys, the Startup folder and running processes; the other watches a folder and alerts when many files change in a short time
- The keylogger detector also flags some false positives, like the Python process running it, which shows why real detection needs more context than a simple heuristic
- Everything done in my own lab for educational purposes; only the defense code is in the repository, not the malware itself

</details>

<details>
<summary><b>guardai-agent</b> · details</summary>

- DIO challenge: I turned the DIO Agent, a study agent made only of Markdown files, into a defensive security mentor and ran it in Hermes Agent
- Wrote a vulnerability analysis skill, a security knowledge file and a new persona section, all linked in AGENTS.md
- Tested it with a Python login vulnerable to SQL injection: the agent found the flaw, I fixed it with a parameterized query and it confirmed the fix
- Improvement I chose: the agent always rates risk in the same table, with impact, probability and severity

</details>

## Certifications and courses

- CompTIA Security+ (SY0-701), passed in November 2026
- Google Cybersecurity Professional Certificate
- In progress: Cisco Networking Basics (Cisco Networking Academy) and Cybersecurity from Zero to Practice (Santander Open Academy)

## What comes next

<img src="assets/icons/next.png" alt="Next" height="52">

Cisco CCNA (200-301), planned for May 2027. In the lab: server hardening, DNS with Nginx and HTTPS, and a network topology with VLANs, ACLs and NAT. After that, AWS.
