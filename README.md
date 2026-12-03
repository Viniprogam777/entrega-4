# entrega-4
# 🔐 Entrega 4 — Auditoria e Correção de Vulnerabilidades

## 📌 Sobre o projeto

Este projeto foi desenvolvido em Python com o objetivo de realizar uma auditoria básica de segurança em aplicações Python.

A ferramenta realiza verificações automatizadas para identificar possíveis vulnerabilidades no código-fonte, dependências desatualizadas ou vulneráveis e possíveis segredos expostos.

O projeto também demonstra o processo de correção dos problemas encontrados e a realização de novos testes para verificar se as correções foram aplicadas corretamente.

## 🎯 Objetivo

Desenvolver uma ferramenta simples de auditoria de segurança utilizando Python, com foco em:

- Identificação de vulnerabilidades no código.
- Análise de dependências.
- Identificação de possíveis senhas e chaves expostas.
- Correção de problemas de segurança.
- Execução de retestes.
- Geração de relatório técnico.

## 🛠️ Tecnologias utilizadas

- **Python:** linguagem utilizada no desenvolvimento do auditor.
- **Bandit:** ferramenta de análise estática de segurança para código Python.
- **pip-audit:** ferramenta para identificar vulnerabilidades conhecidas nas dependências Python.
- **Subprocess:** biblioteca utilizada para executar ferramentas externas.
- **Regex (re):** utilizada para procurar possíveis credenciais expostas.
- **AST:** utilizada na aplicação de teste para interpretar expressões matemáticas de forma controlada.

## 📂 Estrutura do projeto

```text
Entrega4/
│
├── auditor.py
│
├── aplicacao/
│   ├── app.py
│   └── requirements.txt
│
├── relatorio_auditoria.md
│
└── README.md
```

## ⚙️ Funcionalidades

1. Seleção da aplicação que será analisada.
2. Verificação de dependências com pip-audit.
3. Análise estática do código com Bandit.
4. Procura por possíveis senhas e chaves expostas.
5. Organização dos resultados da auditoria.
6. Geração automática de relatório em Markdown.

## 🔎 Vulnerabilidades trabalhadas

Durante o desenvolvimento, foram utilizados exemplos de problemas de segurança para demonstrar o processo de auditoria e correção.

### 1. Exposição de senhas

**Problema:** armazenamento de senhas diretamente no código-fonte.

**Correção:** utilização de variáveis de ambiente para obter credenciais, evitando deixá-las diretamente nos arquivos Python.

### 2. Uso inseguro de eval()

**Problema:** utilização da função `eval()` para interpretar entradas fornecidas pelo usuário, permitindo a execução de código arbitrário.

**Correção:** substituição por uma implementação baseada em AST, permitindo somente operações matemáticas previamente autorizadas.

### 3. Dependências vulneráveis

**Problema:** utilização de versões de bibliotecas que podem apresentar vulnerabilidades conhecidas.

**Correção:** identificação das dependências vulneráveis com pip-audit e atualização para versões corrigidas compatíveis.

## 🚀 Como executar o projeto

### 1. Clonar o repositório

```bash
git clone URL_DO_SEU_REPOSITORIO
```

### 2. Entrar na pasta

```bash
cd Entrega4
```

### 3. Criar ambiente virtual

```bash
python -m venv .venv
```

### 4. Ativar o ambiente virtual

No Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Instalar as ferramentas

```bash
python -m pip install pip-audit bandit
```

### 6. Executar o auditor

```bash
python auditor.py
```

Quando o programa solicitar o caminho da aplicação, informe:

```text
aplicacao
```

O programa realizará as verificações e gerará o relatório de auditoria.

## 📊 Processo de auditoria

O desenvolvimento foi organizado em três etapas:

**1. Antes das correções**

Identificação de possíveis problemas de segurança no código e nas dependências.

**2. Aplicação das correções**

Modificação dos trechos vulneráveis e atualização das dependências identificadas.

**3. Depois das correções**

Execução de novas verificações para comparar os resultados e comprovar as melhorias realizadas.

## 📄 Relatório técnico

O arquivo `relatorio_auditoria.md` registra:

- Data da auditoria.
- Aplicação analisada.
- Resultado da análise de dependências.
- Resultado da análise estática.
- Possíveis segredos encontrados.
- Plano de correção e reteste.

## 📚 Referências de segurança

O projeto utiliza como referências para a análise e documentação:

- OWASP Top 10 — riscos de segurança em aplicações.
- ISO/IEC 27002 — controles e boas práticas de segurança da informação.
- NIST Cybersecurity Framework — estrutura de identificação, proteção, detecção, resposta e recuperação.

O enquadramento dos achados nessas referências deve considerar o contexto de cada vulnerabilidade identificada.

## ⚠️ Observações

Este projeto possui finalidade acadêmica e educacional.

As verificações automatizadas não substituem uma auditoria completa realizada por profissionais de segurança.

Os resultados devem ser analisados e validados antes de considerar uma aplicação segura.

## 👨‍💻 Autor

Projeto acadêmico desenvolvido para estudo de Python, auditoria de aplicações e segurança da informação.

**Entrega 4 — Auditoria e Correção de Vulnerabilidades.**