# Arquitetura do Sistema S.A.K.A.

Este documento fornece uma visão geral detalhada da arquitetura do sistema S.A.K.A., seus componentes principais e o fluxo de comunicação entre eles.

## Visão Geral de Alto Nível

S.A.K.A. (Sistema de Agentes Kamila Autônomos) é um sistema de trading automatizado construído sobre o framework **CrewAI**. O sistema utiliza agentes de IA que trabalham em equipe para analisar o mercado e executar decisões de trading.

Os princípios fundamentais da arquitetura são:
- **Agentes Especializados:** Cada agente tem uma função específica no sistema de trading.
- **Coordenação por Crews:** Os agentes são organizados em "crews" (equipes) que trabalham juntos.
- **Processamento Paralelo e Sequencial:** Análises são feitas em paralelo, decisões em sequência.
- **LLM Integration:** O sistema pode usar diferentes provedores de LLM (OpenAI, Anthropic, Google Gemini).

### Fluxograma do Sistema

O sistema segue uma estrutura hierárquica onde Kamila (CEO) coordena os outros agentes através de crews especializados.

*(O usuário forneceu uma imagem de fluxograma que ilustra essa estrutura. Kamila está no topo, recebendo informações de Orion (CFO) e consultando Polaris. Orion, por sua vez, obtém dados de Sentinel (Risco), Gaia (Diversificação) e Aethertrader. Aethertrader é auxiliado por Athena (Sentimento) e Hermes (Execução). O CrewAI Orchestrator é um componente central que coordena todos os agentes.)*

## Componentes Principais

### 1. Sistema de Crews (Coordenação)

O SAKATradingSystem é o núcleo do sistema, gerenciando:
- **Análise Paralela:** Todos os agentes de análise executam simultaneamente
- **Decisão Sequencial:** Kamila toma decisões após receber todas as análises
- **Execução de Trades:** Aethertrader executa trades aprovados

### 2. Agentes (via CrewAI)

Cada agente é definido via CrewAI com ferramentas específicas:

- **Kamila (CEO):** A principal agente de tomada de decisão. Coordena os outros agentes, valida estratégias.
- **Polaris (Conselheiro):** Um conselheiro estratégico. Kamila consulta Polaris antes de decisões críticas.
- **Orion (CFO/Analista Macro):** Analisa dados macroeconômicos, notícias e relatórios financeiros.
- **Aethertrader (Gerente de Trades):** Responsável por executar os trades aprovados.
- **Athena (Analista de Sentimento):** Avalia o sentimento do mercado através de notícias.
- **Sentinel (Gerente de Risco):** Monitora riscos, gerencia stop-loss e exposição.
- **Hermes (Otimizador de Execução):** Auxilia Aethertrader a minimizar slippage.
- **Cronos (Analista Temporal):** Analisa ciclos de mercado e timing.
- **Gaia (Gerente de Diversificação):** Gerencia diversificação de portfólio.

### 3. Ferramentas (Tools)

Cada agente possui ferramentas (tools) que são funções Python可供调用:

- `calculate_rsi`: Calcula o Índice de Força Relativa
- `analyze_risk`: Analisa volatilidade e risco
- `analyze_macro_events`: Analisa eventos macroeconômicos
- `analyze_sentiment`: Analisa sentimento de mercado
- `analyze_portfolio`: Analisa diversificação
- `execute_trade`: Executa operações de trading

## Fluxo de Execução

1. **Inicialização:** O sistema é configurado com o ativo e preços históricos
2. **Análise Paralela:** 
   - Cronos calcula RSI
   - Sentinel analisa risco
   - Orion analisa eventos macroeconômicos
   - Athena analisa sentimento
   - Gaia analisa portfólio
3. **Decisão:** Kamila recebe todas as análises e decide:
   - BUY: RSI < 30 (sobrevendido)
   - SELL: RSI > 70 (sobrecomprado)
   - HOLD: Condições neutras
   - Veto se risco muito alto ou evento macro de alto impacto
4. **Execução:** Se a decisão for executar, Aethertrader processa a ordem

## Executando o Sistema

```python
from saka.crewai import SAKATradingSystem

# Criar sistema
system = SAKATradingSystem()

# Configurar
system.set_asset("BTC/USD")
system.set_historical_prices([42000, 42500, ...])
system.set_allocation(25.0)

# Executar ciclo completo
result = system.run_full_cycle()
```

## Configuração de API

O sistema requer uma chave de API LLM configurada via variável de ambiente:
- `OPENAI_API_KEY` para OpenAI
- `ANTHROPIC_API_KEY` para Anthropic
- `GEMINI_API_KEY` para Google Gemini (já configurado no .env)
