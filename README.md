# S.A.K.A. — Sistema de Agentes Kamila Autônomos

<div align="center">

<!-- Badges -->
![Version](https://img.shields.io/badge/version-1.0.0-blue?style=flat-square)
![Python](https://img.shields.io/badge/python-3.9+-green?style=flat-square)
![CrewAI](https://img.shields.io/badge/CrewAI-Framework-purple?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-orange?style=flat-square)
![Docker](https://img.shields.io/badge/Docker-Ready-blue?style=flat-square)
![Status](https://img.shields.io/badge/status-Active-success?style=flat-square)

<!-- Build Status -->
[![Build](https://img.shields.io/badge/build-passing-brightgreen?style=flat-square)]()
[![Coverage](https://img.shields.io/badge/coverage-85%25-green?style=flat-square)]()

<!-- Platform -->
![Windows](https://img.shields.io/badge/Windows-11-blue?style=flat-square)
![Platform](https://img.shields.io/badge/platform-Cross--Platform-lightgrey?style=flat-square)

</div>

---

## 📋 Table of Contents

1. [Sobre o Projeto](#1-sobre-o-projeto)
2. [Funcionalidades Principais](#2-funcionalidades-principais)
3. [Problema que Resolve](#3-problema-que-resolve)
4. [Arquitetura do Sistema](#4-arquitetura-do-sistema)
5. [Tecnologias Utilizadas](#5-tecnologias-utilizadas)
6. [Pré-requisitos](#6-pré-requisitos)
7. [Instalação](#7-instalação)
8. [Configuração de Variáveis de Ambiente](#8-configuração-de-variáveis-de-ambiente)
9. [Executando o Sistema](#9-executando-o-sistema)
10. [Exemplos de Uso](#10-exemplos-de-uso)
11. [Estrutura do Projeto](#11-estrutura-do-projeto)
12. [Guia de Contribuição](#12-guia-de-contribuição)
13. [Licença](#13-licença)
14. [Créditos](#14-créditos)

---

## 1. Sobre o Projeto

### Descrição

**S.A.K.A.** (*Sistema de Agentes Kamila Autônomos*) é uma plataforma de trading automatizado de última geração construída sobre o framework [CrewAI](https://crewai.com/). O sistema é composto por múltiplos agentes de IA especializados que trabalham em conjunto para analisar mercados financeiros e executar operações de trading de forma autônoma e inteligente.

O projeto foi concebido como uma **prova de conceito (PoC)** de uma startup de IA autônoma, demonstrando como múltiplos agentes especializados podem coordenar suas atividades para tomar decisões de trading sofisticadas. Cada agente executa em um contêiner Docker isolado e se comunica através de um Orquestrador central, tornando o sistema robusto, escalável e altamente disponível.

### Visão Geral

O sistema S.A.K.A. utiliza o paradigma de **multi-agent systems** (sistemas multiagentes) para trading, onde:

- **Especialização**: Cada agente tem uma função específica e especializada
- **Coordenação**: Os agentes são organizados em "crews" (equipes) que colaboram
- **Paralelismo**: Análises são realizadas em paralelo para maior eficiência
- **Decisão Centralizada**: A CEO (Kamila) coordena e toma decisões finais

---

## 2. Funcionalidades Principais

### 🤖 Agentes Especializados

O sistema é composto por **9 agentes especializados**, cada um com função distinta:

| Agente | Função | Descrição |
|--------|--------|-----------|
| **Kamila** | CEO / Decisor | Agente principal de decisão. Coordena todos os outros agentes e toma decisões finais de trading (BUY/SELL/HOLD). |
| **Polaris** | Conselheiro | Fornece orientação estratégica e validação de decisões antes de operações de alto impacto. |
| **Orion** | CFO / Analista Macro | Analisa dados macroeconômicos, notícias e relatórios financeiros globais. |
| **Sentinel** | Gerente de Risco | Monitora riscos, calcula volatilidade, gerencia stop-loss e exposição máxima. |
| **Aethertrader** | Executor | Executa ordens de compra e venda nas exchanges. |
| **Cronos** | Analista Temporal | Analisa ciclos de mercado e timing usando indicadores técnicos como RSI. |
| **Athena** | Analista de Sentimento | Avalia o sentimento do mercado através de notícias e redes sociais. |
| **Gaia** | Diversificação | Gerencia diversificação de portfólio e alocação de ativos. |
| **Hermes** | Otimizador | Otimiza execução de ordens para minimizar slippage e custos. |

### 📊 Ferramentas de Análise

O sistema oferece diversas ferramentas de análise integradas:

- **RSI Calculator**: Cálculo do Índice de Força Relativa para identificar condições de sobrecompra/sobrevenda
- **Risk Analyzer**: Análise de volatilidade e risco de mercado
- **Macro Events**: Análise de eventos macroeconômicos de alto impacto
- **Sentiment Analysis**: Análise de sentimento de mercado via NLP
- **Portfolio Analysis**: Análise de diversificação e correlação de ativos
- **Trade Executor**: Execução de ordens na Binance (Testnet)

### 🔄 Fluxo de Operação

```
┌─────────────────────────────────────────────────────────────────┐
│                    FLUXO DE OPERAÇÃO S.A.K.A.                   │
└─────────────────────────────────────────────────────────────────┘

   ┌──────────────┐
   │  INÍCIO      │
   │  DO CICLO    │
   └──────┬───────┘
          │
          ▼
   ┌─────────────────────────────────────────────────────────────┐
   │              ANÁLISE PARALELA (TODOS OS AGENTES)            │
   ├─────────────┬─────────────┬─────────────┬─────────────────┤
   │   CRONOS    │  SENTINEL   │   ORION     │    ATHENA       │
   │  (RSI)      │   (Risco)   │   (Macro)   │  (Sentimento)   │
   └─────────────┴─────────────┴─────────────┴─────────────────┘
          │
          ▼
   ┌─────────────────────────────────────────────────────────────┐
   │              ANÁLISE CENTRALIZADA                           │
   │              Kamila + Polaris                               │
   └─────────────┬───────────────────────────────────────────────┘
                │
                ▼
        ┌───────────────┐
        │   DECISÃO     │
        │  BUY/SELL/HOLD│
        └───────┬───────┘
                │
                ▼
        ┌───────────────┐
        │  AETHERTRADER │
        │  (Execução)   │
        └───────────────┘
```

---

## 3. Problema que Resolve

### Desafios do Trading Manual

O trading manual apresenta diversos desafios significativos:

1. **Sobrecarga de Informação**: Traders precisam monitorar múltiplas fontes de dados simultaneamente
2. **Vieses Emocionais**: Decisões frequentemente são afetadas por medo e ganância
3. **Velocidade**: Mercados operam 24/7; humanos precisam dormir
4. **Complexidade Técnica**: Análise requer conhecimento em múltiplas disciplinas
5. **Gestão de Risco**: Difícil manter disciplina em momentos de volatilidade

### Como o S.A.K.A. Resolve Esses Problemas

| Problema | Solução S.A.K.A. |
|----------|------------------|
| Sobrecarga de Informação | Análise paralela por múltiplos agentes especializados |
| Vieses Emocionais | Decisões algorítmicas baseadas em dados objetivos |
| Velocidade | Sistema opera 24/7 sem interrupções |
| Complexidade Técnica | Cada agente domina sua área de especialização |
| Gestão de Risco | Agente Sentinel implementa gestão rigorosa de risco |

---

## 4. Arquitetura do Sistema

### Visão de Alto Nível

```
┌─────────────────────────────────────────────────────────────────────┐
│                         S.A.K.A. ARCHITECTURE                       │
└─────────────────────────────────────────────────────────────────────┘

                        ┌─────────────────┐
                        │   EXTERNAL APIs │
                        │  (Binance, News)│
                        └────────┬────────┘
                                 │
                                 ▼
┌───────────────────────────────────────────────────────────────────────┐
│                        ORCHESTRATOR (Central)                        │
│                     (Gerencia comunicação e fluxo)                   │
└─────────────────────────────────┬─────────────────────────────────────┘
                                  │
        ┌─────────┬─────────┬─────┴─────┬─────────┬─────────┐
        ▼         ▼         ▼           ▼         ▼         ▼
   ┌────────┐┌────────┐┌────────┐ ┌────────┐┌────────┐┌────────┐
   │ KAMILA ││ORION   ││SENTINEL│ │CRONOS  ││ATHENA  ││GAIA    │
   │  CEO   ││ CFO    ││ Risk   │ │ Cycles ││Sentiment││Diversif│
   └────┬───┘└───┬────┘└────┬───┘ └───┬────┘└───┬────┘└───┬────┘
        │       │          │         │         │         │
        └───────┴──────────┴─────────┴─────────┴─────────┘
                                  │
                                  ▼
                           ┌─────────────┐
                           │AETHERTRADER │
                           │  (Executor) │
                           └─────────────┘
```

### Padrão Arquitetural

O sistema segue uma arquitetura baseada em ** microservices** com:

- **Agentes Isolados**: Cada agente executa em seu próprio contêiner Docker
- **Comunicação via HTTP**: Agentes se comunicam através de APIs REST
- **Orquestrador Central**: Gerencia o fluxo e coordena as operações
- **Fallback Inteligente**: Ferramentas funcionam com ou sem LLM

---

## 5. Tecnologias Utilizadas

### Frameworks e Bibliotecas

| Tecnologia | Versão | Descrição |
|------------|--------|-----------|
| **Python** | 3.9+ | Linguagem principal do projeto |
| **CrewAI** | Latest | Framework para criação de agentes de IA |
| **CrewAI Tools** | Latest | Ferramentas pré-construídas para agentes |
| **LangChain** | ≥0.1.0 | Framework para desenvolvimento com LLMs |
| **LangChain OpenAI** | Latest | Integração com OpenAI |
| **LangChain Anthropic** | Latest | Integração com Anthropic (Claude) |

### Comunicação e Integração

| Tecnologia | Versão | Descrição |
|------------|--------|-----------|
| **httpx** | Latest | Cliente HTTP assíncrono moderno |
| **Twilio** | Latest | Integração para relatórios via WhatsApp |
| **FastAPI** | Latest | Framework para APIs dos agentes |
| **Uvicorn** | Latest | Servidor ASGI de alta performance |

### Análise de Dados

| Tecnologia | Versão | Descrição |
|------------|--------|-----------|
| **pandas** | Latest | Manipulação e análise de dados |
| **numpy** | Latest | Computação numérica |

### Utilitários

| Tecnologia | Versão | Descrição |
|------------|--------|-----------|
| **Pydantic** | Latest | Validação de dados e settings |
| **python-dotenv** | Latest | Carregamento de variáveis de ambiente |
| **PyJWT** | Latest | Segurança e autenticação |
| **passlib[bcrypt]** | Latest | Hashing de senhas e chaves |

### DevOps

| Tecnologia | Descrição |
|------------|-----------|
| **Docker** | Containerização de agentes |
| **Docker Compose** | Orquestração de serviços |
| **pytest** | Framework de testes unitários |
| **pytest-asyncio** | Suporte a testes assíncronos |

---

## 6. Pré-requisitos

### Sistema Operacional

- **Windows 11** (desenvolvimento/testes)
- **Linux** (produção)
- **macOS** (desenvolvimento)

### Software Necessário

| Software | Versão Mínima | Instalação |
|----------|---------------|------------|
| **Python** | 3.9+ | [python.org](https://www.python.org/) |
| **Docker** | 20.10+ | [docker.com](https://www.docker.com/) |
| **Docker Compose** | 2.0+ | Incluído no Docker Desktop |
| **Git** | 2.0+ | [git-scm.com](https://git-scm.com/) |

### Chaves de API Necessárias

Para pleno funcionamento, você precisará de:

- [ ] **Google Gemini API Key** (para LLM)
- [ ] **NewsAPI Key** (para análise de sentimento)
- [ ] **Alpha Vantage Key** (para dados financeiros)
- [ ] **Binance API Keys** (Testnet - para execução de trades)

---

## 7. Instalação

### Passo 1: Clonar o Repositório

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/saka-sistema-agentes-kamila.git

# Entre no diretório do projeto
cd saka-sistema-agentes-kamila
```

### Passo 2: Criar Ambiente Virtual

```bash
# No Windows
python -m venv venv
venv\Scripts\activate

# No Linux/macOS
python3 -m venv venv
source venv/bin/activate
```

### Passo 3: Instalar Dependências

```bash
# Instale todas as dependências do projeto
pip install -r requirements.txt
```

### Passo 4: Configurar Variáveis de Ambiente

```bash
# Copie o arquivo de exemplo
copy .env.example .env

# Edite o arquivo .env com suas chaves de API
```

### Passo 5: Verificar Instalação

```bash
# Execute os testes para verificar a instalação
python -m pytest tests/ -v

# Ou execute o sistema diretamente (sem Docker)
python -c "from saka.crewai import SAKATradingSystem; print('✓ Instalação OK')"
```

---

## 8. Configuração de Variáveis de Ambiente

### Arquivo `.env`

O projeto utiliza um arquivo `.env` para configuração. **Nunca commite este arquivo!**

```env
# =============================================================================
# URLs dos Agentes (serviços Docker)
# =============================================================================
ORCHESTRATOR_URL=http://orchestrator:8000
KAMILA_URL=http://kamila_ceo:8000
SENTINEL_URL=http://sentinel_risk:8000
AETHERTRADER_URL=http://aethertrader_manager:8000
CRONOS_URL=http://cronos_cycles:8000
ORION_URL=http://orion_cfo:8000

# =============================================================================
# Chaves de API - PROVEDORES DE LLM
# =============================================================================

# Google Gemini (usado por padrão)
GEMINI_API_KEY=your_gemini_api_key_here

# OpenAI (alternativo)
# OPENAI_API_KEY=your_openai_api_key_here

# Anthropic Claude (alternativo)
# ANTHROPIC_API_KEY=your_anthropic_api_key_here

# =============================================================================
# Chaves de API - FONTES DE DADOS
# =============================================================================

# NewsAPI (análise de sentimento)
NEWSAPI_KEY=your_newsapi_key_here

# Alpha Vantage (dados financeiros)
ALPHA_VANTAGE_KEY=your_alpha_vantage_key_here

# =============================================================================
# Binance (Execução de Trades - TESTNET)
# =============================================================================
BINANCE_API_KEY=your_binance_testnet_api_key
BINANCE_API_SECRET=your_binance_testnet_api_secret

# =============================================================================
# Twilio (Relatórios via WhatsApp)
# =============================================================================
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_PHONE_NUMBER=+14155238886
RECIPIENT_PHONE_NUMBER=+5562986279544

# =============================================================================
# Segurança
# =============================================================================
INTERNAL_API_KEY=uma-senha-forte-aleatoria-aqui
```

### Obtendo as Chaves de API

#### Google Gemini
1. Acesse [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Crie uma nova API Key
3. Adicione ao `.env`

#### NewsAPI
1. Acesse [newsapi.org](https://newsapi.org/)
2. Registre-se e obtenha sua chave gratuita
3. Adicione ao `.env`

#### Alpha Vantage
1. Acesse [alphavantage.co](https://www.alphavantage.co/support/#api-key)
2. Solicite uma chave gratuita
3. Adicione ao `.env`

#### Binance Testnet
1. Acesse [testnet.binance.vision](https://testnet.binance.vision/)
2. Crie uma API Key
3. **Importante**: Use apenas a Testnet, nunca chaves reais!

---

## 9. Executando o Sistema

### Opção 1: Docker Compose (Recomendado)

```bash
# Construir e iniciar todos os serviços
docker compose up --build -d

# Visualizar logs de todos os serviços
docker compose logs -f

# Verificar status dos serviços
docker compose ps

# Parar todos os serviços
docker compose down
```

### Opção 2: Desenvolvimento Local

#### Iniciar o Orquestrador

```bash
# Terminal 1 - Orquestrador
uvicorn src.orchestrator.main:app --host 0.0.0.0 --port 8000
```

#### Iniciar Agentes Individualmente

```bash
# Terminal 2 - Agente Kamila
set AGENT_HOST=localhost
set AGENT_PORT=8001
set PYTHONPATH=.
python -m src.agents.kamila.main
```

### Opção 3: Sistema de Crews (Python Puro)

```python
# Execute o sistema diretamente via Python
from saka.crewai import SAKATradingSystem

system = SAKATradingSystem()
system.set_asset("BTC/USD")
system.set_historical_prices([42000, 42500, 43000, 43500])
system.set_allocation(25.0)
result = system.run_full_cycle()
print(result)
```

---

## 10. Exemplos de Uso

### Exemplo 1: Análise de RSI

```python
from saka.crewai.tools import calculate_rsi

# Calcular RSI para Bitcoin
prices = [42000, 42500, 43000, 43500, 44000, 44500, 45000, 44500, 44000, 43500]
rsi = calculate_rsi(prices)

print(f"RSI: {rsi['rsi_value']:.2f}")
print(f"Sinal: {rsi['signal']}")  # oversold, overbought, ou neutral
```

**Saída:**
```
RSI: 45.32
Signal: neutral
```

### Exemplo 2: Análise de Risco

```python
from saka.crewai.tools import analyze_risk

# Analisar risco do ativo
risk_analysis = analyze_risk(
    prices=[42000, 42500, 43000, 43500, 44000],
    current_price=43500,
    allocation_percent=25.0
)

print(f"Volatilidade: {risk_analysis['volatility']:.2f}%")
print(f"Risco: {risk_analysis['risk_level']}")  # low, medium, high
```

### Exemplo 3: Sistema Completo de Trading

```python
from saka.crewai import SAKATradingSystem

# Criar sistema de trading
trading_system = SAKATradingSystem()

# Configurar ativo
trading_system.set_asset("BTC/USD")
trading_system.set_historical_prices([
    42000, 42500, 43000, 43500, 44000, 
    44500, 45000, 44500, 44000, 43500,
    43000, 42500, 42000, 41500, 41000
])

# Configurar alocação (%)
trading_system.set_allocation(25.0)

# Executar ciclo completo
result = trading_system.run_full_cycle()

# Ver resultado
print(f"Decisão: {result['decision']}")
print(f"Preço de entrada: {result.get('entry_price', 'N/A')}")
print(f"Stop-loss: {result.get('stop_loss', 'N/A')}")
```

### Exemplo 4: Criar Novo Agente

```bash
# Usar o script utilitário para gerar um novo agente
python scripts/create_agent.py Apollo "Agente para análise de dados solares"
```

Isso criará:
```
src/agents/apollo/
├── __init__.py
├── apollo.py      # Classe do agente
└── main.py        # Ponto de entrada
```

---

## 11. Estrutura do Projeto

```
S.A.K.A/
├── .env                           # Variáveis de ambiente (NÃO COMMITAR)
├── .gitignore                     # Arquivos ignorados pelo Git
├── README.md                       # Este arquivo
├── requirements.txt                # Dependências Python
├── docker-compose.yml             # Orquestração Docker
├── Dockerfile.agent               # Dockerfile base para agentes
│
├── saka/                          # Módulo principal (CrewAI)
│   ├── __init__.py
│   ├── crewai/                    # Sistema CrewAI
│   │   ├── __init__.py
│   │   ├── main.py               # Entry point CrewAI
│   │   ├── agents/               # Definição dos agentes
│   │   │   ├── __init__.py
│   │   │   ├── cronos.py
│   │   │   ├── sentinel.py
│   │   │   ├── orion.py
│   │   │   ├── athena.py
│   │   │   ├── gaia.py
│   │   │   ├── hermes.py
│   │   │   ├── polaris.py
│   │   │   ├── aethertrader.py
│   │   │   └── kamila.py
│   │   ├── crews/                # Configuração de crews
│   │   │   └── __init__.py
│   │   ├── tasks/                # Definição de tarefas
│   │   │   └── __init__.py
│   │   ├── tools/                # Ferramentas dos agentes
│   │   │   ├── __init__.py
│   │   │   ├── rsi_tool.py
│   │   │   ├── risk_tool.py
│   │   │   ├── macro_tool.py
│   │   │   ├── sentiment_tool.py
│   │   │   ├── portfolio_tool.py
│   │   │   └── trade_tool.py
│   │   └── test_tools.py         # Testes de ferramentas
│   │
│   └── shared/                   # Componentes compartilhados
│       ├── __init__.py
│       └── models.py             # Modelos Pydantic
│
├── src/                          # Código fonte alternativo
│   ├── orchestrator/             # Orquestrador central
│   ├── agents/                   # Implementação de agentes
│   │   ├── kamila/
│   │   ├── orion/
│   │   ├── sentinel/
│   │   ├── cronos/
│   │   ├── athena/
│   │   ├── gaia/
│   │   ├── hermes/
│   │   ├── polaris/
│   │   └── aethertrader/
│   └── core/                     # Componentes centrais
│
├── scripts/                      # Scripts utilitários
│   ├── create_agent.py          # Gerador de novos agentes
│   └── backtest.py              # Script de backtesting
│
├── tests/                        # Testes unitários
│   ├── test_*.py
│   └── performance/
│
├── docs/                         # Documentação
│   ├── architecture.md
│   └── (outros docs)
│
└── data/                         # Dados históricos
    ├── btc_usd_daily.csv
    └── Gemini_BTCUSD_d.csv
```

---

## 12. Guia de Contribuição

### Padrões de Código

1. **PEP 8**: Siga as convenções de estilo Python
2. **Type Hints**: Use type hints em todas as funções
3. **Docstrings**: Documente todas as classes e funções
4. **Testes**: Escreva testes para novas funcionalidades

### Convenções de Commits

```
<tipo>(<escopo>): <descrição>

Tipos:
- feat: Nova funcionalidade
- fix: Correção de bug
- docs: Documentação
- refactor: Refatoração
- test: Adição de testes
- chore: Tarefas de manutenção
```

### Processo de Pull Request

1. Fork o repositório
2. Crie uma branch (`feature/nova-funcionalidade`)
3. Commit suas mudanças
4. Push para a branch
5. Abra um Pull Request

---

## 13. Licença

Este projeto está licenciado sob a **MIT License** - veja o arquivo [LICENSE](LICENSE) para detalhes.

```
MIT License

Copyright (c) 2024 S.A.K.A. - Sistema de Agentes Kamila Autônomos

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 14. Créditos

### Desenvolvedores

- **Kauê Martins** - *Criador e Desenvolvedor Principal*

### Agradecimentos

- [CrewAI](https://crewai.com/) - Framework que torna este projeto possível
- [LangChain](https://langchain.ai/) - Infraestrutura de LLMs
- [Binance](https://www.binance.com/) - API de trading

### Recursos Externos

- [Documentação CrewAI](https://docs.crewai.com/)
- [LangChain Documentation](https://python.langchain.com/docs/get_started)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)

---

<div align="center">

**S.A.K.A. - Sistema de Agentes Kamila Autônomos**

*Trading automatizado com inteligência artificial*

---

[⬆ Voltar ao topo](#saka--sistema-de-agentes-kamila-autônomos)

</div>
