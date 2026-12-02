# Laboratório seguro: simulação de malware em Python

## Objetivo
Este projeto demonstra, de forma controlada, dois conceitos de cibersegurança:
- criptografia e recuperação de arquivos, em uma simulação local de ransomware;
- registro explícito de uma entrada digitada pelo usuário, como demonstração didática do conceito de keylogger.

Todos os arquivos usados pelo ransomware são fictícios e ficam em `laboratorio/arquivos_teste`.

## Estrutura
- `ransomware_simulado.py` — menu para criar, criptografar e recuperar arquivos fictícios.
- `keylogger_simulado_seguro.py` — salva uma frase digitada voluntariamente em `registro_demo.txt`.
- `requirements.txt` — dependência da parte de criptografia.
- `Relatorio_Projeto_Ciberseguranca.docx` — relatório da atividade, etapas, resultados e defesa.

## Requisitos e instalação
Python 3.9 ou superior.

```bash
python -m pip install -r requirements.txt
```

A biblioteca utilizada é `cryptography`, por meio de Fernet, que oferece criptografia autenticada.

## Execução do ransomware simulado
```bash
python ransomware_simulado.py
```
No menu:
1. Crie os arquivos de teste.
2. Escolha a criptografia e digite `SIM` para confirmar.
3. Escolha a descriptografia para recuperar os arquivos.
4. Saia.

A simulação cria `relatorio.txt`, `anotacoes.txt` e `inventario.csv`. Na criptografia, cria `chave_teste.key`, substitui os originais por versões `.enc` e gera `LEIA-ME-RESGATE.txt`. Na recuperação, restaura os originais e remove os arquivos criptografados. A chave deve ser preservada durante o teste.

**Importante:** use apenas os arquivos de laboratório. Não coloque documentos pessoais ou de trabalho nessa pasta. Não apague a chave antes de recuperar os arquivos.

## Execução do simulador de keylogger seguro
```bash
python keylogger_simulado_seguro.py
```
Digite uma frase fictícia no terminal. O programa acrescenta o texto e a data/hora a `registro_demo.txt`.

Esta versão não captura teclas fora do terminal, não opera em segundo plano, não tenta ocultar sua atividade e não transmite dados. Não digite senhas ou informações pessoais.

## Registro de validação
Na validação do projeto, o menu do ransomware foi executado na sequência: criar arquivos, criptografar, confirmar com `SIM`, descriptografar e sair. Foram processados três arquivos de teste; os três foram recuperados e a nota demonstrativa foi removida. A execução terminou com código de saída 0.

O simulador de entrada também foi executado com a frase fictícia `teste ficticio de laboratorio`. O registro foi salvo em `registro_demo.txt` e a execução terminou com código de saída 0.

Esses resultados descrevem a validação realizada no ambiente de teste. Ao reproduzir em outro computador, confira a saída do seu próprio terminal.

## Dificuldades e cuidados observados
- A chave precisa ser preservada para que a recuperação funcione.
- É importante separar claramente os arquivos originais dos arquivos `.enc`.
- A recuperação não deve sobrescrever um arquivo original que já exista.
- A demonstração de registro de entrada foi mantida manual e local para evitar captura de informações de terceiros.

## Reflexão sobre prevenção e defesa
- **Antivírus/EDR:** manter proteção em tempo real e atualizações; investigar alterações em massa e comportamentos incomuns.
- **Firewall:** restringir conexões de saída desnecessárias e monitorar tráfego inesperado.
- **Backups:** manter cópias versionadas, offline ou imutáveis e testar a restauração.
- **Sandboxing:** analisar arquivos suspeitos em máquinas virtuais descartáveis, isoladas da rede e sem pastas compartilhadas.
- **Atualizações:** corrigir sistema operacional, navegadores e aplicações.
- **Privilégio mínimo:** evitar contas administrativas no uso diário e limitar permissões de escrita.
- **Conscientização:** desconfiar de anexos, links, macros e pedidos urgentes; confirmar solicitações por canal independente.
- **Resposta a incidentes:** isolar o equipamento afetado, comunicar a equipe responsável, preservar evidências e restaurar a partir de backups limpos.

## Limitações e ética
O projeto não contém persistência, execução oculta, evasão de antivírus, propagação, captura global de teclado ou exfiltração por e-mail. O objetivo é estudar os conceitos sem criar uma ferramenta operacional de vigilância ou dano.
