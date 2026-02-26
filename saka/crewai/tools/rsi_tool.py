"""
Ferramenta do Cronos — Cálculo de RSI (Índice de Força Relativa).
Lógica extraída de saka/agents/cronos_cycles/main.py

Pode ser usada com ou sem CrewAI.
"""
import json
import pandas as pd

# Tentar importar o decorador tool do CrewAI
try:
    from crewai.tools import tool
    CREWAI_AVAILABLE = True
except ImportError:
    CREWAI_AVAILABLE = False
    # Criar um decorador fake se não estiver disponível
    def tool(name=None):
        def decorator(func):
            func.name = name or func.__name__
            return func
        return decorator


@tool("calculate_rsi")
def calculate_rsi(asset: str, historical_prices: str, period: int = 14) -> str:
    """
    Calcula o RSI (Relative Strength Index) de 14 períodos para um ativo.
    RSI < 30 indica sobrevendido (sinal de compra), RSI > 70 indica sobrecomprado (sinal de venda).

    Args:
        asset: Símbolo do ativo, ex: 'BTC/USD'
        historical_prices: Lista de preços históricos em formato JSON, ex: '[100.0, 101.5, 99.8, ...]'
        period: Período do RSI (padrão: 14)
    """
    try:
        prices_list = json.loads(historical_prices)
    except (json.JSONDecodeError, TypeError):
        return json.dumps({"error": "Formato inválido. Envie uma lista JSON de preços."})

    if len(prices_list) < period + 1:
        return json.dumps({
            "error": f"Dados insuficientes. São necessários pelo menos {period + 1} preços para calcular o RSI."
        })

    # Truncar para performance
    truncation_limit = max(500, period * 35)
    if len(prices_list) > truncation_limit:
        prices_list = prices_list[-truncation_limit:]

    series = pd.Series(prices_list)
    delta = series.diff()

    gains = delta.where(delta > 0, 0)
    losses = -delta.where(delta < 0, 0)

    avg_gain = gains.ewm(com=period - 1, min_periods=period).mean()
    avg_loss = losses.ewm(com=period - 1, min_periods=period).mean()

    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))

    last_valid_rsi = rsi.last_valid_index()
    if last_valid_rsi is None:
        return json.dumps({"error": "Não foi possível calcular um valor de RSI válido."})

    rsi_value = float(rsi[last_valid_rsi])

    # Interpretar o sinal
    if rsi_value < 30:
        signal = "buy"
        interpretation = f"RSI ({rsi_value:.2f}) indica ativo SOBREVENDIDO — sinal de COMPRA"
    elif rsi_value > 70:
        signal = "sell"
        interpretation = f"RSI ({rsi_value:.2f}) indica ativo SOBRECOMPRADO — sinal de VENDA"
    else:
        signal = "hold"
        interpretation = f"RSI ({rsi_value:.2f}) está NEUTRO — sem sinal claro"

    result = {
        "asset": asset,
        "rsi": round(rsi_value, 2),
        "signal": signal,
        "interpretation": interpretation
    }
    return json.dumps(result)
