# Defesa em Python | Ransomware e keylogger

Projeto educacional para o desafio da DIO · Python 3.12 · 7 testes automatizados

**Como confirmar a recuperação de um documento? Quando um registro de entrada merece investigação?** Este laboratório responde às duas perguntas com uma amostra CSV e dois cenários de atividade fictícia.

[Relatório da execução](evidencias/relatorio.md) · [Resultado dos testes](evidencias/testes.txt) · [Código](laboratorio.py)

## Como reproduzir no Windows

Extraia o ZIP. Abra a pasta que contém `laboratorio.py` no VS Code e use o terminal PowerShell. É necessário ter Python 3.12 instalado com o inicializador `py`.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe laboratorio.py
.\.venv\Scripts\python.exe -m unittest -v
```

A primeira linha cria um ambiente virtual. A segunda instala a dependência e pode precisar de internet. As duas últimas executam o laboratório e os testes localmente. Se o comando `py` estiver indisponível, confira a versão com `python --version` e use `python -m venv .venv` com Python 3.12.

Abra o caminho exibido no terminal. Cada execução cria uma pasta exclusiva em `saida/`. O Git ignora essa pasta. A pasta `evidencias/` contém uma execução de referência feita em Linux com Python 3.12.16 e cryptography 50.0.0.

## Experimento 1 • Disponibilidade e recuperação

Um ransomware pode tornar documentos inacessíveis e exigir pagamento. Um anexo enganoso pode induzir alguém a executar um programa, e permissões excessivas podem ampliar o impacto sobre pastas compartilhadas. O exercício isola a etapa de transformação dos dados.

1. O programa cria [original.csv](evidencias/original.csv) com dois pedidos inventados. A entrada é uma constante de 51 bytes.
2. O Fernet gera um token criptografado em memória com uma chave temporária. O [aviso de resgate simulado](evidencias/aviso.txt) representa a mensagem que o usuário veria. O CSV original permanece acessível.
3. O programa descriptografa o token na mesma execução, compara todos os bytes e grava [recuperado.csv](evidencias/recuperado.csv). A chave e o token ficam apenas em memória.
4. O relatório registra os dois hashes SHA-256. Para repetir a verificação no PowerShell, entre na pasta do ensaio e rode `Get-FileHash .\original.csv, .\recuperado.csv`.

**Resultado observado.** O token ocupou 164 bytes e os 51 bytes originais foram recuperados integralmente. O hash facilita a conferência posterior. A comparação direta demonstrou igualdade no ensaio. Uma restauração a partir de backup independente ainda precisa ser testada separadamente.

## Experimento 2 • Triagem de possível keylogging

Um keylogger pode expor credenciais ao registrar o que a pessoa digita. Um instalador falso é um exemplo de risco. A dificuldade para o analista é que editores e ferramentas de acessibilidade também podem processar entradas legítimas.

O arquivo [eventos.txt](evidencias/eventos.txt) contém a sequência fixa `D I O [ENTER]`. A indicação de e-mail bloqueado é fictícia. O programa não monitora o teclado, não se oculta e não abre conexões. O exercício usa a opção de documentação e simulação prevista no desafio.

| Cenário | Sinais atribuídos ao mesmo processo | Decisão |
|---|---|---|
| Editor | Entrada e registro | SEM CORRELACAO |
| Aplicativo desconhecido | Entrada, registro e tentativa fictícia de saída bloqueada | INVESTIGAR |

A função `avaliar` transforma os sinais em um conjunto. Assim, registrar duas entradas não substitui o terceiro sinal. O resultado independe da ordem. A regra pressupõe que os sinais já pertencem à mesma sessão e ao mesmo processo.

**Limite da regra.** Um editor com sincronização bloqueada pode gerar um falso positivo. Um programa que armazena dados apenas localmente pode passar despercebido. Para investigar, confira a origem do aplicativo, sua finalidade, o destino da conexão e a linha do tempo dos alertas. Nenhum evento real foi coletado.

## Prevenção e resposta

| Medida | Aplicação prática | Como verificar |
|---|---|---|
| Antivírus e proteção de endpoint | Manter proteção comportamental ativa e investigar alterações em massa | Conferir atualizações e histórico de alertas |
| Firewall | Restringir saídas incompatíveis com a função de cada aplicativo | Revisar bloqueios por processo e destino |
| Sandboxing | Avaliar arquivos suspeitos em ambiente isolado administrado pela equipe de segurança | Conferir isolamento de rede e ausência de pastas compartilhadas |
| Conscientização | Confirmar remetente e origem de instaladores por canal confiável | Exercitar o relato de mensagens suspeitas |
| Backup e acesso mínimo | Manter cópias offline e limitar escrita em compartilhamentos | Restaurar amostras periodicamente e conferir o conteúdo |

Em um incidente real, isole da rede a máquina suspeita, acione a equipe responsável e preserve os registros conforme o plano de resposta. Se houver indício de captura de credenciais, use um dispositivo confiável para revogar sessões e trocar senhas. Antes de restaurar, confirme a contenção e a integridade das cópias.

## Exercício de revisão

Em uma cópia do projeto, retire o sinal `saida_bloqueada` do cenário do aplicativo e execute novamente. Compare os dois relatórios. A decisão deve mudar para `SEM CORRELACAO`. Explique por que esse resultado ainda permite a hipótese de coleta local.

## Referências

- [MITRE ATT&CK • T1486, Data Encrypted for Impact](https://attack.mitre.org/techniques/T1486/)
- [MITRE ATT&CK • T1056.001, Keylogging](https://attack.mitre.org/techniques/T1056/001/)
- [CISA • Guia de prevenção e resposta a ransomware](https://www.cisa.gov/sites/default/files/2023-06/stopransomware_guide_508c_0.pdf)
- [Cryptography • Fernet](https://cryptography.io/en/latest/fernet/)
