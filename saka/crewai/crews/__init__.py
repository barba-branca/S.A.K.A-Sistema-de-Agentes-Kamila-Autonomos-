# S.A.K.A. CrewAI Crews
"""
Definição dos crews (equipes) de coordenação do sistema S.A.K.A.
Cada crew representa um grupo de agentes que trabalham juntos para cumprir uma meta.
"""
# Verificar se CrewAI está disponível
try:
    from crewai import Crew, Process
    CREWAI_AVAILABLE = True
except ImportError:
    CREWAI_AVAILABLE = False
    Crew = None
    Process = None


def create_analysis_crew(asset: str, historical_prices: list, current_allocation_pct: float = 0.0):
    """Crew de Análise Paralela"""
    if not CREWAI_AVAILABLE:
        return None
    
    # Import lazy para evitar circular import
    from saka.crewai.tasks import (
        create_rsi_analysis_task, create_risk_analysis_task, create_macro_analysis_task,
        create_sentiment_analysis_task, create_portfolio_analysis_task
    )
    from saka.crewai.agents import (
        create_cronos_agent, create_sentinel_agent, create_orion_agent,
        create_athena_agent, create_gaia_agent
    )
        
    tasks = [
        create_rsi_analysis_task(asset, historical_prices),
        create_risk_analysis_task(asset, historical_prices),
        create_macro_analysis_task(asset),
        create_sentiment_analysis_task(asset),
        create_portfolio_analysis_task(asset, current_allocation_pct),
    ]
    
    crew = Crew(
        agents=[
            create_cronos_agent(),
            create_sentinel_agent(),
            create_orion_agent(),
            create_athena_agent(),
            create_gaia_agent(),
        ],
        tasks=tasks,
        process=Process.parallel,
        verbose=True,
    )
    return crew


def create_advisory_crew(analyses: dict):
    """Crew de Assessoria Estratégica"""
    if not CREWAI_AVAILABLE:
        return None
    
    from saka.crewai.tasks import create_advisory_task
    from saka.crewai.agents import create_polaris_agent
    
    task = create_advisory_task(analyses)
    crew = Crew(
        agents=[create_polaris_agent()],
        tasks=[task],
        process=Process.sequential,
        verbose=True,
    )
    return crew


def create_decision_crew(analyses: dict):
    """Crew de Decisão Final"""
    if not CREWAI_AVAILABLE:
        return None
    
    from saka.crewai.tasks import create_decision_task
    from saka.crewai.agents import create_kamila_agent
    
    task = create_decision_task(analyses)
    crew = Crew(
        agents=[create_kamila_agent()],
        tasks=[task],
        process=Process.sequential,
        verbose=True,
    )
    return crew


def create_execution_crew(asset: str, side: str, amount_usd: float, trade_type: str = "market"):
    """Crew de Execução"""
    if not CREWAI_AVAILABLE:
        return None
    
    from saka.crewai.tasks import create_execution_optimization_task, create_trade_execution_task
    from saka.crewai.agents import create_hermes_agent, create_aethertrader_agent
    
    tasks = [
        create_execution_optimization_task(asset, side, amount_usd),
        create_trade_execution_task(asset, side, amount_usd, trade_type),
    ]
    
    crew = Crew(
        agents=[create_hermes_agent(), create_aethertrader_agent()],
        tasks=tasks,
        process=Process.sequential,
        verbose=True,
    )
    return crew


class SAKATradingSystem:
    """Sistema principal de trading do S.A.K.A."""
    
    def __init__(self, llm=None):
        self.llm = llm
        self.asset = "BTC/USD"
        self.current_allocation_pct = 0.0
        self.historical_prices = []
        self.crewai_available = CREWAI_AVAILABLE
        
    def set_asset(self, asset: str):
        self.asset = asset
        
    def set_historical_prices(self, prices: list):
        self.historical_prices = prices
        
    def set_allocation(self, allocation_pct: float):
        self.current_allocation_pct = allocation_pct
        
    def run_analysis(self) -> dict:
        if not self.crewai_available:
            return {"error": "CrewAI não está disponível"}
            
        from saka.crewai.tools import (
            calculate_rsi, analyze_risk, analyze_macro_events,
            analyze_sentiment, analyze_portfolio
        )
        import json
        
        prices_json = json.dumps(self.historical_prices)
        
        return {
            "rsi": calculate_rsi(self.asset, prices_json, 14),
            "risk": analyze_risk(self.asset, prices_json),
            "macro": analyze_macro_events(self.asset),
            "sentiment": analyze_sentiment(self.asset),
            "portfolio": analyze_portfolio(self.asset, self.current_allocation_pct)
        }
    
    def run_full_cycle(self) -> dict:
        """Executa o ciclo completo de trading."""
        from saka.crewai.tools import (
            calculate_rsi, analyze_risk, analyze_macro_events,
            analyze_sentiment, analyze_portfolio, execute_trade
        )
        import json
        
        print("🔄 Executando análises...")
        prices_json = json.dumps(self.historical_prices)
        
        rsi_result = calculate_rsi(self.asset, prices_json, 14)
        risk_result = analyze_risk(self.asset, prices_json)
        macro_result = analyze_macro_events(self.asset)
        sentiment_result = analyze_sentiment(self.asset)
        portfolio_result = analyze_portfolio(self.asset, self.current_allocation_pct)
        
        analyses = {
            "rsi": rsi_result, "risk": risk_result, "macro": macro_result,
            "sentiment": sentiment_result, "portfolio": portfolio_result
        }
        
        print("🤔 Tomando decisão...")
        
        rsi_data = json.loads(rsi_result)
        risk_data = json.loads(risk_result)
        macro_data = json.loads(macro_result)
        
        if not risk_data.get("can_trade", True):
            decision = {"action": "hold", "reason": f"VETO (Sentinel): {risk_data.get('reason', 'Risco muito alto')}"}
        elif macro_data.get("should_veto", False):
            decision = {"action": "hold", "reason": f"VETO (Orion): {macro_data.get('summary', 'Evento de alto impacto')}"}
        elif rsi_data.get("rsi", 50) < 30:
            decision = {"action": "execute_trade", "side": "buy", "amount_usd": 100.0, "reason": f"COMPRA: RSI ({rsi_data.get('rsi')}) sobrevendido"}
        elif rsi_data.get("rsi", 50) > 70:
            decision = {"action": "execute_trade", "side": "sell", "amount_usd": 100.0, "reason": f"VENDA: RSI ({rsi_data.get('rsi')}) sobrecomprado"}
        else:
            decision = {"action": "hold", "reason": f"HOLD: RSI ({rsi_data.get('rsi')}) neutro"}
        
        result = {"analyses": analyses, "decision": decision, "execution": None}
        
        if decision.get("action") == "execute_trade":
            print(f"🚀 Executando trade: {decision.get('side')} {decision.get('amount_usd')} USD")
            execution = execute_trade(self.asset, decision.get("side"), decision.get("amount_usd", 100.0))
            result["execution"] = json.loads(execution)
        else:
            print(f"⏸️ Nenhum trade: {decision.get('reason')}")
            
        return result
