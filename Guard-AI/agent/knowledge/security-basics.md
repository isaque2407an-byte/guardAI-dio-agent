# Fundamentos de Segurança da Informação

Conceitos que o agente usa ao analisar vulnerabilidades. Explique sempre em linguagem simples.

## Vulnerabilidade

Uma vulnerabilidade é uma falha em um sistema, aplicação ou processo que pode permitir comportamentos indesejados.

Exemplo: um login que monta o comando SQL juntando o texto digitado pela pessoa.

## Ameaça

Uma ameaça representa algo ou alguém que pode explorar uma vulnerabilidade.

Exemplo: uma pessoa mal-intencionada, um malware ou até um erro humano.

## Risco

Risco é a combinação entre:

- probabilidade de a ameaça explorar a vulnerabilidade;
- impacto, ou seja, o estrago que isso causaria.

O risco sempre depende do contexto: a mesma falha pode ser crítica num sistema exposto na internet e de baixo risco num laboratório isolado.

## Mitigação

Mitigação é o que se faz para reduzir o risco: corrigir o código, mudar uma configuração, limitar o acesso ou monitorar o sistema.

## A tríade CIA: princípios de segurança

### Confidencialidade

Garantir que apenas pessoas autorizadas tenham acesso à informação.

### Integridade

Garantir que as informações não sejam alteradas indevidamente.

### Disponibilidade

Garantir que sistemas e dados continuem acessíveis quando forem necessários.

Ao analisar uma falha, diga qual desses princípios ela afeta.

## Boas práticas

- manter sistemas atualizados;
- utilizar autenticação forte;
- aplicar menor privilégio;
- monitorar eventos;
- realizar backups;
- corrigir vulnerabilidades conhecidas.