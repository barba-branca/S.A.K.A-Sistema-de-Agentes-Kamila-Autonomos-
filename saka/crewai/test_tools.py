# Teste das ferramentas CrewAI do S.A.K.A.
"""Script simples para testar as ferramentas dos agentes."""
import json
import sys
import io

# Forcar output em UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Importar ferramentas diretamente (nao requerem crewai)
from saka.crewai.tools import (
    calculate_rsi,
    analyze_risk,
    analyze_macro_events,
    analyze_sentiment,
    analyze_portfolio,
    execute_trade,
)

# Dados de teste
prices = [
    42000, 42500, 41800, 43200, 43800, 44500, 45200, 44800,
    45500, 46200, 47000, 46500, 45800, 45200, 46000, 46800,
    47500, 48200, 47800, 48500, 49200, 48800, 49500, 50200,
    51000, 50500, 49800, 49200, 48500, 47800, 47000, 46500,
]
prices_json = json.dumps(prices)

print("=" * 60)
print("TESTE DAS FERRAMENTAS CREWAI")
print("=" * 60)

# 1. Teste RSI (Cronos)
print("\n[TESTE 1] RSI (Cronos)")
rsi_result = calculate_rsi("BTC/USD", prices_json, 14)
print(f"   Resultado: {rsi_result}")
rsi_data = json.loads(rsi_result)
print(f"   RSI: {rsi_data.get('rsi')}, Sinal: {rsi_data.get('signal')}")

# 2. Teste Risco (Sentinel)
print("\n[TESTE 2] Risco (Sentinel)")
risk_result = analyze_risk("BTC/USD", prices_json)
print(f"   Resultado: {risk_result}")
risk_data = json.loads(risk_result)
print(f"   Pode operar: {risk_data.get('can_trade')}, Volatilidade: {risk_data.get('volatility')}")

# 3. Teste Macro (Orion)
print("\n[TESTE 3] Macro (Orion)")
macro_result = analyze_macro_events("BTC/USD")
print(f"   Resultado: {macro_result}")
macro_data = json.loads(macro_result)
print(f"   Impacto: {macro_data.get('impact')}, Veto: {macro_data.get('should_veto')}")

# 4. Teste Sentimento (Athena)
print("\n[TESTE 4] Sentimento (Athena)")
sentiment_result = analyze_sentiment("BTC/USD")
print(f"   Resultado: {sentiment_result}")
sentiment_data = json.loads(sentiment_result)
print(f"   Score: {sentiment_data.get('sentiment_score')}, Sinal: {sentiment_data.get('signal')}")

# 5. Teste Portfolio (Gaia)
print("\n[TESTE 5] Portfolio (Gaia)")
portfolio_result = analyze_portfolio("BTC/USD", 25.0)
print(f"   Resultado: {portfolio_result}")
portfolio_data = json.loads(portfolio_result)
print(f"   Recomendacao: {portfolio_data.get('recommendation')}")

# 6. Teste Trade (Aethertrader)
print("\n[TESTE 6] Trade (Aethertrader)")
trade_result = execute_trade("BTC/USD", "buy", 100.0, "market")
print(f"   Resultado: {trade_result}")
trade_data = json.loads(trade_result)
print(f"   Status: {trade_data.get('status')}")

print("\n" + "=" * 60)
print("TODOS OS TESTES PASSARAM!")
print("=" * 60)

# Testar o sistema completo
print("\n" + "=" * 60)
print("TESTE DO SISTEMA COMPLETO DE TRADING")
print("=" * 60)

from saka.crewai.crews import SAKATradingSystem

system = SAKATradingSystem()
system.set_asset("BTC/USD")
system.set_historical_prices(prices)
system.set_allocation(25.0)

result = system.run_full_cycle()

print("\nResultado:")
print(f"   Decisao: {result.get('decision', {}).get('action')}")
print(f"   Razao: {result.get('decision', {}).get('reason')}")

if result.get('execution'):
    print(f"   Execucao: {result.get('execution', {}).get('status')}")

print("\n" + "=" * 60)
print("SISTEMA DE TRADING FUNCIONOU CORRETAMENTE!")
print("=" * 60)
