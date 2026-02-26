"""
Ferramenta do Sentinel — Análise de Risco e Volatilidade.
Lógica extraída de saka/agents/sentinel_risk/main.py

Pode ser usada com ou sem CrewAI.
"""
import json
import numpy as np

# Tentar importar o decorador tool do CrewAI
try:
    from crewai.tools import tool
    CREWAI_AVAILABLE = True
except ImportError:
    CREWAI_AVAILABLE = False
    def tool(name=None):
        def decorator(func):
            func.name = name or func.__name__
            return func
        return decorator

VOLATILITY_THRESHOLD = 0.05  # Variação diária de 5%


@tool("analyze_risk")
def analyze_risk(asset: str, historical_prices: str) -> str:
    """
    Analisa o risco de um ativo calculando a volatilidade dos preços históricos.
    Retorna se é seguro operar (can_trade), o nível de risco e a volatilidade.

    Args:
        asset: Símbolo do ativo, ex: 'BTC/USD'
        historical_prices: Lista de preços históricos em formato JSON, ex: '[100.0, 101.5, 99.8, ...]'
    """
    try:
        prices_list = json.loads(historical_prices)
    except (json.JSONDecodeError, TypeError):
        return json.dumps({
            "error": "Formato inválido. Envie uma lista JSON de preços.",
            "can_trade": False
        })

    if not prices_list or len(prices_list) < 10:
        return json.dumps({
            "error": "Dados insuficientes. São necessários pelo menos 10 preços.",
            "asset": asset,
            "can_trade": False
        })

    # Truncar histórico para performance
    if len(prices_list) > 500:
        prices_list = prices_list[-500:]

    prices = np.array(prices_list)
    returns = np.diff(prices) / prices[:-1]
    volatility = float(np.std(returns))

    can_trade = volatility <= VOLATILITY_THRESHOLD
    risk_level = min(volatility / (VOLATILITY_THRESHOLD * 2), 1.0)

    result = {
        "asset": asset,
        "risk_level": round(risk_level, 4),
        "volatility": round(volatility, 6),
        "can_trade": can_trade,
        "reason": f"Volatilidade calculada: {volatility:.4f}. Limite: {VOLATILITY_THRESHOLD:.4f}."
    }
    return json.dumps(result)
