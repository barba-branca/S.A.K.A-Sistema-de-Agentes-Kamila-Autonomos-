"""
Ferramenta do Orion — Análise de Eventos Macroeconômicos.
Lógica extraída de saka/agents/orion_cfo/main.py

Pode ser usada com ou sem CrewAI.
"""
import json
import random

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


@tool("analyze_macro_events")
def analyze_macro_events(asset: str) -> str:
    """
    Analisa o calendário macroeconômico em busca de eventos de alto impacto
    que possam afetar a negociação de um ativo (ex: CPI, FOMC, NFP).
    Retorna o nível de impacto (high, medium, low) e se recomenda vetar a operação.

    Args:
        asset: Símbolo do ativo a ser analisado, ex: 'BTC/USD'
    """
    # Em produção, isso seria uma chamada a uma API de calendário econômico
    # (ex: ForexFactory, Investing.com API, Trading Economics)
    # Aqui simulamos o resultado para fins de arquitetura

    roll = random.random()

    if roll < 0.1:
        result = {
            "asset": asset,
            "impact": "high",
            "event_name": "CPI Report (Simulated)",
            "summary": "Evento macroeconômico de ALTO IMPACTO detectado. Recomenda-se VETAR negociação.",
            "should_veto": True
        }
    elif roll < 0.3:
        result = {
            "asset": asset,
            "impact": "medium",
            "event_name": "PMI Data Release (Simulated)",
            "summary": "Evento de impacto MÉDIO detectado. Negociação permitida com cautela.",
            "should_veto": False
        }
    else:
        result = {
            "asset": asset,
            "impact": "low",
            "event_name": "No Major Events",
            "summary": "Nenhum evento de alto impacto detectado. Negociação liberada.",
            "should_veto": False
        }

    return json.dumps(result)
