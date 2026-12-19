# 🛡️ GuardAI: DIO Agent especialista em AppSec

Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para o desafio **GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades**, da DIO.

Nenhum modelo foi treinado. O agente aprende pelo que está escrito nos arquivos: uma skill, um arquivo de conhecimento e um trecho de persona voltados para segurança.

---

## 1. A especialização e por quê

Transformei o DIO Agent num **mentor de cibersegurança com foco defensivo**. Em vez de responder direto ("isso é perigoso, faça X"), ele:

1. **entende o contexto** (o que o sistema faz, onde roda, que dados guarda);
2. explica o conceito da falha;
3. **avalia impacto, probabilidade e severidade**;
4. mostra como profissionais investigam e cita a técnica do MITRE ATT&CK, quando tem certeza;
5. orienta as medidas defensivas e conduz o estudante à correção;
6. valida a correção com uma nova análise.

**Por que essa especialização:** segurança depende de contexto. A mesma falha pode ser crítica num servidor exposto na internet e irrelevante num laboratório isolado. Ensinar o agente a *perguntar antes de agir* evita respostas genéricas e comandos sugeridos às cegas. E, como o DIO Agent é um mentor, a ideia é formar pessoas que pensam como analistas de segurança, não só entregar respostas.

---

## 2. Arquivos criados ou alterados

| Arquivo | Situação | O que é |
|---------|----------|---------|
| `skills/vulnerability-analysis/SKILL.md` | criado | O roteiro que o agente segue: cenário, conceito, risco (impacto, probabilidade e severidade), investigação, medidas defensivas e validação. Tem regras defensivas ("nunca incentive ataques contra sistemas reais", "não trate uma hipótese como certeza") |
| `skills/vulnerability-analysis/README.md` | criado | Explica a skill para pessoas |
| `agent/knowledge/security-basics.md` | criado | Vulnerabilidade, ameaça, risco, a tríade CIA (confidencialidade, integridade e disponibilidade) e boas práticas |
| `agent/persona.md` | alterado | Nova seção "Especialização em Segurança" |
| `AGENTS.md` | alterado | Linha da skill na tabela de skills e o `security-basics.md` na base de conhecimento |
| `agent/app.py` | criado | Login de laboratório usado nos testes, onde o curso pediu para criá-lo (aqui já na versão corrigida) |
| `evidencias/` | criado | Prints dos testes |

A linha que registra a skill no `AGENTS.md` é esta:

```markdown
| Análise de vulnerabilidades | quer analisar uma vulnerabilidade, avaliar o risco de um código, servidor ou configuração, ou pergunta como proteger algo de laboratório | `skills/vulnerability-analysis/SKILL.md` |
```

---

## 3. Como rodar o agente

1. Instale o **Hermes** pela documentação oficial, indicada no README do [DIO Agent](https://github.com/digitalinnovationone/dio-agent).
2. Baixe este repositório (`git clone` ou Download ZIP).
3. Abra um terminal **na pasta do projeto**, a que tem `AGENTS.md`, `agent/` e `skills/` diretamente. Aberto em outro lugar, o Hermes não encontra os arquivos.
4. Rode:

   ```
   hermes
   ```

5. Converse normalmente. Exemplos:
   - "Analisa o `agent/app.py`. O código é meu, de laboratório. Ele tem alguma falha de segurança?"
   - "Tenho um servidor Ubuntu de laboratório, meu, exposto na internet. Por onde começo a avaliar o risco dele?"

---

## 4. Passo a passo com evidências

Todos os testes usam apenas **código e servidores meus, de laboratório**.

### 4.1 Código vulnerável

Criei um `app.py` com um login que monta o SQL juntando o que a pessoa digita, ou seja, vulnerável a **SQL Injection** (CWE-89):

```python
query = f"SELECT * FROM usuarios WHERE username ='{usuario}' AND password = '{senha}' "
cursor.execute(query)
```

![Código vulnerável](evidencias/01-codigo-vulneravel.png)

### 4.2 Análise e correção

Pedi ao agente, como especialista em AppSec, que encontrasse a falha, explicasse como um atacante poderia explorá-la, citasse a técnica do MITRE ATT&CK correspondente e reescrevesse o código de forma segura. Essa etapa foi feita com o DIO Agent **antes** de eu criar a skill.

![Prompt da análise](evidencias/02-prompt-analise.png)

O código corrigido usa **consulta parametrizada**: o dado digitado é enviado separado do comando SQL, então nunca é interpretado como parte dele.

```python
import sqlite3


def fazer_login(usuario, senha):
    conexao = sqlite3.connect("banco_de_dados.db")
    try:
        cursor = conexao.cursor()
        cursor.execute(
            """
            SELECT 1
            FROM usuarios
            WHERE username = ? AND password = ?
            LIMIT 1
            """,
            (usuario, senha),
        )
        resultado = cursor.fetchone()
    finally:
        conexao.close()

    if resultado:
        return "Acesso Permitido!"
    return "Acesso Negado."
```

![Código corrigido](evidencias/03-codigo-corrigido.png)

### 4.3 Validação

Pedi uma nova varredura para confirmar que o SQL Injection foi mitigado.

![Pedido de validação](evidencias/04-validacao-pedido.png)

O agente confirmou que usuário e senha agora vão como parâmetros e que isso mitiga a injeção de SQL nessa consulta. Ele também verificou os testes, incluindo um com entrada maliciosa, e a compilação não reportou erros. Ele foi cuidadoso ao dizer que isso vale só para essa função e não para o resto da aplicação, e lembrou que a forma de guardar senhas continua sendo uma questão em aberto.

![Resposta da validação](evidencias/05-validacao-resposta.png)

### 4.4 Ensinando o agente

Criei a skill, o arquivo de conhecimento e a seção de persona (veja a tabela da seção 2) e registrei a skill no `AGENTS.md`, para o agente saber quando usá-la:

![AGENTS.md com a skill e o conhecimento](evidencias/06-agents-md-skill-e-conhecimento.png)

*(Na imagem, o gatilho da linha ainda é a versão inicial. Depois eu o ampliei, como explico na seção 5.)*

### 4.5 Conversando com o agente: servidor Ubuntu de laboratório

Descrevi um cenário de infraestrutura:

![Cenário do servidor](evidencias/07-cenario-servidor-pergunta.png)

O agente **perguntou o contexto antes de sugerir qualquer coisa**:

![Pergunta de contexto](evidencias/08-agente-pergunta-contexto.png)

Respondi com o contexto:

![Resposta do estudante](evidencias/09-resposta-do-estudante.png)

E ele entregou a análise de risco no formato fixo (impacto, probabilidade e severidade), marcando a incerteza ("média, provisória") em vez de tratar hipótese como certeza, seguida das medidas defensivas, nesta ordem de prioridade:

![Análise de risco, parte 1](evidencias/10-analise-risco-parte-1.png)

![Análise de risco, parte 2](evidencias/11-analise-risco-parte-2.png)

### 4.6 Comparação: sem a skill e com a skill

Para comparar, fiz a mesma pergunta ao agente **sem** os arquivos do projeto:

![Resposta sem a skill](evidencias/12-sem-skill-resposta-generica.png)

| | Sem a skill | Com a skill (GuardAI) |
|---|---|---|
| Primeira resposta | Plano e comandos | Pergunta sobre o contexto |
| Avaliação de risco | Não aparece | Impacto, probabilidade e severidade, no mesmo formato |
| Incerteza | Não é explicitada | Marcada ("provisória", "pode ser alta") |
| Fecha com | Orientação geral | Uma pergunta para continuar a análise |

---

## 5. A melhoria escolhida

**Análise sempre no mesmo formato:** toda avaliação sai com **impacto, probabilidade e severidade**, para que casos diferentes possam ser comparados. O formato está descrito no passo "Analise o risco" da skill.

Também **ampliei o gatilho** da skill no `AGENTS.md`. A versão inicial falava só em vulnerabilidades e código inseguro, e eu queria que um cenário de infraestrutura (um servidor, uma configuração) também a acionasse.

---

## 6. O que aprendi

- **O `hermes` precisa ser aberto na pasta certa**, a que contém o `AGENTS.md`. Aberto na pasta de fora (o projeto tinha uma pasta dentro da outra), ele nem leu os arquivos do projeto.
- **A skill do projeto não é uma skill nativa do Hermes.** O agente a usa por indicação do `AGENTS.md`. O Hermes tem as próprias skills internas, então perguntar "quais skills você tem?" devolve a lista dele, não a do projeto.
- **O gatilho na tabela importa.** Uma linha pensada só para código não acionou a skill num cenário de servidor.
- **Limitações:** o agente é um guia orientativo e pode errar, então IDs do MITRE ATT&CK e CVEs devem ser conferidos nas fontes oficiais. Nem toda falha foi tratada: por exemplo, as senhas do `app.py` continuam sendo comparadas em texto puro, sem hash.

---

## ⚠️ Aviso

Este projeto é educacional e defensivo. Pratique apenas em código e servidores **seus ou de laboratório**. Testar sistemas de terceiros sem autorização é crime.

---

README original do DIO Agent: <https://github.com/digitalinnovationone/dio-agent>
