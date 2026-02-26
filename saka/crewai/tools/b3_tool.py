# S.A.K.A. - B3 (Brasil Bolsa Balcão) Integration
"""
Módulo de integração com a B3 (Brasil Bolsa Balcão).

Este módulo fornece ferramentas para:
- Consulta de dados de mercado B3
- Execução de ordens via corretoras
- Análise de ativos brasileiros

Suportado:
- Ações (PETR4, VALE3, etc.)
- ETFs (BOVA11, SMAL11, etc.)
- Tesouro Direto
- Futuros (Dólar, Índice)

Para usar este módulo, você precisará de:
- Uma conta em uma corretora brasileira com API
- Ou usar a API pública da B3 para dados históricos
"""

from typing import Dict, List, Optional
import requests
from datetime import datetime, timedelta
import pandas as pd

# Versão do módulo
__version__ = "1.0.0-B3"

# URL base da API pública da B3 (dados históricos)
B3_PUBLIC_API = "https://arquivos.b3.com.br/api"

# Endpoints comuns de corretoras (exemplos)
BROKER_APIS = {
    "mercado_bitcoin": "https://www.mercadobitcoin.net/api",
    "binance_brasil": "https://api.binance.com/api/v3",
}


def get_b3_quote(ticker: str) -> Dict:
    """
    Obtém a cotação atual de um ativo na B3.
    
    Args:
        ticker: Símbolo do ativo (ex: 'PETR4', 'VALE3', 'BOVA11')
    
    Returns:
        Dicionário com dados da cotação
    
    Example:
        >>> quote = get_b3_quote('PETR4')
        >>> print(quote['price'])
        28.50
    """
    # Normalizar ticker (remover sufixos se necessário)
    ticker = ticker.upper().strip()
    
    # Tentar obter dados da API pública ou de fonte alternativa
    try:
        # Método 1: Usar API pública da B3 (quando disponível)
        response = requests.get(
            f"{B3_PUBLIC_API}/cotacao/{ticker}",
            timeout=10
        )
        if response.status_code == 200:
            return response.json()
    except Exception:
        pass
    
    # Método 2: Usar dados de fallback (simulação)
    # Em produção, isso seria substituído por dados reais
    return {
        "ticker": ticker,
        "price": 0.0,
        "variation": 0.0,
        "volume": 0,
        "timestamp": datetime.now().isoformat(),
        "source": "fallback",
        "note": "Configure uma corretora com API para dados reais"
    }


def get_b3_historical(
    ticker: str,
    period: str = "1d",
    start_date: Optional[str] = None,
    end_date: Optional[str] = None
) -> Dict:
    """
    Obtém dados históricos de um ativo da B3.
    
    Args:
        ticker: Símbolo do ativo
        period: Período ('1m', '5m', '15m', '1h', '1d', '1M')
        start_date: Data inicial (YYYY-MM-DD)
        end_date: Data final (YYYY-MM-DD)
    
    Returns:
        Dicionário com dados históricos
    
    Example:
        >>> data = get_b3_historical('PETR4', period='1d', start_date='2024-01-01')
        >>> print(len(data['prices']))
        30
    """
    ticker = ticker.upper().strip()
    
    # Calcular datas se não fornecidas
    if not end_date:
        end_date = datetime.now().strftime("%Y-%m-%d")
    if not start_date:
        start_date = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")
    
    # Tentar API da B3
    try:
        # Endpoint de dados históricos da B3
        response = requests.get(
            f"{B3_PUBLIC_API}/historico",
            params={
                "symbol": ticker,
                "period": period,
                "startDate": start_date,
                "endDate": end_date
            },
            timeout=30
        )
        if response.status_code == 200:
            return response.json()
    except Exception:
        pass
    
    # Retornar estrutura vazia em caso de falha
    return {
        "ticker": ticker,
        "period": period,
        "start_date": start_date,
        "end_date": end_date,
        "prices": [],
        "note": "Configure uma corretora com API para dados históricos reais"
    }


def get_b3_intraday(ticker: str) -> List[Dict]:
    """
    Obtém dados intradiários (tempo real) de um ativo.
    
    Args:
        ticker: Símbolo do ativo
    
    Returns:
        Lista de velas (candles) com dados OHLCV
    
    Example:
        >>> candles = get_b3_intraday('VALE3')
        >>> print(candles[0]['close'])
        68.90
    """
    ticker = ticker.upper().strip()
    
    try:
        # Tentar obter dados em tempo real
        response = requests.get(
            f"{B3_PUBLIC_API}/intraday/{ticker}",
            timeout=10
        )
        if response.status_code == 200:
            return response.json()
    except Exception:
        pass
    
    # Retornar lista vazia como fallback
    return []


def calculate_b3_indicators(ticker: str, prices: List[float]) -> Dict:
    """
    Calcula indicadores técnicos para um ativo B3.
    
    Args:
        ticker: Símbolo do ativo
        prices: Lista de preços históricos
    
    Returns:
        Dicionário com indicadores técnicos
    """
    if len(prices) < 14:
        return {
            "ticker": ticker,
            "error": "Dados insuficientes para cálculo",
            "required_minimum": 14
        }
    
    # Calcular RSI
    gains = []
    losses = []
    for i in range(1, len(prices)):
        change = prices[i] - prices[i-1]
        if change > 0:
            gains.append(change)
            losses.append(0)
        else:
            gains.append(0)
            losses.append(abs(change))
    
    # Médias
    avg_gain = sum(gains[-14:]) / 14
    avg_loss = sum(losses[-14:]) / 14
    
    if avg_loss == 0:
        rsi = 100
    else:
        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))
    
    # Calcular MM20 (Média Móvel 20 períodos)
    mm20 = sum(prices[-20:]) / 20 if len(prices) >= 20 else sum(prices) / len(prices)
    
    # Calcular MM50
    mm50 = sum(prices[-50:]) / 50 if len(prices) >= 50 else mm20
    
    # Tendência
    if mm20 > mm50:
        trend = "ALTA"
    elif mm20 < mm50:
        trend = "BAIXA"
    else:
        trend = "LATERAL"
    
    return {
        "ticker": ticker,
        "rsi_14": round(rsi, 2),
        "rsi_signal": "sobrevenda" if rsi < 30 else "sobrecompra" if rsi > 70 else "neutro",
        "mm20": round(mm20, 2),
        "mm50": round(mm50, 2),
        "trend": trend,
        "current_price": prices[-1] if prices else 0,
        "timestamp": datetime.now().isoformat()
    }


def get_b3_stocks_list() -> List[Dict]:
    """
    Obtém lista de ações disponíveis na B3.
    
    Returns:
        Lista de ativos com informações básicas
    """
    # Lista de principais ações da B3
    # Em produção, isso viria de uma API
    popular_stocks = [
        {"ticker": "PETR4", "name": "Petrobras", "type": "ação"},
        {"ticker": "VALE3", "name": "Vale", "type": "ação"},
        {"ticker": "ITUB4", "name": "Itaú Unibanco", "type": "ação"},
        {"ticker": "BBDC4", "name": "Bradesco", "type": "ação"},
        {"ticker": "ABEV3", "name": "Ambev", "type": "ação"},
        {"ticker": "MGLU3", "name": "Magazine Luiza", "type": "ação"},
        {"ticker": "WEGE3", "name": "WEG", "type": "ação"},
        {"ticker": "TOTS3", "name": "TOTVS", "type": "ação"},
        {"ticker": "LREN3", "name": "Lojas Renner", "type": "ação"},
        {"ticker": "PETZ3", "name": "Pet Center", "type": "ação"},
    ]
    
    # ETFs populares
    etfs = [
        {"ticker": "BOVA11", "name": "iShares Ibovespa", "type": "etf"},
        {"ticker": "SMAL11", "name": "iShares Small Cap", "type": "etf"},
        {"ticker": "IVVB11", "name": "iShares S&P 500", "type": "etf"},
        {"ticker": "NASD11", "name": "Nasdaq 100", "type": "etf"},
    ]
    
    return popular_stocks + etfs


# Broker Integration Functions

def set_broker_credentials(
    broker: str,
    api_key: str,
    api_secret: str,
    account_id: Optional[str] = None
):
    """
    Configura credenciais de uma corretora para operações.
    
    Args:
        broker: Nome da corretora ('mercadolivre', 'xp', 'rico', etc.)
        api_key: Chave da API
        api_secret: Segredo da API
        account_id: ID da conta (opcional)
    """
    import os
    from pathlib import Path
    
    # Salvar em arquivo de configuração seguro
    config_path = Path.home() / ".saka" / "brokers.json"
    config_path.parent.mkdir(exist_ok=True)
    
    import json
    config = {}
    if config_path.exists():
        config = json.loads(config_path.read_text())
    
    config[broker] = {
        "api_key": api_key,
        "api_secret": api_secret,
        "account_id": account_id,
        "enabled": True
    }
    
    config_path.write_text(json.dumps(config, indent=2))
    
    return {
        "status": "success",
        "broker": broker,
        "message": f"Credenciais salvas para {broker}"
    }


def execute_b3_order(
    ticker: str,
    side: str,
    quantity: int,
    order_type: str = "MARKET",
    price: Optional[float] = None,
    broker: str = None
) -> Dict:
    """
    Executa uma ordem na B3 via corretora.
    
    Args:
        ticker: Símbolo do ativo (ex: 'PETR4')
        side: 'BUY' (compra) ou 'SELL' (venda)
        quantity: Quantidade de ativos
        order_type: Tipo de ordem ('MARKET', 'LIMIT', 'STOP')
        price: Preço limite (para ordens LIMIT/STOP)
        broker: Nome da corretora (opcional)
    
    Returns:
        Dicionário com resultado da ordem
    
    Example:
        >>> result = execute_b3_order('PETR4', 'BUY', 100, 'MARKET')
        >>> print(result['status'])
        'filled'
    """
    ticker = ticker.upper().strip()
    side = side.upper().strip()
    
    # Validar inputs
    if side not in ["BUY", "SELL"]:
        return {
            "status": "error",
            "message": "Side deve ser 'BUY' ou 'SELL'"
        }
    
    if quantity <= 0:
        return {
            "status": "error",
            "message": "Quantidade deve ser maior que 0"
        }
    
    # Em produção, isso chamaria a API da corretora
    # Por segurança, retornamos simulação
    
    return {
        "status": "simulated",
        "ticker": ticker,
        "side": side,
        "quantity": quantity,
        "order_type": order_type,
        "price": price,
        "broker": broker or "none",
        "order_id": f"B3-{datetime.now().strftime('%Y%m%d%H%M%S')}",
        "timestamp": datetime.now().isoformat(),
        "message": "Configure uma corretora com API para ordens reais"
    }


def get_b3_portfolio(broker: str = None) -> Dict:
    """
    Obtém o portfólio atual do investidor.
    
    Args:
        broker: Nome da corretora
    
    Returns:
        Dicionário com posições do portfólio
    """
    # Em produção, chamaria API da corretora
    return {
        "broker": broker or "none",
        "positions": [],
        "total_value": 0.0,
        "cash": 0.0,
        "timestamp": datetime.now().isoformat(),
        "note": "Configure uma corretora com API para dados reais"
    }


# Função principal para análise de mercado B3
def analyze_b3_market(ticker: str, period: str = "1d") -> Dict:
    """
    Executa análise completa de um ativo B3.
    
    Args:
        ticker: Símbolo do ativo
        period: Período para análise
    
    Returns:
        Relatório completo de análise
    """
    # Obter dados históricos
    historical = get_b3_historical(ticker, period)
    
    if not historical.get("prices"):
        return {
            "ticker": ticker,
            "error": "Dados não disponíveis",
            "suggestion": "Verifique a conexão ou ticker"
        }
    
    prices = historical["prices"]
    
    # Calcular indicadores
    indicators = calculate_b3_indicators(ticker, prices)
    
    # Obter cotação atual
    quote = get_b3_quote(ticker)
    
    # Gerar recomendação
    rsi = indicators.get("rsi_14", 50)
    trend = indicators.get("trend", "LATERAL")
    
    if rsi < 30 and trend == "ALTA":
        recommendation = "COMPRAR - RSI sobrevendido e tendência de alta"
        confidence = 0.8
    elif rsi > 70:
        recommendation = "VENDER - RSI sobrecomprado"
        confidence = 0.7
    elif trend == "ALTA" and rsi < 50:
        recommendation = "COMPRAR - Tendência de alta"
        confidence = 0.6
    elif trend == "BAIXA":
        recommendation = "VENDER - Tendência de baixa"
        confidence = 0.6
    else:
        recommendation = "AGUARDAR - Mercado lateral"
        confidence = 0.5
    
    return {
        "ticker": ticker,
        "quote": quote,
        "indicators": indicators,
        "recommendation": recommendation,
        "confidence": confidence,
        "timestamp": datetime.now().isoformat()
    }


__all__ = [
    "get_b3_quote",
    "get_b3_historical",
    "get_b3_intraday",
    "calculate_b3_indicators",
    "get_b3_stocks_list",
    "set_broker_credentials",
    "execute_b3_order",
    "get_b3_portfolio",
    "analyze_b3_market",
]
