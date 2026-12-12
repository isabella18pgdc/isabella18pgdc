<div align="center">

<img alt="Isabella Pinheiro" src="assets/banner.png" width="100%">

![Estudante](https://img.shields.io/badge/Estudante-ADS_%40_UFPR-C1A0AC?style=flat-square&labelColor=2A2330)
![Foco](https://img.shields.io/badge/Foco-Seguran%C3%A7a_e_Infraestrutura-C1A0AC?style=flat-square&labelColor=2A2330)
![Certificada](https://img.shields.io/badge/Certificada-CompTIA_Security%2B-C1A0AC?style=flat-square&labelColor=2A2330)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Conectar-C1A0AC?style=flat-square&logo=linkedin&logoColor=F0D9E4&labelColor=2A2330)](https://www.linkedin.com/in/isabella-pinheiro-cruz)
[![GitHub](https://img.shields.io/badge/GitHub-Reposit%C3%B3rios-C1A0AC?style=flat-square&logo=github&logoColor=F0D9E4&labelColor=2A2330)](https://github.com/isabella18pgdc?tab=repositories)

[English](README.md) · Português

</div>

## Sobre mim

Sou estudante de Análise e Desenvolvimento de Sistemas na UFPR, em Curitiba, com formatura prevista para 2028. Trabalhei com RH antes de migrar para TI e hoje estudo segurança da informação e infraestrutura de redes.

Aprendo montando laboratórios. Até agora tenho um home lab de firewall com OPNsense e um lab de análise de tráfego com Wireshark e nmap, e cada repositório documenta como montei e o que aprendi.

Leio em inglês com fluência, minha conversação é intermediária (EF SET B1) e estou estudando alemão.

## Tecnologias

### Linguagens e bancos de dados

<img src="assets/icons/languages.png" alt="Linguagens" height="52">

`Python` · `C` · `Java` · `JavaScript` · `SQL (MySQL, PostgreSQL)`

### Redes e firewall

<img src="assets/icons/network.png" alt="Redes" height="52">

`OPNsense` · `pfSense` · `VirtualBox` · `SSH`

### Ferramentas de segurança

<img src="assets/icons/security.png" alt="Segurança" height="52">

`Wireshark` · `nmap` · `tcpdump`

Noções: `Splunk` · `Google Chronicle` · `Suricata`

### Sistemas e ferramentas

<img src="assets/icons/tools.png" alt="Ferramentas" height="52">

`Linux (Ubuntu Server)` · `Windows` · `Git` · `GitHub` · `GitLab` · `Markdown`

### Base

`TCP/IP` · `VLANs` · `DHCP` · `DNS` · `Segmentação de rede` · `Regras de firewall` · `Hardening` · `NIST CSF` · `NIST RMF` · `Resposta a incidentes` · `Análise de logs` · `Controle de acessos` · `MFA`

Noções: `VPN` · `LGPD` · `ISO 27001` · `COBIT`

## Projetos em destaque

<p align="center">
  <a href="https://github.com/isabella18pgdc/homelab-firewall"><img src="assets/projects/homelab-firewall-pt.png" alt="homelab-firewall" width="49%"></a>
  <a href="https://github.com/isabella18pgdc/wireshark-port-scan"><img src="assets/projects/wireshark-port-scan-pt.png" alt="wireshark-port-scan" width="49%"></a>
</p>
<p align="center">
  <a href="https://github.com/isabella18pgdc/fila-impressora-c"><img src="assets/projects/fila-impressora-c-pt.png" alt="fila-impressora-c" width="49%"></a>
  <a href="https://github.com/isabella18pgdc/brute-force-medusa"><img src="assets/projects/brute-force-medusa-pt.png" alt="brute-force-medusa" width="49%"></a>
</p>
<p align="center">
  <a href="https://github.com/isabella18pgdc/malware-defense-lab"><img src="assets/projects/malware-defense-lab-pt.png" alt="malware-defense-lab" width="49%"></a>
  <a href="https://github.com/isabella18pgdc/guardai-agent"><img src="assets/projects/guardai-agent-pt.png" alt="guardai-agent" width="49%"></a>
</p>

<details>
<summary><b>homelab-firewall</b> · detalhes</summary>

- Firewall OPNsense protegendo um Ubuntu Server dentro do VirtualBox
- Duas redes: uma host-only para administrar o firewall e uma rede interna isolada (LAB-LAN), em que o servidor só se comunica passando pelo firewall
- Interfaces, IP estático na LAN, servidor DHCP e regras de filtragem, com testes de conectividade entre as máquinas
- Cada etapa documentada em Markdown, com prints

</details>

<details>
<summary><b>wireshark-port-scan</b> · detalhes</summary>

- Capturas de tráfego no Wireshark dentro do home lab, com acesso ao servidor por SSH
- Port scan simulado com nmap e o padrão do scan identificado nas capturas

</details>

<details>
<summary><b>fila-impressora-c</b> · detalhes</summary>

- Trabalho de Estrutura de Dados I na UFPR, feito em dupla
- Pedidos de impressão lidos de um arquivo de texto para filas encadeadas por prioridade

</details>

<details>
<summary><b>brute-force-medusa</b> · detalhes</summary>

- Ataque de força bruta por SSH com o Medusa, do Kali contra o Ubuntu Server do meu home lab
- A senha fraca foi achada em cerca de 20 segundos; depois liguei o fail2ban, que baniu o IP do atacante na 3ª tentativa
- Com uma senha forte, o ataque de dicionário não achou nada
- Tudo numa rede isolada host-only, contra uma VM minha

</details>

<details>
<summary><b>malware-defense-lab</b> · detalhes</summary>

- Estudei dois malwares simples, um keylogger e um ransomware, rodando os dois num ambiente isolado só pra ver o comportamento
- Escrevi dois detectores em Python: um verifica as chaves Run do registro do Windows, a pasta Startup e os processos; o outro vigia uma pasta e alerta quando muitos arquivos são alterados em pouco tempo
- O detector de keylogger também marca alguns falsos positivos, como o próprio Python que está rodando ele, o que mostra na prática por que detecção de verdade precisa de mais contexto que uma heurística simples
- Tudo feito no meu laboratório, com finalidade educacional; o código dos malwares não está no repositório, só a parte de defesa

</details>

<details>
<summary><b>guardai-agent</b> · detalhes</summary>

- Desafio da DIO: transformei o DIO Agent, um agente de estudos feito só com arquivos Markdown, num mentor de segurança defensiva e rodei no Hermes Agent
- Escrevi uma skill de análise de vulnerabilidades, uma base de conhecimento de segurança e uma seção nova na persona, tudo ligado no AGENTS.md
- Testei com um login em Python vulnerável a SQL injection: o agente achou a falha, eu corrigi com consulta parametrizada e ele confirmou a correção
- A melhoria que escolhi: o agente avalia o risco sempre na mesma tabela, com impacto, probabilidade e severidade

</details>

## Certificações e cursos

- CompTIA Security+ (SY0-701), aprovada em novembro de 2026
- Google Cybersecurity Professional Certificate
- Em andamento: Cisco Networking Basics (Cisco Networking Academy) e Cibersegurança do Zero à Prática (Santander Open Academy)

## Próximos passos

<img src="assets/icons/next.png" alt="Próximos" height="52">

Cisco CCNA (200-301), prova prevista para maio de 2027. No lab: hardening do servidor, DNS com Nginx e HTTPS, e uma topologia de rede com VLANs, ACLs e NAT. Depois, AWS.
