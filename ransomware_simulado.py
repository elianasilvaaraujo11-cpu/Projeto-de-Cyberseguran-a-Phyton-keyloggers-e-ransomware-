from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken

ROOT = Path(__file__).resolve().parent
LAB = ROOT / "laboratorio" / "arquivos_teste"
KEY_FILE = ROOT / "chave_teste.key"
NOTE_FILE = LAB / "LEIA-ME-RESGATE.txt"

def preparar_arquivos():
    LAB.mkdir(parents=True, exist_ok=True)
    exemplos = {
        "relatorio.txt": "Este é um arquivo fictício para o laboratório.\n",
        "anotacoes.txt": "Nenhum dado real deve ser usado neste exercício.\n",
        "inventario.csv": "item,quantidade\ncaneta,12\ncaderno,4\n",
    }
    for nome, conteudo in exemplos.items():
        destino = LAB / nome
        if not destino.exists():
            destino.write_text(conteudo, encoding="utf-8")
    print(f"Arquivos de teste preparados em: {LAB}")

def obter_chave():
    if KEY_FILE.exists():
        return KEY_FILE.read_bytes()
    chave = Fernet.generate_key()
    KEY_FILE.write_bytes(chave)
    print(f"Chave de demonstração criada em: {KEY_FILE}")
    print("Guarde-a: sem ela, os arquivos criptografados não poderão ser recuperados.")
    return chave

def criptografar():
    preparar_arquivos()
    chave = obter_chave()
    fernet = Fernet(chave)
    alvos = [p for p in LAB.iterdir()
             if p.is_file() and p.suffix != ".enc" and p.name != NOTE_FILE.name]
    if not alvos:
        print("Nenhum arquivo novo para criptografar.")
        return
    for arquivo in alvos:
        conteudo = arquivo.read_bytes()
        arquivo.with_name(arquivo.name + ".enc").write_bytes(fernet.encrypt(conteudo))
        arquivo.unlink()
        print(f"[SIMULAÇÃO] Criptografado: {arquivo.name}")
    NOTE_FILE.write_text(
        "SIMULAÇÃO EDUCACIONAL — NÃO HÁ RESGATE REAL.\n"
        "Os arquivos desta pasta foram criptografados pelo laboratório.\n"
        "Para restaurá-los, execute: python ransomware_simulado.py e escolha 'descriptografar'.\n"
        "A chave de teste está no arquivo chave_teste.key.\n",
        encoding="utf-8"
    )
    print(f"Mensagem demonstrativa criada: {NOTE_FILE.name}")

def descriptografar():
    if not KEY_FILE.exists():
        print("Chave não encontrada. Nada foi alterado.")
        return
    fernet = Fernet(KEY_FILE.read_bytes())
    arquivos = list(LAB.glob("*.enc"))
    if not arquivos:
        print("Nenhum arquivo .enc encontrado.")
        return
    for arquivo in arquivos:
        try:
            conteudo = fernet.decrypt(arquivo.read_bytes())
        except InvalidToken:
            print(f"Chave inválida ou arquivo alterado: {arquivo.name}")
            continue
        original = arquivo.with_suffix("")
        if original.exists():
            print(f"Destino já existe; mantendo {arquivo.name} sem sobrescrever.")
            continue
        original.write_bytes(conteudo)
        arquivo.unlink()
        print(f"[RECUPERADO] {original.name}")
    if not list(LAB.glob("*.enc")) and NOTE_FILE.exists():
        NOTE_FILE.unlink()
        print("Mensagem demonstrativa removida.")

def menu():
    print("\n=== Ransomware simulado — laboratório local ===")
    print("1. Criar arquivos de teste")
    print("2. Criptografar arquivos de teste")
    print("3. Descriptografar / recuperar")
    print("4. Sair")
    escolha = input("Escolha: ").strip()
    if escolha == "1":
        preparar_arquivos()
    elif escolha == "2":
        print("A operação fica restrita à pasta laboratorio/arquivos_teste.")
        if input("Digite SIM para continuar: ").strip() == "SIM":
            criptografar()
        else:
            print("Operação cancelada.")
    elif escolha == "3":
        descriptografar()
    elif escolha == "4":
        return False
    else:
        print("Opção inválida.")
    return True

if __name__ == "__main__":
    while menu():
        pass
