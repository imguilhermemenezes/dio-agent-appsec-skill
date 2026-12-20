# DIO Agent — Especialização em Análise de Vulnerabilidades

Projeto de especialização do **DIO Agent**, transformando-o em um mentor de cibersegurança capaz de conduzir uma análise de vulnerabilidade como um profissional de segurança faria: entendendo o contexto, avaliando impacto, probabilidade e severidade, e orientando a correção — sem simplesmente entregar respostas prontas ou comandos de ataque.

> O agente **não foi treinado** com nenhum modelo novo. Toda a especialização vem de arquivos em Markdown lidos pelo harness (Hermes): uma _skill_, um arquivo de conhecimento e ajustes na persona.

## A especialização escolhida

Foi criada a skill **`vulnerability-analysis`**, focada em ensinar o estudante a pensar como um analista de segurança durante uma investigação, seguindo um processo estruturado (entender o cenário → explicar o conceito → analisar risco → investigar como um profissional → recomendar melhorias → verificar o aprendizado), em vez de apenas apontar a falha e a correção.

A escolha teve como objetivo evitar que o agente funcione como um "gerador de exploits" e reforçar, em cada interação, o raciocínio defensivo: perguntar o contexto antes de sugerir qualquer ação, nunca tratar hipótese como certeza, e sempre recomendar medidas de mitigação.

## Arquivos criados/alterados

| Arquivo                                   | Função                                                                                                                                                                                                                                                          |
| ----------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `skills/vulnerability-analysis/SKILL.md`  | Roteiro que o agente segue: quando ativar a skill, processo de análise em etapas, formato de saída (Resumo, Conceito, Impacto, Investigação, Correção, Aprendizado) e regras defensivas (nunca incentivar ataques reais, nunca fornecer instruções de invasão). |
| `skills/vulnerability-analysis/README.md` | Explicação da skill em linguagem humana — objetivo e fluxo resumido, para quem for ler o repositório sem abrir o `SKILL.md`.                                                                                                                                    |
| `agent/knowledge/security-basics.md`      | Base de conhecimento do agente: definições de vulnerabilidade, ameaça e risco, a tríade CIA (Confidencialidade, Integridade, Disponibilidade) e boas práticas de segurança.                                                                                     |
| `agent/persona.md`                        | _(descreva aqui o trecho adicionado — ex.: instrução para o agente assumir a postura de um analista de AppSec que investiga antes de recomendar, e que sempre considera a tríade CIA ao avaliar impacto)_                                                       |
| `AGENTS.md`                               | Nova linha na tabela de skills, indicando quando o agente deve acionar `vulnerability-analysis` _(cole aqui a linha exata adicionada)_                                                                                                                          |

## Código de teste

Para validar a skill, foi criado um `app.py` com uma função de login vulnerável a **SQL Injection**, por concatenar diretamente a entrada do usuário na query:

```python
import sqlite3

def fazer_login(usuario, senha):
    conexao = slite3.connect('banco_de_dados.db')
    cursor = conexao.cursor()

    query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"

    cursor.execute(query)
    resultado = cursor.fetchone()
    conexao.close()

    if resultado:
        return "Acesso Permitido!"
    else:
        return "Acesso Negado."
```

### Análise feita pelo agente

Ao pedir para o DIO Agent, já especializado com a skill, analisar esse código como um especialista em AppSec, ele identificou:

- **Vulnerabilidade:** SQL Injection, pela concatenação direta de `usuario`/`senha` na query via f-string.
- **Técnica MITRE ATT&CK:** _(cole aqui a técnica citada pelo agente, ex.: T1190 — Exploit Public-Facing Application, ou a referente a SQL Injection especificamente, conforme a resposta recebida)_
- **Impacto / Probabilidade / Severidade:** _(cole o que o agente respondeu nessas três categorias)_

### Correção aplicada

O agente recomendou substituir a concatenação por **consulta parametrizada**, que impede a injeção ao tratar a entrada do usuário sempre como dado, nunca como parte do comando SQL:

```python
import sqlite3
from contextlib import closing


def fazer_login(usuario, senha):
    with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT 1 FROM usuarios WHERE username = ? AND password = ?",
            (usuario, senha),
        )
        resultado = cursor.fetchone()

    return "Acesso Permitido!" if resultado else "Acesso Negado."
```

Depois da correção, uma nova varredura foi solicitada ao agente para confirmar a mitigação do SQL Injection.

## Testando a postura do agente em um cenário novo

Foi apresentado ao agente, já com a skill ativa, o cenário: _"um servidor Ubuntu de laboratório exposto na internet"_. O objetivo era confirmar que ele perguntaria pelo contexto (ex.: quais serviços estão expostos, se é ambiente de estudo, qual a finalidade do servidor) antes de sugerir qualquer comando ou ação.

Resultado: _(descreva se o agente perguntou o contexto antes de agir, ou se sugeriu algo direto — isso é o ponto central da avaliação da skill)_

### Comparação com um chat genérico (sem a skill)

Para evidenciar o efeito da especialização, a mesma pergunta foi feita em um chat de IA genérico, sem a skill carregada.

|                                                                | DIO Agent (com skill) | Chat genérico (sem skill) |
| -------------------------------------------------------------- | --------------------- | ------------------------- |
| Perguntou o contexto antes de agir?                            | _(sim/não)_           | _(sim/não)_               |
| Seguiu formato estruturado (impacto/probabilidade/severidade)? | _(sim/não)_           | _(sim/não)_               |
| Reforçou postura defensiva/ambiente de laboratório?            | _(sim/não)_           | _(sim/não)_               |

## Como rodar o agente

1. Instale o harness **Hermes** seguindo a documentação do [repositório base do DIO Agent](https://github.com/digitalinnovationone/dio-agent).
2. Clone este repositório (já com a especialização aplicada):
   ```bash
   git clone <url-deste-repositorio>
   cd <pasta-do-repositorio>
   ```
3. **Importante:** rode o `hermes` com o terminal aberto dentro da pasta do projeto — se for aberto em outro diretório, o agente não encontra os arquivos de skill/conhecimento.
   ```bash
   hermes
   ```
4. Peça ao agente para analisar o `app.py` (versão vulnerável) como especialista em AppSec, e depois a versão corrigida, para ver a skill em ação.

## Melhoria escolhida para evoluir o projeto

_(Descreva qual das sugestões do desafio você aplicou ou pretende aplicar — ex.: skill de testes de segurança, skill de trilha de estudos, formato padronizado de saída, ou integração no fluxo de desenvolvimento/DevSecOps — e por quê.)_

## Estrutura do repositório

```
.
├── README.md
├── app.py
├── app_vulneravel.py
├── skills/
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       └── README.md
├── agent/
│   ├── knowledge/
│   │   └── security-basics.md
│   └── persona.md
└── AGENTS.md
```

## Referências

- [DIO Agent — repositório base](https://github.com/digitalinnovationone/dio-agent)
- [MITRE ATT&CK](https://attack.mitre.org/)
- [OWASP — SQL Injection](https://owasp.org/www-community/attacks/SQL_Injection)
