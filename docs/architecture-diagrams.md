# Diagramas de Arquitetura — S.A.K.A.

> **Nota**: Estes diagramas foram criados usando **Mermaid.js**. Para visualizá-los corretamente, use:
> - **VS Code**: Instale a extensão "Markdown Preview Mermaid Support"
> - **GitHub**: Visualize automaticamente
> - **Online**: [Mermaid Live Editor](https://mermaid.live/)

---

## 1. Arquitetura Geral do Sistema

```mermaid
flowchart TB
    subgraph USER["👤 Camada de Usuário"]
        USER_TERMINAL["Terminal / API Externa"]
        DASHBOARD["Dashboard de Monitoramento"]
        WHATSAPP["WhatsApp Reports"]
    end

    subgraph ORCHESTRATION["🔄 Camada de Orquestração"]
        SAKA_SYSTEM["🎯 SAKATradingSystem"]
        CREW_ANALISE["👥 Crew Análise"]
        CREW_DECISAO["👥 Crew Decisão"]
        CREW_EXEC["👥 Crew Execução"]
    end

    subgraph AGENTS["🤖 Camada de Agentes"]
        subgraph CORE_AGENTS["🌟 Agentes Centrais"]
            KAMILA["👑 Kamila (CEO)"]
            POLARIS["⭐ Polaris (Conselheiro)"]
        end
        
        subgraph ANALYSTS["📊 Agentes de Análise"]
            ORION["📈 Orion (CFO/Macro)"]
            SENTINEL["🛡️ Sentinel (Risco)"]
            CRONOS["⏰ Cronos (Timing)"]
            ATHENA["🧠 Athena (Sentimento)"]
            GAIA["🌍 Gaia (Diversificação)"]
        end
        
        subgraph EXECUTOR["⚡ Agente Executor"]
            AETHERTRADER["💱 Aethertrader (Executor)"]
            HERMES["🔍 Hermes (Otimizador)"]
        end
    end

    subgraph TOOLS["🔧 Camada de Ferramentas"]
        subgraph TECH["📉 Análise Técnica"]
            RSI["RSI Calculator"]
            RISK["Risk Analyzer"]
        end
        
        subgraph DATA["📊 Dados"]
            MACRO["Macro Events"]
            SENT["Sentiment Analysis"]
            PORT["Portfolio Analysis"]
        end
        
        subgraph EXEC["💰 Execução"]
            TRADE["Trade Executor"]
        end
    end

    subgraph EXTERNAL["🌐 Serviços Externos"]
        subgraph APIS["APIs de Dados"]
            NEWSAPI["NewsAPI"]
            ALPHAV["Alpha Vantage"]
        end
        
        subgraph EXCHANGES["Exchanges"]
            BINANCE["Binance Testnet"]
        end
        
        subgraph LLM["Provedores LLM"]
            GEMINI["Google Gemini"]
            OPENAI["OpenAI"]
            ANTHROPIC["Anthropic Claude"]
        end
        
        subgraph MESSAGING["Mensagens"]
            TWILIO["Twilio WhatsApp"]
        end
    end

    USER_TERMINAL --> SAKA_SYSTEM
    DASHBOARD --> SAKA_SYSTEM
    SAKA_SYSTEM --> CREW_ANALISE
    SAKA_SYSTEM --> CREW_DECISAO
    SAKA_SYSTEM --> CREW_EXEC

    CREW_ANALISE --> ORION
    CREW_ANALISE --> SENTINEL
    CREW_ANALISE --> CRONOS
    CREW_ANALISE --> ATHENA
    CREW_ANALISE --> GAIA

    KAMILA --> POLARIS
    CREW_DECISAO --> KAMILA
    KAMILA --> CREW_EXEC

    ORION --> MACRO
    SENTINEL --> RISK
    CRONOS --> RSI
    ATHENA --> SENT
    GAIA --> PORT
    AETHERTRADER --> TRADE

    RSI --> BINANCE
    MACRO --> NEWSAPI
    MACRO --> ALPHAV
    SENT --> NEWSAPI
    TRADE --> BINANCE
    AETHERTRADER --> GEMINI

    KAMILA --> WHATSAPP
    WHATSAPP --> TWILIO

    style USER fill:#e3f2fd,stroke:#1976d2
    style ORCHESTRATION fill:#f3e5f5,stroke:#7b1fa2
    style AGENTS fill:#e8f5e9,stroke:#388e3c
    style TOOLS fill:#fff3e0,stroke:#f57c00
    style EXTERNAL fill:#fce4ec,stroke:#c2185b
```

---

## 2. Hierarquia de Agentes

```mermaid
graph TD
    subgraph HIERARCHY["📋 Hierarquia de Agentes"]
        LEVEL_0["🌟 Kamila (CEO)\nNível 0 - Decisor Final"]
        
        LEVEL_1A["⭐ Polaris\nNível 1 - Conselheiro"]
        LEVEL_1B["👥 Análise Paralela\nNível 1 - Especialistas"]
        
        LEVEL_2A["📈 Orion\nNível 2 - Macro"]
        LEVEL_2B["🛡️ Sentinel\nNível 2 - Risco"]
        LEVEL_2C["⏰ Cronos\nNível 2 - Timing"]
        LEVEL_2D["🧠 Athena\nNível 2 - Sentimento"]
        LEVEL_2E["🌍 Gaia\nNível 2 - Diversificação"]
        
        LEVEL_3["💱 Aethertrader\nNível 3 - Executor"]
        LEVEL_3B["🔍 Hermes\nNível 3 - Otimizador"]
    end

    LEVEL_0 --> LEVEL_1A
    LEVEL_0 --> LEVEL_1B
    
    LEVEL_1A --> LEVEL_0
    LEVEL_1B --> LEVEL_2A
    LEVEL_1B --> LEVEL_2B
    LEVEL_1B --> LEVEL_2C
    LEVEL_1B --> LEVEL_2D
    LEVEL_1B --> LEVEL_2E
    
    LEVEL_2A --> LEVEL_3
    LEVEL_2B --> LEVEL_3
    LEVEL_2C --> LEVEL_3
    LEVEL_2D --> LEVEL_3
    LEVEL_2E --> LEVEL_3
    
    LEVEL_3 --> LEVEL_3B

    style LEVEL_0 fill:#ffd700,stroke:#b8860b,stroke-width:3px
    style LEVEL_1A fill:#c0c0c0,stroke:#808080,stroke-width:2px
    style LEVEL_1B fill:#90caf9,stroke:#1565c0,stroke-width:2px
    style LEVEL_3 fill:#4caf50,stroke:#2e7d32,stroke-width:2px
```

---

## 3. Fluxo de Dados Completo

```mermaid
sequenceDiagram
    participant USER as Usuário
    participant SYSTEM as SAKATradingSystem
    participant CREW_A as Crew Análise
    participant AGENTS as Agentes
    participant TOOLS as Ferramentas
    participant APIs as APIs Externas

    Note over USER,APIs: FLUXO COMPLETO DE OPERAÇÃO
    
    USER->>SYSTEM: 1. Iniciar Ciclo de Trading
    activate SYSTEM
    
    SYSTEM->>SYSTEM: Configurar Ativo e Preços
    SYSTEM->>CREW_A: 2. Executar Análise Paralela
    activate CREW_A
    
    par Análise Simultânea
        CREW_A->>AGENTS: Orion (Macro)
        AGENTS->>TOOLS: analyze_macro_events
        TOOLS->>APIs: NewsAPI / Alpha Vantage
        APIs-->>TOOLS: Dados Macro
        TOOLS-->>AGENTS: Resultado Macro
    and
        CREW_A->>AGENTS: Sentinel (Risco)
        AGENTS->>TOOLS: analyze_risk
        TOOLS-->>AGENTS: Análise Risco
    and
        CREW_A->>AGENTS: Cronos (RSI)
        AGENTS->>TOOLS: calculate_rsi
        TOOLS-->>AGENTS: Valor RSI
    and
        CREW_A->>AGENTS: Athena (Sentimento)
        AGENTS->>TOOLS: analyze_sentiment
        TOOLS->>APIs: NewsAPI
        APIs-->>TOOLS: Dados Sentimento
        TOOLS-->>AGENTS: Score Sentimento
    and
        CREW_A->>AGENTS: Gaia (Portfólio)
        AGENTS->>TOOLS: analyze_portfolio
        TOOLS-->>AGENTS: Análise Portfólio
    end
    
    CREW_A-->>SYSTEM: Análises Concluídas
    deactivate CREW_A
    
    SYSTEM->>SYSTEM: 3. Coordenar Decisão (Kamila + Polaris)
    
    alt Decisão: BUY
        SYSTEM->>AGENTS: 4a. Aethertrader (Executar Trade)
        AGENTS->>TOOLS: execute_trade
        TOOLS->>APIs: Binance Testnet
        APIs-->>TOOLS: Confirmação Order
        TOOLS-->>AGENTS: Resultado Execução
        AGENTS-->>SYSTEM: Trade Executado
    else Decisão: SELL
        SYSTEM->>AGENTS: Executar Sell
        AGENTS->>TOOLS: execute_trade
        TOOLS->>APIs: Binance Testnet
        APIs-->>TOOLS: Confirmação
        TOOLS-->>AGENTS: Resultado
        AGENTS-->>SYSTEM: Trade Executado
    else Decisão: HOLD
        SYSTEM-->>SYSTEM: Aguardar Próximo Ciclo
    end
    
    SYSTEM->>USER: 5. Relatório Resultado
    SYSTEM->>APIs: Twilio WhatsApp Report
    
    deactivate SYSTEM
    
    Note over USER,APIs: FIM DO CICLO
```

---

## 4. Arquitetura de Containers Docker

```mermaid
graph TB
    subgraph DOCKER["🐳 Docker Compose"]
        
        subgraph NETWORK["🌐 Rede: saka_net"]
            
            ORCH["🎛️ Orchestrator\n:8080"]
            
            subgraph AGENTS_DOCKER["🤖 Agentes"]
                KAMILA_D["👑 kamila_ceo"]
                SENTINEL_D["🛡️ sentinel_risk"]
                AETHER_D["💱 aethertrader_manager"]
                CRONOS_D["⏰ cronos_cycles"]
                ORION_D["📈 orion_cfo"]
            end
            
            DB["💾 Volumes\nCompartilhados"]
        end
        
        EXTERNAL_D["🌐 Redes Externas\n(saka_net)"]
    end

    USER_D["👤 Usuário\nlocalhost:8080"] --> ORCH
    ORCH --> KAMILA_D
    ORCH --> SENTINEL_D
    ORCH --> AETHER_D
    ORCH --> CRONOS_D
    ORCH --> ORION_D
    
    KAMILA_D <--> SENTINEL_D
    KAMILA_D <--> AETHER_D
    KAMILA_D <--> CRONOS_D
    KAMILA_D <--> ORION_D
    
    AETHER_D --> EXTERNAL_D
    
    style ORCH fill:#7b1fa2,color:#fff
    style AGENTS_DOCKER fill:#388e3c,color:#fff
    style DOCKER fill:#e3f2fd,stroke:#1976d2
```

---

## 5. Camada de Segurança e Autenticação

```mermaid
flowchart TB
    subgraph SECURITY["🔒 Camada de Segurança"]
        
        subgraph INPUT["📥 Ponto de Entrada"]
            API_GATEWAY["API Gateway\n/ Firewall"]
            RATE_LIMIT["Rate Limiting"]
            AUTH["Autenticação"]
        end
        
        subgraph VALIDATION["✅ Validação"]
            INPUT_VALID["Validação Input"]
            ENV_CHECK["Verificação .env"]
            API_KEY["Validação API Keys"]
        end
        
        subgraph ENCRYPTION["🔐 Criptografia"]
            SSL_TLS["SSL/TLS"]
            SECRET_MANAGE["Gerenciamento Segredos"]
        end
        
        subgraph MONITORING["👁️ Monitoramento"]
            LOGS["Central de Logs"]
            ALERTS["Alertas"]
        end
    end
    
    USER_SEC["Usuário"] --> API_GATEWAY
    API_GATEWAY --> RATE_LIMIT
    RATE_LIMIT --> AUTH
    AUTH --> INPUT_VALID
    INPUT_VALID --> ENV_CHECK
    ENV_CHECK --> API_KEY
    API_KEY --> SSL_TLS
    SSL_TLS --> SECRET_MANAGE
    
    SECRET_MANAGE --> LOGS
    LOGS --> ALERTS

    style SECURITY fill:#ffebee,stroke:#c62828
    style INPUT fill:#fff3e0,stroke:#ff9800
    style VALIDATION fill:#e8f5e9,stroke:#388e3c
    style ENCRYPTION fill:#e3f2fd,stroke:#1976d2
    style MONITORING fill:#f3e5f5,stroke:#7b1fa2
```

---

## 6. Módulos e Classes Principais

```mermaid
classDiagram
    %% Base Classes
    class BaseAgent {
        <<abstract>>
        +name: str
        +role: str
        +goal: str
        +backstory: str
        +tools: List[Tool]
        +llm: LLM
        +execute(task) Result
    }

    class Tool {
        <<abstract>>
        +name: str
        +description: str
        +execute(**kwargs) Result
    }

    %% Core System
    class SAKATradingSystem {
        +asset: str
        +historical_prices: List[float]
        +allocation: float
        +set_asset(asset)
        +set_historical_prices(prices)
        +set_allocation(allocation)
        +run_full_cycle() Dict
    }

    %% Agents
    class KamilaAgent {
        +role: "CEO"
        +allow_delegation: true
        +coordinate_agents()
        +make_decision()
    }

    class SentinelAgent {
        +role: "Gerente de Risco"
        +analyze_risk()
        +calculate_volatility()
    }

    class CronosAgent {
        +role: "Analista de Ciclos"
        +calculate_rsi()
        +identify_trends()
    }

    %% Tools
    class RSITool {
        +calculate_rsi(prices, period) Dict
    }

    class RiskTool {
        +analyze_risk(prices, current, allocation) Dict
    }

    class TradeTool {
        +execute_trade(symbol, side, quantity) Dict
    }

    %% Relationships
    SAKATradingSystem --> BaseAgent : "coordena"
    BaseAgent <|-- KamilaAgent
    BaseAgent <|-- SentinelAgent
    BaseAgent <|-- CronosAgent
    
    BaseAgent o-- Tool : "usa"
    Tool <|.. RSITool
    Tool <|.. RiskTool
    Tool <|.. TradeTool

    class WhatsAppService {
        +send_report(message)
    }

    SAKATradingSystem --> WhatsAppService : "relatórios"
```

---

## 7. Fluxo de Execução de Trading

```mermaid
flowchart TB
    START([🚀 Início do Ciclo]) --> INIT["📊 Inicialização\nConfigurar Ativo, Preços, Alocação"]
    
    INIT --> PARALLEL_ANALISE{⚡ Análise Paralela}
    
    subgraph PARALLEL["Análise Simultânea"]
        direction TB
        ORION_PROC["📈 Orion\nEventos Macroeconômicos"]
        SENTINEL_PROC["🛡️ Sentinel\nAnálise de Risco"]
        CRONOS_PROC["⏰ Cronos\nCálculo RSI"]
        ATHENA_PROC["🧠 Athena\nSentimento de Mercado"]
        GAIA_PROC["🌍 Gaia\nAnálise de Portfólio"]
    end
    
    PARALLEL_ANALISE --> ORION_PROC
    PARALLEL_ANALISE --> SENTINEL_PROC
    PARALLEL_ANALISE --> CRONOS_PROC
    PARALLEL_ANALISE --> ATHENA_PROC
    PARALLEL_ANALISE --> GAIA_PROC
    
    ORION_PROC --> GATHER_RESULTS
    SENTINEL_PROC --> GATHER_RESULTS
    CRONOS_PROC --> GATHER_RESULTS
    ATHENA_PROC --> GATHER_RESULTS
    GAIA_PROC --> GATHER_RESULTS
    
    GATHER_RESULTS["📥 Consolidar Resultados"]
    
    GATHER_RESULTS --> POLARIS_CHECK{⭐ Polaris\nValida?}
    
    POLARIS_CHECK -->|Sim| KAMILA_DECISION
    POLARIS_CHECK -->|Não| REVIEW["🔄 Revisar Análises"]
    REVIEW --> GATHER_RESULTS
    
    KAMILA_DECISION{"👑 Kamila\nDecisão Final"}
    
    KAMILA_DECISION -->|RSI < 30| BUY_SIGNAL["📈 BUY\nCondição: Sobrevenda"]
    KAMILA_DECISION -->|RSI > 70| SELL_SIGNAL["📉 SELL\nCondição: Sobrecompra"]
    KAMILA_DECISION -->|Risco Alto| VETO["🛑 VETO\nRisco Excessivo"]
    KAMILA_DECISION -->|Neutro| HOLD_SIGNAL["⏸️ HOLD\nAguardar"]
    
    BUY_SIGNAL --> RISK_CHECK{🛡️ Risco\nAceitável?}
    SELL_SIGNAL --> RISK_CHECK
    VETO --> END([✅ Fim do Ciclo])
    HOLD_SIGNAL --> END
    
    RISK_CHECK -->|Sim| EXECUTE_TRADE
    RISK_CHECK -->|Não| HOLD_SIGNAL
    
    EXECUTE_TRADE["💱 Aethertrader\nExecutar Ordem"] --> BINANCE["Binance\nTestnet"]
    BINANCE --> CONFIRM["✅ Confirmar Ordem"]
    
    CONFIRM --> WHATSAPP["📱 Twilio\nEnviar Relatório"]
    WHATSAPP --> END

    style START fill:#4caf50,color:#fff
    style END fill:#9e9e9e,color:#fff
    style BUY_SIGNAL fill:#4caf50,color:#fff
    style SELL_SIGNAL fill:#f44336,color:#fff
    style HOLD_SIGNAL fill:#ff9800,color:#fff
    style VETO fill:#f44336,color:#fff
    style EXECUTE_TRADE fill:#2196f3,color:#fff
```

---

## 8. Persistência e Dados

```mermaid
graph TB
    subgraph PERSISTENCE["💾 Camada de Persistência"]
        
        subgraph STORAGE["📦 Armazenamento"]
            HISTORICAL["📊 Dados Históricos\n(CSV/Parquet)"]
            CACHE["🗃️ Cache\n(Redis - Opcional)"]
            CONFIG["⚙️ Configurações\n(.env/JSON)"]
        end
        
        subgraph MODELS["📋 Modelos de Dados"]
            PRICES["Price Data\n(open, high, low, close)"]
            ORDERS["Order Data\n(id, symbol, side, qty)"]
            ANALYSES["Analysis Results\n(rsi, risk, sentiment)"]
        end
        
        subgraph OUTPUT["📤 Saída de Dados"]
            REPORTS["📄 Relatórios\n(Logs/WhatsApp)"]
            BACKUP["💾 Backup\n(Automático)"]
        end
    end
    
    TOOLS_PROC["Ferramentas"] --> HISTORICAL
    TOOLS_PROC --> CACHE
    TOOLS_PROC --> PRICES
    
    EXEC_TRADE["Execução"] --> ORDERS
    ANALYSES_DATA["Análises"] --> ANALYSES
    
    PRICES --> REPORTS
    ORDERS --> REPORTS
    ANALYSES --> REPORTS
    
    HISTORICAL --> BACKUP
    ORDERS --> BACKUP
    
    style PERSISTENCE fill:#eceff1,stroke:#607d8b
```

---

## 9. Resumo de Dependências

```mermaid
graph TD
    subgraph DEPENDENCIES["📦 Dependências do Projeto"]
        
        subgraph CORE["🧠 Core"]
            PYTHON["Python 3.9+"]
            CREWAI["CrewAI"]
            LANGCHAIN["LangChain"]
        end
        
        subgraph WEB["🌐 Web/API"]
            FASTAPI["FastAPI"]
            UVICORN["Uvicorn"]
            HTTPX["HTTPX"]
        end
        
        subgraph DATA["📊 Dados"]
            PANDAS["pandas"]
            NUMPY["numpy"]
            PYTDANTIC["Pydantic"]
        end
        
        subgraph EXTERNAL["🔗 Integrações"]
            TWILIO["Twilio"]
            BINANCE["Binance"]
            NEWSAPI["NewsAPI"]
            ALPHAV["Alpha Vantage"]
        end
        
        subgraph DEV["🛠️ DevOps"]
            DOCKER["Docker"]
            COMPOSE["Docker Compose"]
            PYTEST["pytest"]
        end
    end
    
    PYTHON --> CREWAI
    CREWAI --> LANGCHAIN
    LANGCHAIN --> FASTAPI
    FASTAPI --> UVICORN
    PYTHON --> PANDAS
    PANDAS --> NUMPY
    PYTHON --> HTTPX
    PYTHON --> TWILIO
    HTTPX --> BINANCE
    PYTHON --> NEWSAPI
    PYTHON --> ALPHAV
    PYTHON --> PYTDANTIC
    DOCKER --> COMPOSE
    PYTHON --> PYTEST

    style CORE fill:#e1bee7,stroke:#7b1fa2
    style WEB fill:#bbdefb,stroke:#1976d2
    style DATA fill:#c8e6c9,stroke:#388e3c
    style EXTERNAL fill:#ffccbc,stroke:#e64a19
    style DEV fill:#d7ccc8,stroke:#5d4037
```
