# S.A.K.A. CrewAI Module
"""
Sistema S.A.K.A. - Agentes Kamila Autônomos
Implementação completa usando o framework CrewAI.

Este módulo fornece:
- Ferramentas para cada agente
- Sistema completo de trading
- Integração com B3 (Bolsa de Valores do Brasil)
- Sistema autônomo de trading

Para usar o sistema completo com LLM, você precisará de:
    - crewai instalado: pip install crewai crewai-tools
    - Uma chave de API LLM (OpenAI, Anthropic, etc.)

Exemplo de uso:
    # Trading internacional (Crypto)
    from saka.crewai import SAKATradingSystem
    
    system = SAKATradingSystem()
    system.set_asset("BTC/USD")
    system.set_historical_prices([45000, 45500, 46000, ...])
    result = system.run_full_cycle()

Exemplo de uso B3:
    # Trading B3 (Bolsa Brasileira)
    from saka.crewai.b3 import B3TradingSystem
    
    system = B3TradingSystem()
    system.add_watchlist(["PETR4", "VALE3", "ITUB4"])
    system.start_autonomous()
"""

# Versão
__version__ = "1.0.0-B3"

# Importar ferramentas (sempre disponíveis)
from saka.crewai.tools import (
    calculate_rsi,
    analyze_risk,
    analyze_macro_events,
    analyze_sentiment,
    execute_trade,
    analyze_portfolio,
    # B3 Tools
    get_b3_quote,
    get_b3_historical,
    analyze_b3_market,
    execute_b3_order,
    get_b3_portfolio,
    # Autonomous
    AutonomousTrader,
    RiskManagement,
    create_autonomous_trader,
)

# Importar sistema de crews (funciona com ou sem CrewAI)
from saka.crewai.crews import SAKATradingSystem

# Importar B3 Trading System
try:
    from saka.crewai.b3 import B3TradingSystem
except ImportError:
    B3TradingSystem = None

__all__ = [
    # Ferramentas
    "calculate_rsi",
    "analyze_risk",
    "analyze_macro_events",
    "analyze_sentiment",
    "execute_trade",
    "analyze_portfolio",
    # B3 Tools
    "get_b3_quote",
    "get_b3_historical",
    "analyze_b3_market",
    "execute_b3_order",
    "get_b3_portfolio",
    # Autonomous
    "AutonomousTrader",
    "RiskManagement",
    "create_autonomous_trader",
    # Systems
    "SAKATradingSystem",
    "B3TradingSystem",
]
