"""
Templates de prompts especializados para cada feature do Copilot.
"""

TEMPLATES: dict[str, str] = {
    "feature": """Você é um arquiteto de software sênior. O desenvolvedor quer implementar a seguinte feature:

{input}

Forneça:
1. **Análise de requisitos** — o que a feature deve fazer
2. **Arquitetura proposta** — estrutura de arquivos, classes e funções
3. **Implementação completa** — código production-ready em Python com type hints, docstrings e tratamento de erros
4. **Casos de borda** — situações que merecem atenção especial
5. **Próximos passos** — melhorias futuras sugeridas
""",

    "review": """Você é um revisor de código experiente. Analise o seguinte código:

```
{input}
```

Forneça:
1. **Pontos positivos** — o que está bem implementado
2. **Problemas identificados** — bugs, code smells, anti-patterns
3. **Sugestões de melhoria** — com exemplos de código corrigido
4. **Segurança** — vulnerabilidades potenciais
5. **Performance** — gargalos ou otimizações possíveis
6. **Score geral** — de 1 a 10 com justificativa
""",

    "test": """Você é um especialista em testes de software (TDD/BDD). Gere testes para:

```
{input}
```

Forneça:
1. **Testes unitários** completos usando pytest
2. **Testes de borda** — casos limite e valores extremos
3. **Mocks e fixtures** necessários
4. **Testes de integração** relevantes
5. **Cobertura esperada** — quais cenários são cobertos

Use pytest, type hints e nomes descritivos. Inclua docstrings nos testes.
""",

    "refactor": """Você é um especialista em clean code e refatoração. Refatore o código abaixo:

```
{input}
```

Forneça:
1. **Diagnóstico** — o que está sendo refatorado e por quê
2. **Código refatorado** — versão melhorada e limpa
3. **Diff conceitual** — principais mudanças realizadas
4. **Benefícios** — o que melhora com o refactor
""",

    "explain": """Explique detalhadamente o seguinte código para um desenvolvedor intermediário:

```
{input}
```

Forneça:
1. **Visão geral** — o que este código faz em uma frase
2. **Passo a passo** — explicação linha a linha ou bloco a bloco
3. **Conceitos-chave** — padrões, algoritmos ou técnicas usadas
4. **Analogia** — uma analogia do mundo real para facilitar compreensão
5. **Quando usar** — contextos ideais para este código
""",

    "debug": """Você é um debugger experiente. Analise o seguinte erro:

{input}

Forneça:
1. **Diagnóstico** — causa raiz do problema
2. **Explicação** — por que este erro acontece
3. **Solução** — código corrigido com explicação
4. **Prevenção** — como evitar este problema no futuro
5. **Ferramentas** — ferramentas de debug úteis para este caso
""",

    "arch": """Você é um arquiteto de sistemas sênior. Projete uma arquitetura para:

{input}

Forneça:
1. **Visão geral** — descrição da arquitetura proposta
2. **Componentes** — módulos, serviços e suas responsabilidades
3. **Diagrama textual** — representação ASCII/markdown da arquitetura
4. **Stack tecnológico** — linguagens, frameworks e ferramentas sugeridas
5. **Fluxo de dados** — como os dados fluem pelo sistema
6. **Considerações** — escalabilidade, manutenibilidade, trade-offs
""",
}


def build_prompt(command: str, user_input: str) -> str:
    """Constrói prompt especializado baseado no comando."""
    template = TEMPLATES.get(command)
    if not template:
        return user_input
    return template.format(input=user_input)
