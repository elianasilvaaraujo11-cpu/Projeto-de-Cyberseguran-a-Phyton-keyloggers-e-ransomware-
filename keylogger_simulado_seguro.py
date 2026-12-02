from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parent
LOG = ROOT / "registro_demo.txt"

def executar():
    print("=== Simulador didático de registro de entrada ===")
    print("Este programa NÃO captura teclas do sistema.")
    print("Você digitará manualmente uma frase fictícia nesta janela.")
    print("Não digite senhas, dados pessoais ou informações reais.")
    texto = input("\nDigite uma frase de teste e pressione Enter: ")
    registro = (
        f"[{datetime.now().isoformat(timespec='seconds')}] "
        f"Entrada de demonstração: {texto}\n"
    )
    with LOG.open("a", encoding="utf-8") as arquivo:
        arquivo.write(registro)
    print(f"\nRegistro local salvo em: {LOG}")
    print("Nenhum dado foi enviado pela rede ou por e-mail.")

if __name__ == "__main__":
    executar()
