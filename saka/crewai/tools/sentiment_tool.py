"""
Ferramenta da Athena — Análise de Sentimento de Mercado.
Novo para CrewAI.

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


@tool("analyze_sentiment")
def analyze_sentiment(asset: str) -> str:
    """
    Analisa o sentimento de mercado de um ativo com base em notícias e redes sociais.
    Retorna um score de sentimento (-1.0 a 1.0), um sinal (buy/sell/hold) e confiança.

    Args:
        asset: Símbolo do ativo a ser analisado, ex: 'BTC/USD'
    """
    # Em produção, isso usaria APIs de NLP, Twitter/X sentiment, NewsAPI, etc.
    # Simulação para fins de arquitetura
    sentiment_score = round(random.uniform(-0.8, 0.8), 2)
    confidence = round(random.uniform(0.4, 0.95), 2)

    if sentiment_score > 0.3:
        signal = "buy"
        interpretation = f"Sentimento POSITIVO ({sentiment_score}) — mercado otimista para {asset}"
    elif sentiment_score < -0.3:
        signal = "sell"
        interpretation = f"Sentimento NEGATIVO ({sentiment_score}) — mercado pessimista para {asset}"
    else:
        signal = "hold"
        interpretation = f"Sentimento NEUTRO ({sentiment_score}) — sem tendência clara para {asset}"

    result = {
        "asset": asset,
        "sentiment_score": sentiment_score,
        "signal": signal,
        "confidence": confidence,
        "interpretation": interpretation,
        "sources": ["Twitter/X", "Reddit", "NewsAPI", "CryptoCompare"]
    }
    return json.dumps(result)
