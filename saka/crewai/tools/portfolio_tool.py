"""
Ferramenta da Gaia — Análise de Diversificação de Portfólio.
Novo para CrewAI.

Pode ser usada com ou sem CrewAI.
"""
import json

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


@tool("analyze_portfolio")
def analyze_portfolio(asset: str, current_allocation_pct: float = 0.0) -> str:
    """
    Analisa a diversificação do portfólio e recomenda se a alocação em um ativo
    específico está adequada. Avalia concentração de risco e sugere limites.

    Args:
        asset: Símbolo do ativo a ser analisado, ex: 'BTC/USD'
        current_allocation_pct: Percentual atual de alocação do ativo no portfólio (0-100)
    """
    # Limites de diversificação por tipo de ativo
    max_allocation = {
        "BTC/USD": 40.0,
        "ETH/USD": 25.0,
        "SOL/USD": 15.0,
    }

    max_alloc = max_allocation.get(asset, 10.0)
    is_overexposed = current_allocation_pct > max_alloc

    if is_overexposed:
        recommendation = "reduce"
        reason = (
            f"Portfólio SOBREEXPOSTO em {asset}. "
            f"Alocação atual: {current_allocation_pct:.1f}% — Limite recomendado: {max_alloc:.1f}%. "
            f"Recomenda-se reduzir posição."
        )
    elif current_allocation_pct < max_alloc * 0.3:
        recommendation = "increase"
        reason = (
            f"Alocação em {asset} está ABAIXO do ideal. "
            f"Alocação atual: {current_allocation_pct:.1f}% — Potencial: até {max_alloc:.1f}%. "
            f"Há espaço para aumentar posição."
        )
    else:
        recommendation = "maintain"
        reason = (
            f"Alocação em {asset} está ADEQUADA. "
            f"Alocação atual: {current_allocation_pct:.1f}% — Limite: {max_alloc:.1f}%."
        )

    result = {
        "asset": asset,
        "current_allocation_pct": current_allocation_pct,
        "max_allocation_pct": max_alloc,
        "is_overexposed": is_overexposed,
        "recommendation": recommendation,
        "reason": reason
    }
    return json.dumps(result)
