# Documentação Técnica — S.A.K.A.

## Sistema de Agentes Kamila Autônomos

---

<div align="center">

**Versão:** 1.0.0  
**Última Atualização:** Fevereiro 2024  
**Classificação:** Documento Técnico

</div>

---

## 📑 Table of Contents

1. [Introdução e Overview](#1-introdução-e-overview)
2. [Arquitetura do Sistema](#2-arquitetura-do-sistema)
3. [Guia de Contribuição](#3-guia-de-contribuição)
4. [Documentação da API](#4-documentação-da-api)
5. [Guia de Deployment](#5-guia-de-deployment)
6. [Troubleshooting e FAQ](#6-troubleshooting-e-faq)
7. [Changelog](#7-changelog)
8. [Roadmap de Funcionalidades](#8-roadmap-de-funcionalidades)
9. [Referências Externas](#9-referências-externas)

---

## 1. Introdução e Overview

### 1.1 Propósito do Documento

Este documento fornece a documentação técnica completa do sistema S.A.K.A. (Sistema de Agentes Kamila Autônomos). Destinado a desenvolvedores, engenheiros de software e contribuidores, este guia abrangente cobre todos os aspectos técnicos do sistema, desde a arquitetura de alto nível até detalhes de implementação, deployment e manutenção.

### 1.2 Visão Geral do Sistema

O S.A.K.A. é uma plataforma de trading automatizado baseada em múltiplos agentes de IA que trabalham em coordenação para analisar mercados financeiros e executar operações de trading. O sistema utiliza o framework CrewAI para orchestrar agentes especializados, cada um com sua área de expertise:

- **Análise Técnica**: Identificação de padrões e indicadores
- **Análise de Risco**: Gestão de exposição e volatilidade
- **Análise Macroeconômica**: Monitoramento de eventos globais
- **Análise de Sentimento**: Processamento de notícias e mídias sociais
- **Execução de Ordens**: Integração com exchanges

### 1.3 Escopo do Projeto

| Componente | Descrição |
|------------|-----------|
| **Framework** | CrewAI com extensão LangChain |
| **Linguagem** | Python 3.9+ |
| **Deploy** | Docker + Docker Compose |
| **APIs Externas** | Binance (Testnet), NewsAPI, Alpha Vantage |
| **Comunicação** | HTTP/REST entre agentes |

### 1.4 Glossário de Termos

| Termo | Definição |
|-------|-----------|
| **Agent** | Agente de IA autônomo com ferramentas específicas |
| **Crew** | Grupo de agentes que trabalham juntos em uma tarefa |
| **Task** | Tarefa específica atribuída a um agente |
| **Tool** | Função que o agente pode executar |
| **LLM** | Large Language Model (Modelo de Linguagem Grande) |
| **RSI** | Relative Strength Index (Índice de Força Relativa) |
| **Orchestrator** | Componente central que coordena os agentes |
| **Backtest** | Teste de estratégia com dados históricos |

---

## 2. Arquitetura do Sistema

### 2.1 Diagrama Conceitual de Alto Nível

```
┌──────────────────────────────────────────────────────────────────────────────┐
│                            S.A.K.A. SYSTEM ARCHITECTURE                        │
└──────────────────────────────────────────────────────────────────────────────┘

                                    ┌──────────────────┐
                                    │   USER/CLIENT    │
                                    │  (Trading Bot)   │
                                    └────────┬─────────┘
                                             │
                                             ▼
┌──────────────────────────────────────────────────────────────────────────────┐
│                              ORCHESTRATION LAYER                              │
│  ┌─────────────────────────────────────────────────────────────────────────┐ │
│  │                    SAKATradingSystem (CrewAI)                           │ │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐   │ │
│  │  │ Crew Analise│  │ Crew Decisao│  │ Crew Exec   │  │ Crew Risk  │   │ │
│  │  │  (Parallel) │  │  (Sequenc.) │  │  (Action)   │  │  (Guard)   │   │ │
│  │  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘   │ │
│  └─────────────────────────────────────────────────────────────────────────┘ │
└───────────────────────────────────────────┬──────────────────────────────────┘
                                            │
                    ┌───────────────────────┼───────────────────────┐
                    │                       │                       │
                    ▼                       ▼                       ▼
         ┌──────────────────┐    ┌──────────────────┐    ┌──────────────────┐
         │   AGENT LAYER    │    │   AGENT LAYER    │    │   AGENT LAYER    │
         │                  │    │                  │    │                  │
         │  ┌────────────┐  │    │  ┌────────────┐  │    │  ┌────────────┐  │
         │  │   KAMILA   │  │    │  │   ORION    │  │    │  │  SENTINEL  │  │
         │  │    CEO     │◄─┼────┼──│    CFO     │  │    │  │   Risk    │  │
         │  └────────────┘  │    │  └────────────┘  │    │  └────────────┘  │
         │                  │    │                  │    │                  │
         │  ┌────────────┐  │    │  ┌────────────┐  │    │  ┌────────────┐  │
         │  │  POLARIS   │  │    │  │   CRONOS   │  │    │  │   ATHENA   │  │
         │  │  Advisor  │  │    │  │  Cycles    │  │    │  │ Sentiment  │  │
         │  └────────────┘  │    │  └────────────┘  │    │  └────────────┘  │
         │                  │    │                  │    │                  │
         │  ┌────────────┐  │    │  ┌────────────┐  │    │  ┌────────────┐  │
         │  │AETHERTRADER│  │    │  │    GAIA    │  │    │  │   HERMES   │  │
         │  │  Executor │  │    │  │ Diversific.│  │    │  │ Optimizer │  │
         │  └────────────┘  │    │  └────────────┘  │    │  └────────────┘  │
         └──────────────────┘    └──────────────────┘    └──────────────────┘
                    │                       │                       │
                    └───────────────────────┼───────────────────────┘
                                            │
                                            ▼
┌──────────────────────────────────────────────────────────────────────────────┐
│                              TOOL/INTEGRATION LAYER                           │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐          │
│  │ RSI Calc   │ │ Risk Analyze│ │Macro Events │ │ Sentiment  │          │
│  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘          │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐          │
│  │ Portfolio  │ │ Trade Exec  │ │  News API   │ │ Binance API │          │
│  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘          │
└──────────────────────────────────────────────────────────────────────────────┘
                                            │
                                            ▼
┌──────────────────────────────────────────────────────────────────────────────┐
│                              EXTERNAL SERVICES                                 │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐          │
│  │  Google     │ │  NewsAPI   │ │   Alpha    │ │   Binance  │          │
│  │  Gemini    │ │             │ │  Vantage   │ │  Testnet   │          │
│  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘          │
└──────────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Arquitetura de Agentes (Padrão Factory)

Cada agente no sistema segue um padrão de factory para criação:

```python
# Padrão de criação de agente (saka/crewai/agents/__init__.py)

def create_kamila_agent():
    """Kamila - CEO / Agente Principal de Decisão"""
    return Agent(
        role="CEO - Agente Principal de Decisão",
        goal="Coordenar todos os agentes e tomar decisões finais de trading",
        backstory="""Você é Kamila, a líder do sistema S.A.K.A...""",
        verbose=True,
        allow_delegation=True,
        tools=[execute_trade],
        llm=None
    )

# Mapeamento de factories
AGENT_FACTORIES = {
    "kamila": create_kamila_agent,
    "sentinel": create_sentinel_agent,
    # ... outros agentes
}
```

### 2.3 Fluxo de Dados

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                            DATA FLOW DIAGRAM                                │
└─────────────────────────────────────────────────────────────────────────────┘

   [USER INPUT]
        │
        ▼
   ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
   │  Historical │     │  Real-time  │     │   External  │
   │    Data     │     │    Data     │     │    APIs     │
   └──────┬──────┘     └──────┬──────┘     └──────┬──────┘
          │                   │                   │
          └───────────────────┼───────────────────┘
                              ▼
                    ┌─────────────────┐
                    │    SAKA        │
                    │  TradingSystem │
                    │   (CrewAI)     │
                    └────────┬────────┘
                             │
          ┌──────────────────┼──────────────────┐
          │                  │                  │
          ▼                  ▼                  ▼
   ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
   │    CRONOS   │    │   SENTINEL  │    │    ORION    │
   │  (RSI Calc) │    │  (Risk Ana) │    │  (Macro)    │
   └──────┬──────┘    └──────┬──────┘    └──────┬──────┘
          │                  │                  │
          └──────────────────┼──────────────────┘
                             ▼
                    ┌─────────────────┐
                    │     KAMILA      │
                    │   (Decision)    │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │  AETHERTRADER   │
                    │    (Execute)    │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │   BINANCE       │
                    │   (Testnet)     │
                    └─────────────────┘
```

### 2.4 Componentes Principais

#### 2.4.1 SAKATradingSystem

O núcleo do sistema que coordena todos os agentes:

```python
# saka/crewai/crews/__init__.py
class SAKATradingSystem:
    def __init__(self):
        self.crew = self._create_crew()
        self.asset = None
        self.historical_prices = []
        self.allocation = 0.0
    
    def set_asset(self, asset: str):
        """Define o ativo para análise"""
        self.asset = asset
    
    def set_historical_prices(self, prices: List[float]):
        """Define preços históricos"""
        self.historical_prices = prices
    
    def set_allocation(self, allocation: float):
        """Define percentual de alocação"""
        self.allocation = allocation
    
    def run_full_cycle(self) -> Dict:
        """Executa ciclo completo de trading"""
        # 1. Análise Paralela
        # 2. Decisão
        # 3. Execução
        pass
```

#### 2.4.2 Ferramentas (Tools)

Cada ferramenta é uma função Python registrada como ferramenta CrewAI:

| Ferramenta | Função | Parâmetros | Retorno |
|------------|--------|------------|---------|
| `calculate_rsi` | Calcula RSI | `prices: List[float]` | `{rsi_value, signal}` |
| `analyze_risk` | Analisa risco | `prices, current_price, allocation` | `{volatility, risk_level}` |
| `analyze_macro_events` | Eventos macro | `asset: str` | `{events, impact}` |
| `analyze_sentiment` | Sentimento | `asset: str` | `{sentiment, score}` |
| `analyze_portfolio` | Portfólio | `positions, prices` | `{diversification, correlation}` |
| `execute_trade` | Executa trade | `symbol, side, quantity, price` | `{order_id, status}` |

### 2.5 Decisões Arquiteturais

| Decisão | Justificativa |
|---------|---------------|
| **CrewAI Framework** | Abstração de alto nível para multi-agent systems |
| **Docker Containers** | Isolamento de agentes e reprodução de ambiente |
| **HTTP Communication** | Escalabilidade e tolerância a falhas |
| **Fallback Sem LLM** | Ferramentas funcionam standalone para testes |
| **Testnet Binance** | Ambiente seguro para desenvolvimento |

---

## 3. Guia de Contribuição

### 3.1 Padrões de Código

#### 3.1.1 Convenções Python (PEP 8)

```python
# ✓ CORRETO: Use snake_case para variáveis e funções
def calculate_rsi(prices: list[float]) -> dict:
    """Calcula o Índice de Força Relativa."""
    pass

# ✗ ERRADO: Não use camelCase
def calculateRSI(prices):
    pass

# ✓ CORRETO: Use PascalCase para classes
class TradingSystem:
    pass

# ✗ ERRADO: Não use nomes genéricos
class System:
    pass
```

#### 3.1.2 Type Hints

```python
# ✓ CORRETO: Use type hints em todas as funções
from typing import List, Dict, Optional

def calculate_rsi(prices: List[float], period: int = 14) -> Dict[str, float]:
    """
    Calcula o Índice de Força Relativa.
    
    Args:
        prices: Lista de preços históricos
        period: Período para cálculo (padrão: 14)
    
    Returns:
        Dicionário com valor RSI e sinal
    """
    if len(prices) < period:
        raise ValueError(f"Precisa de pelo menos {period} preços")
    
    # Implementação...
    return {"rsi_value": 45.5, "signal": "neutral"]
```

#### 3.1.3 Docstrings (Google Style)

```python
def analyze_risk(
    prices: List[float],
    current_price: float,
    allocation_percent: float
) -> Dict[str, any]:
    """Analisa o risco de uma operação.
    
    Args:
        prices: Lista de preços históricos do ativo.
        current_price: Preço atual do ativo.
        allocation_percent: Percentual do portfólio a ser alocado.
    
    Returns:
        Dicionário contendo:
            - volatility: Volatilidade calculada (%)
            - risk_level: Nível de risco ('low', 'medium', 'high')
            - max_drawdown: Drawdown máximo histórico
            - recommendation: Recomendação de risco
    
    Raises:
        ValueError: Se prices estiver vazio ou current_price for inválido.
    
    Example:
        >>> result = analyze_risk(
        ...     prices=[42000, 42500, 43000],
        ...     current_price=43500,
        ...     allocation_percent=25.0
        ... )
        >>> print(result['risk_level'])
        'low'
    """
    pass
```

### 3.2 Estrutura de Arquivos

#### 3.2.1 Novo Agente

Ao criar um novo agente, siga esta estrutura:

```
src/agents/<nome_do_agente>/
├── __init__.py          # Exports e metadata
├── <agente>.py          # Classe principal do agente
└── main.py              # Ponto de entrada (FastAPI)
```

**Exemplo - `__init__.py`:**

```python
"""Agente <Nome> para <descrição>."""

from saka.agents.<nome>.main import app

__version__ = "1.0.0"
__all__ = ["app"]
```

**Exemplo - `main.py`:**

```python
"""Ponto de entrada do agente <Nome>."""

from fastapi import FastAPI

app = FastAPI(title="Agente <Nome>")

@app.get("/health")
def health_check():
    return {"status": "healthy", "agent": "<nome>"}

@app.post("/analyze")
def analyze(data: dict):
    # Implementar lógica do agente
    return {"result": "análise concluída"}
```

### 3.3 Processo de Commit

#### 3.3.1 Conventional Commits

```
<tipo>(<escopo>): <descrição>

[corpo opcional]

[rodapé opcional]
```

**Tipos:**

| Tipo | Descrição |
|------|-----------|
| `feat` | Nova funcionalidade |
| `fix` | Correção de bug |
| `docs` | Documentação |
| `style` | Formatação (sem mudança de código) |
| `refactor` | Refatoração |
| `test` | Adição de testes |
| `chore` | Tarefas de manutenção |

**Exemplos:**

```
feat(agents): adicionar novo agente Apollo para análise solar
fix(rsi_tool): corrigir cálculo para períodos menores que 14
docs: atualizar documentação da API
refactor(trading_system): extrair lógica de decisão para classe separada
test: adicionar testes de unidade para analyze_risk
```

#### 3.3.2 Branch Naming

```
feature/<nome-da-funcionalidade>
bugfix/<descrição-do-bug>
hotfix/<correção-urgente>
docs/<tópico>
```

### 3.4 Pull Request

1. **Fork** o repositório
2. **Crie** uma branch: `git checkout -b feature/nova-funcionalidade`
3. **Commit** suas mudanças: `git commit -am 'feat: adicionar nova feature'`
4. **Push** para a branch: `git push origin feature/nova-funcionalidade`
5. **Abra** um Pull Request

**Template de PR:**

```markdown
## Descrição
Breve descrição das mudanças.

## Tipo de Mudança
- [ ] Bug fix
- [ ] Nova feature
- [ ] Breaking change
- [ ] Documentação

## Como Testar
Passos para testar a mudança.

## Checklist
- [ ] Testes passaram
- [ ] Documentação atualizada
- [ ] Código segue estilo do projeto
```

---

## 4. Documentação da API

### 4.1 Visão Geral

O sistema expõe APIs REST para comunicação entre agentes e integração externa.

### 4.2 Endpoints Comuns

#### Health Check

```
GET /health
```

**Response:**

```json
{
  "status": "healthy",
  "agent": "kamila",
  "version": "1.0.0"
}
```

### 4.3 Endpoints de Agentes

#### Kamila (CEO)

```
POST /analyze
```

**Request:**

```json
{
  "asset": "BTC/USD",
  "prices": [42000, 42500, 43000, 43500, 44000],
  "allocation": 25.0
}
```

**Response:**

```json
{
  "decision": "BUY",
  "reason": "RSI oversold (28.5) + positive sentiment",
  "entry_price": 43500,
  "stop_loss": 42000,
  "take_profit": 45000,
  "confidence": 0.85
}
```

#### Sentinel (Risk)

```
POST /risk/analyze
```

**Request:**

```json
{
  "prices": [42000, 42500, 43000, 43500, 44000],
  "current_price": 43500,
  "allocation_percent": 25.0
}
```

**Response:**

```json
{
  "volatility": 2.34,
  "risk_level": "medium",
  "max_drawdown": 5.2,
  "recommendation": "PROCEED_WITH_CAUTION",
  "stop_loss_percent": 3.5
}
```

#### Cronos (RSI)

```
POST /technical/rsi
```

**Request:**

```json
{
  "prices": [42000, 42500, 43000, 43500, 44000, 44500, 45000],
  "period": 14
}
```

**Response:**

```json
{
  "rsi_value": 65.32,
  "signal": "neutral",
  "overbought_threshold": 70,
  "oversold_threshold": 30,
  "trend": "bullish"
}
```

#### Aethertrader (Executor)

```
POST /trade/execute
```

**Request:**

```json
{
  "symbol": "BTCUSDT",
  "side": "BUY",
  "quantity": 0.001,
  "order_type": "MARKET"
}
```

**Response:**

```json
{
  "order_id": "ORDER123456",
  "status": "FILLED",
  "filled_price": 43500.50,
  "quantity": 0.001,
  "commission": 0.0001
}
```

### 4.4 Códigos de Erro

| Código | Descrição |
|--------|-----------|
| 200 | Sucesso |
| 400 | Bad Request - Parâmetros inválidos |
| 401 | Unauthorized - API key inválida |
| 404 | Not Found - Recurso não encontrado |
| 500 | Internal Server Error - Erro interno |

---

## 5. Guia de Deployment

### 5.1 Ambientes

| Ambiente | Descrição | URL |
|----------|-----------|-----|
| **Development** | Desenvolvimento local | localhost |
| **Staging** | Testes pré-produção | staging.saka.local |
| **Production** | Ambiente de produção | saka.production |

### 5.2 Docker Deployment

#### 5.2.1 Build de Imagens

```bash
# Construir imagem do agente
docker build -f Dockerfile.agent -t saka/agent:latest .

# Construir todas as imagens
docker compose build
```

#### 5.2.2 Subir Serviços

```bash
# Desenvolvimento
docker compose up -d

# Produção
docker compose -f docker-compose.prod.yml up -d

# Com logs
docker compose up -d && docker compose logs -f
```

#### 5.2.3 Configuração de Produção

```yaml
# docker-compose.prod.yml
version: '3.9'

services:
  orchestrator:
    restart: always
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 2G
    environment:
      - LOG_LEVEL=INFO
      - ENVIRONMENT=production
```

### 5.3 Variáveis de Ambiente de Produção

```env
# Segurança
INTERNAL_API_KEY=<gerar-chave-forte>
ENVIRONMENT=production
LOG_LEVEL=INFO

# LLM
GEMINI_API_KEY=<chave-produção>

# Monitoramento
SENTRY_DSN=<url-sentry>
```

### 5.4 Health Checks

Cada serviço implementa health checks:

```yaml
services:
  kamila_ceo:
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s
```

### 5.5 Logging

```bash
# Ver logs de todos os serviços
docker compose logs -f

# Logs de um serviço específico
docker compose logs -f kamila_ceo

# Logs com timestamps
docker compose logs -f -t
```

---

## 6. Troubleshooting e FAQ

### 6.1 Problemas Comuns

#### 6.1.1 "ModuleNotFoundError: No module named 'crewai'"

**Solução:**

```bash
# Ative o ambiente virtual
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows

# Reinstalar dependências
pip install -r requirements.txt
```

#### 6.1.2 "Connection refused to localhost:8000"

**Solução:**

```bash
# Verificar se o serviço está rodando
docker compose ps

# Verificar logs
docker compose logs orchestrator

# Reiniciar serviço
docker compose restart orchestrator
```

#### 6.1.3 "API Key inválida"

**Solução:**

```bash
# Verificar arquivo .env
cat .env | grep API_KEY

# Regenerar chaves nas plataformas:
# - Google AI Studio (Gemini)
# - NewsAPI
# - Alpha Vantage
# - Binance Testnet
```

#### 6.1.4 "RSI calculation error: insufficient data"

**Solução:**

O cálculo de RSI requer pelo menos `period + 1` preços:

```python
# Mínimo 15 preços para RSI com período 14
prices = [42000, 42500, ..., 44000]  # 15+ elementos
rsi = calculate_rsi(prices, period=14)
```

### 6.2 FAQ

#### P: Posso usar chaves de API da Binance real?

**R:** NÃO. O sistema foi projetado para usar a Testnet. Usar chaves reais pode resultar em perda de fundos.

#### P: Como adicionar um novo agente?

**R:** Use o script utilitário:

```bash
python scripts/create_agent.py NomeDoAgente "Descrição"
```

#### P: As ferramentas funcionam sem LLM?

**R:** Sim. As ferramentas são funções Python puras e funcionam de forma independente.

#### P: Como fazer backtest de estratégias?

**R:** Use o script de backtest:

```bash
python scripts/backtest.py --data data/btc_usd_daily.csv --strategy rsi
```

#### P: O sistema opera 24/7?

**R:** Sim, quando deployado em Docker com `restart: always`.

#### P: Posso integrar com outras exchanges?

**R:** Sim. Modifique `saka/crewai/tools/trade_tool.py` para adicionar nova exchange.

### 6.3 Logs de Debug

```python
import logging

# Habilitar debug
logging.basicConfig(level=logging.DEBUG)

# Logs do CrewAI
from crewai import Agent
agent = Agent(..., verbose=True)
```

---

## 7. Changelog

Todas as mudanças notáveis deste projeto serão documentadas neste arquivo.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.0.0/),
e este projeto adere ao [Semantic Versioning](https://semver.org/lang/pt-BR/).

### [1.0.0] - 2024-02-XX

#### Adicionado
- Sistema completo de agentes CrewAI
- 9 agentes especializados (Kamila, Polaris, Orion, Sentinel, Aethertrader, Cronos, Athena, Gaia, Hermes)
- 6 ferramentas de análise (RSI, Risk, Macro, Sentiment, Portfolio, Trade)
- Integração com Binance Testnet
- Sistema de relatórios via WhatsApp (Twilio)
- Suporte a múltiplos provedores de LLM (Gemini, OpenAI, Anthropic)
- Documentação completa (README, TECHNICAL, Architecture)

#### Configurado
- Docker Compose para orquestração
- Health checks para todos os serviços
- Variáveis de ambiente via .env
- Testes unitários básicos

---

## 8. Roadmap de Funcionalidades

### 8.1 Versão 1.1 (Q2 2024)

- [ ] Suporte a mais pares de trading (ETH, SOL)
- [ ] Indicadores técnicos adicionais (MACD, Bollinger Bands)
- [ ] Backtesting integrado
- [ ] Dashboard de monitoramento

### 8.2 Versão 1.2 (Q3 2024)

- [ ] Integração com exchanges reais (não apenas Testnet)
- [ ] Sistema de alertas via Telegram
- [ ] Machine Learning para otimização de parâmetros
- [ ] Interface web para configuração

### 8.3 Versão 2.0 (Q4 2024)

- [ ] Suporte a DeFi (Yield Farming, Staking)
- [ ] Portfolio multi-estratégia
- [ ] API pública para terceiros
- [ ] Sistema de assinaturas

### 8.4 Ideias Futuras

| Funcionalidade | Descrição | Prioridade |
|----------------|-----------|------------|
| Paper Trading | Simulação sem risco real | Alta |
| Grid Trading | Estratégia de grid | Média |
| Arbitrage | Detecção de arbitragem | Baixa |
| Options Trading | Operações com opções | Baixa |

---

## 9. Referências Externas

### 9.1 Documentação Oficial

| Recurso | URL |
|---------|-----|
| CrewAI Docs | https://docs.crewai.com/ |
| LangChain Python | https://python.langchain.com/docs/get_started/ |
| FastAPI | https://fastapi.tiangolo.com/ |
| Docker Docs | https://docs.docker.com/ |

### 9.2 APIs Utilizadas

| API | Documentação |
|-----|--------------|
| Binance API | https://binance-docs.github.io/apidocs/spot/pt-BR/ |
| NewsAPI | https://newsapi.org/docs |
| Alpha Vantage | https://www.alphavantage.co/documentation/ |

### 9.3 Ferramentas de Desenvolvimento

| Ferramenta | Uso |
|------------|-----|
| pytest | Testes unitários |
| black | Formatação de código |
| mypy | Type checking |
| flake8 | Linting |

### 9.4 Recursos de Aprendizado

| Recurso | Descrição |
|---------|-----------|
| CrewAI Academy | Tutoriais oficiais |
| LangChain Tutorials | Exemplos de integração |
| Crypto Trading Bots | Referências de estratégias |

---

<div align="center">

**S.A.K.A. — Documentação Técnica**

*Versão 1.0.0*

---

[⬆ Voltar ao topo](#documentação-técnica--saka)

</div>
