# 🔥 Análise de Resiliência de Rede sob Ataque DDoS

## 📌 Descrição do Projeto

Este projeto tem como objetivo analisar o **comportamento e a resiliência de ativos de rede** quando submetidos a um cenário de **ataque de negação de serviço distribuída (DDoS)** em um ambiente de laboratório controlado.

O foco foi simular um **TCP SYN Flood**, gerar tráfego intenso e observar, através de monitoramento, o impacto direto na **latência da rede**, validando também a eficiência dos alertas configurados.

> ⚠️ **Projeto desenvolvido exclusivamente para fins educacionais e laboratoriais.**  
> Não utilize estas técnicas em ambientes de produção ou redes sem autorização.

---

## 🧪 Ambiente Utilizado

- **Sistema Operacional:** Ubuntu Server / Ubuntu Linux  
- **Automação:** Python  
- **Geração de Tráfego:** hping3  
- **Monitoramento:** Zabbix  
- **Editor de Texto:** Nano  
- **Rede:** Ambiente local (lab)

---

## ⚙️ Arquitetura do Lab

- Host atacante gerando tráfego TCP SYN Flood  
- Gateway/Roteador como alvo  
- Zabbix coletando métricas de latência (ICMP)  
- Scripts em Python para automação dos testes  

---

## 🚀 Funcionamento do Projeto

1. Scripts em **Python** automatizam a execução dos testes de estresse.
2. O **hping3** é utilizado para gerar tráfego massivo do tipo **TCP SYN Flood**, simulando um vetor comum de ataque DDoS.
3. Durante o ataque, o **Zabbix** monitora a latência da rede em tempo real.
4. A latência observada aumenta de aproximadamente **1 ms** para até **120 ms** sob estresse.
5. Os alertas do Zabbix são acionados conforme os thresholds configurados.

---

## 📊 Resultados Observados

- Aumento significativo da latência durante o ataque  
- Saturação do gateway devido ao alto volume de pacotes SYN  
- Validação da eficácia do monitoramento  
- Simulação de um cenário realista de estresse em rede  

---

## 📂 Estrutura do Projeto (exemplo)

```bash
.
├── scripts/
│   ├── stress_ddos.py
│   └── monitor_helper.py
├── docs/
│   └── lab_topologia.png
├── README.md
