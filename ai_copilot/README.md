# 🤖 AI Copilot — Dev Assistant

> Assistente inteligente de desenvolvimento de software com IA integrada via API Anthropic.

---

## 📋 Descrição

O **AI Copilot** é uma ferramenta de linha de comando que atua como um copiloto técnico no desenvolvimento de software. Usando a API da Anthropic (Claude), ele auxilia na criação de features, revisão de código, geração de testes, refatoração e muito mais — diretamente no terminal.

---

## 🚀 Instalação

```bash
# Clone ou copie o projeto
cd ai_copilot

# Instale as dependências
pip install -r requirements.txt

# Configure sua API key
export ANTHROPIC_API_KEY="sua-chave-aqui"
```

---

## ▶️ Como usar

```bash
python main.py
```

---

## 🛠️ Comandos disponíveis

| Comando | Descrição |
|---|---|
| `/help` | Exibe a lista de comandos |
| `/feature <desc>` | Gera uma nova feature completa |
| `/review <código>` | Revisão e sugestões de melhoria |
| `/test <código>` | Gera testes unitários com pytest |
| `/refactor <código>` | Refatora o código fornecido |
| `/explain <código>` | Explica o que o código faz |
| `/debug <erro>` | Analisa e sugere correção para erros |
| `/arch <descrição>` | Sugere arquitetura de sistema |
| `/history` | Lista sessões anteriores |
| `/clear` | Limpa o histórico da sessão atual |
| `/export` | Exporta conversa atual como Markdown |
| `/settings` | Exibe configurações atuais |
| `/quit` | Encerra o AI Copilot |

---

## 💬 Chat livre

Além dos comandos, você pode conversar livremente com o copilot:

```
❯ Como implementar um rate limiter em Python?
❯ Qual a diferença entre asyncio e threading?
❯ Explique o padrão Repository
```

---

## 📁 Estrutura do projeto

```
ai_copilot/
├── main.py               # Ponto de entrada
├── requirements.txt
├── README.md
├── config/
│   ├── __init__.py
│   └── settings.py       # Configurações e persistência
├── core/
│   ├── __init__.py
│   ├── cli.py            # Controlador principal da CLI
│   ├── client.py         # Wrapper da API Anthropic
│   └── session.py        # Gerenciamento de sessões e histórico
├── features/
│   ├── __init__.py
│   ├── templates.py      # Prompts especializados por feature
│   └── exporter.py       # Exportação de conversas
└── utils/
    ├── __init__.py
    └── renderer.py       # Interface visual com Rich
```

---

## ⚙️ Configurações

As configurações ficam em `~/.ai_copilot/settings.json`:

```json
{
  "model": "claude-sonnet-4-20250514",
  "max_tokens": 4096,
  "temperature": 0.7,
  "language": "pt",
  "auto_save_history": true,
  "show_token_usage": true,
  "theme": "dark"
}
```

---

## 📝 Exemplos de uso

### Gerar uma feature
```
❯ /feature sistema de autenticação JWT com refresh token em FastAPI
```

### Revisar código
```
❯ /review def calc(x,y): return x/y
```

### Gerar testes
```
❯ /test class UserService: def get_user(self, id: int) -> User: ...
```

### Debugar um erro
```
❯ /debug AttributeError: 'NoneType' object has no attribute 'split' na linha 42
```

---

## 🔒 Segurança

- A API key **nunca** é salva em disco — use variáveis de ambiente
- O histórico local não contém informações sensíveis além das suas mensagens

---

## 📄 Licença

MIT License — livre para uso e modificação.
