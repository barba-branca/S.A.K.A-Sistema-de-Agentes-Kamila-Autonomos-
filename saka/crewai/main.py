# S.A.K.A. CrewAI Main Entry Point
"""
Ponto de entrada principal para o sistema S.A.K.A. com CrewAI.

Este arquivo demonstra como usar o sistema de agentes CrewAI do S.A.K.A.
Para executar o sistema completo, você precisará de:
    - Python 3.9+
    - Dependências do CrewAI instaladas (ver requirements.txt)
    - Uma chave de API LLM configurada (OpenAI, Anthropic, etc.)

Exemplo de uso:
    python -m saka.crewai.main
"""
import os
import json
from typing import List, Optional

# Tentar importar CrewAI - verificar dependências
try:
    from crewai import Agent, Task, Crew
    from crewai.llm import LLM
    CREWAI_AVAILABLE = True
except ImportError:
    CREWAI_AVAILABLE = False
    print("⚠️ CrewAI não está instalado. Execute: pip install crewai crewai-tools")

from saka.crewai.crews import SAKATradingSystem
from saka.crewai.tools import (
    calculate_rsi,
    analyze_risk,
    analyze_macro_events,
    analyze_sentiment,
    execute_trade,
    analyze_portfolio,
)


def load_sample_prices() -> List[float]:
    """
    Carrega preços históricos de exemplo para testing.
    Em produção, isso viria de uma API de dados de mercado.
    """
    # Preços simulados de BTC/USD
    return [
        42000, 42500, 41800, 43200, 43800, 44500, 45200, 44800,
        45500, 46200, 47000, 46500, 45800, 45200, 46000, 46800,
        47500, 48200, 47800, 48500, 49200, 48800, 49500, 50200,
        51000, 50500, 49800, 49200, 48500, 47800, 47000, 46500,
    ]


def demo_tools():
    """
    Demonstração das ferramentas individuais dos agentes.
    Executa cada ferramenta separadamente para mostrar suas capacidades.
    """
    print("\n" + "="*60)
    print("🔧 DEMONSTRAÇÃO DE FERRAMENTAS")
    print("="*60)
    
    prices = load_sample_prices()
    prices_json = json.dumps(prices)
    
    # 1. RSI (Cronos)
    print("\n📊 Cronos - Análise de RSI")
    rsi_result = calculate_rsi("BTC/USD", prices_json, 14)
    print(f"   Resultado: {rsi_result}")
    
    # 2. Risco (Sentinel)
    print("\n🛡️ Sentinel - Análise de Risco")
    risk_result = analyze_risk("BTC/USD", prices_json)
    print(f"   Resultado: {risk_result}")
    
    # 3. Macro (Orion)
    print("\n🌍 Orion - Análise Macroeconômica")
    macro_result = analyze_macro_events("BTC/USD")
    print(f"   Resultado: {macro_result}")
    
    # 4. Sentimento (Athena)
    print("\n📰 Athena - Análise de Sentimento")
    sentiment_result = analyze_sentiment("BTC/USD")
    print(f"   Resultado: {sentiment_result}")
    
    # 5. Portfolio (Gaia)
    print("\n🌱 Gaia - Análise de Portfolio")
    portfolio_result = analyze_portfolio("BTC/USD", 25.0)
    print(f"   Resultado: {portfolio_result}")
    
    # 6. Trade (Aethertrader)
    print("\n💰 Aethertrader - Execução de Trade")
    trade_result = execute_trade("BTC/USD", "buy", 100.0, "market")
    print(f"   Resultado: {trade_result}")


def demo_trading_cycle():
    """
    Demonstração do ciclo completo de trading.
    """
    print("\n" + "="*60)
    print("🚀 DEMONSTRAÇÃO DO CICLO COMPLETO DE TRADING")
    print("="*60)
    
    if not CREWAI_AVAILABLE:
        print("\n⚠️ CrewAI não está disponível. Execute: pip install crewai crewai-tools")
        print("\nDemonstrando apenas ferramentas (modo offline):")
        demo_tools()
        return
    
    # Configurar o sistema
    system = SAKATradingSystem()
    system.set_asset("BTC/USD")
    system.set_historical_prices(load_sample_prices())
    system.set_allocation(25.0)
    
    try:
        # Executar ciclo completo
        print("\nIniciando ciclo de trading...")
        result = system.run_full_cycle()
        
        print("\n" + "="*60)
        print("📋 RESULTADO DO CICLO")
        print("="*60)
        
        # Mostrar decisão
        decision = result.get("decision", {})
        print(f"\n🎯 Decisão: {decision.get('action', 'unknown')}")
        print(f"   Razão: {decision.get('reason', 'N/A')}")
        
        if decision.get("side"):
            print(f"   Lado: {decision.get('side')}")
            print(f"   Valor: ${decision.get('amount_usd', 0):.2f}")
        
        # Mostrar execução
        execution = result.get("execution")
        if execution:
            print(f"\n✅ Execução:")
            print(f"   Status: {execution.get('status')}")
            print(f"   Trade ID: {execution.get('trade_id')}")
            print(f"   Preço: ${execution.get('executed_price', 0):,.2f}")
        
    except Exception as e:
        print(f"\n❌ Erro ao executar ciclo de trading: {e}")
        print("\nIsso pode acontecer se:")
        print("  1. CrewAI não estiver instalado corretamente")
        print("  2. Nenhuma chave de API LLM estiver configurada")
        print("  3. Houver problemas de conectividade")


def check_dependencies():
    """
    Verifica se todas as dependências estão instaladas.
    """
    print("\n" + "="*60)
    print("🔍 VERIFICAÇÃO DE DEPENDÊNCIAS")
    print("="*60)
    
    deps = {
        "crewai": CREWAI_AVAILABLE,
        "crewai_tools": False,
        "langchain": False,
        "langchain_openai": False,
    }
    
    for dep, installed in deps.items():
        status = "✅" if installed else "❌"
        print(f"   {status} {dep}")
    
    if not CREWAI_AVAILABLE:
        print("\n⚠️ Para usar o sistema completo, instale as dependências:")
        print("   pip install crewai crewai-tools")
        print("   pip install langchain langchain-openai")
    
    # Verificar chave de API
    api_key = os.getenv("OPENAI_API_KEY") or os.getenv("ANTHROPIC_API_KEY")
    if api_key:
        print(f"\n   ✅ Chave de API encontrada")
    else:
        print(f"\n   ⚠️ Nenhuma chave de API LLM encontrada")
        print("   Configure OPENAI_API_KEY ou ANTHROPIC_API_KEY")


def main():
    """
    Função principal - ponto de entrada do módulo.
    """
    print("\n" + "="*60)
    print("🤖 S.A.K.A. - Sistema de Agentes Kamila Autônomos")
    print("   Implementação com CrewAI")
    print("="*60)
    
    # Verificar dependências
    check_dependencies()
    
    # Demonstrar ferramentas (sempre funciona)
    demo_tools()
    
    # Demonstrar ciclo completo (requer CrewAI)
    demo_trading_cycle()
    
    print("\n" + "="*60)
    print("✅ Demonstração concluída!")
    print("="*60)


if __name__ == "__main__":
    main()
