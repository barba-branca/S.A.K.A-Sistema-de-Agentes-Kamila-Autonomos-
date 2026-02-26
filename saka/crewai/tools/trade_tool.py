"""
Ferramenta do Aethertrader — Execução de Trades.
Lógica extraída de saka/agents/aethertrader_manager/main.py

Pode ser usada com ou sem CrewAI.
"""
import json
import uuid
import datetime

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


@tool("execute_trade")
def execute_trade(asset: str, side: str, amount_usd: float, trade_type: str = "market") -> str:
    """
    Executa uma ordem de compra ou venda no mercado.
    Em produção, isso se conectaria à API da exchange (ex: Binance).
    Atualmente simula a execução e retorna um recibo.

    Args:
        asset: Símbolo do ativo, ex: 'BTC/USD'
        side: Lado da operação — 'buy' ou 'sell'
        amount_usd: Valor em USD da operação
        trade_type: Tipo de ordem — 'market' ou 'limit' (padrão: 'market')
    """
    if side not in ("buy", "sell"):
        return json.dumps({"error": f"Lado inválido: '{side}'. Use 'buy' ou 'sell'."})

    if amount_usd <= 0:
        return json.dumps({"error": "O valor da operação deve ser positivo."})

    # Simulação de preço de execução
    simulated_prices = {
        "BTC/USD": 67500.00,
        "ETH/USD": 3450.00,
        "SOL/USD": 145.50,
    }
    executed_price = simulated_prices.get(asset, 50000.00)

    receipt = {
        "trade_id": str(uuid.uuid4()),
        "status": "success",
        "asset": asset,
        "side": side,
        "trade_type": trade_type,
        "executed_price": executed_price,
        "amount_usd": amount_usd,
        "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "message": f"Ordem de {side.upper()} executada com sucesso: {amount_usd} USD de {asset} @ ${executed_price:,.2f}"
    }
    return json.dumps(receipt)
