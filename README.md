# GuardAI

Agente especializado em cibersegurança defensiva e análise de vulnerabilidades construído sobre o repositório base `dio-agent`, sem re-treinamento de modelo.

## Objetivo e problema resolvido
Padronizar triagem de falhas, coleta de contexto antes de agir, classificação de risco (impacto, probabilidade e severidade) e validação de correções em laboratório.

## Especialização do DIO Agent
- **Skill (`skills/vulnerability-analysis/SKILL.md`):** roteiro defensivo com perguntas de contexto e formato padronizado de relatório.
- **Conhecimento (`agent/knowledge/security-basics.md`):** conceitos de segurança, tríade CIA, boas práticas e mitigação.
- **Persona (`agent/persona.md`):** postura defensiva, exigência de autorização e distinção entre laboratório e produção.
- **Índice (`AGENTS.md`):** registro da skill na tabela de habilidades.

## Execução no Hermes
1. Baixe o `dio-agent` via ZIP e extraia.
2. Abra a pasta no VS Code e abra o terminal integrado na raiz do projeto.
3. Siga o guia do Hermes no repositório base e rode o agente a partir da raiz.

## Laboratório e validação
- `app.py` contém exemplo local em SQLite (login vulnerável vs. consulta parametrizada para fins didáticos).
- Melhoria adicional: relatório padronizado com identificação, arquivo/trecho, evidências, impacto, probabilidade, severidade, justificativa, mitigação, validação e risco residual.

## Limitações e evidências
- Resultados dependem de execução local e prints reais (análise inicial, correção, nova análise, perguntas sobre servidor Ubuntu e publicação no GitHub).
