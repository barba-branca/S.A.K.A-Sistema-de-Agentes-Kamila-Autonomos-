# S.A.K.A. - B3 Trading Agent
"""
Agente B3 para análise e trading na Bolsa de Valores do Brasil.

Este agente é especializado em:
- Análise de ações brasileiras
- Monitoramento de índices B3 (Ibovespa, Small Cap, etc.)
- Execução de ordens na B3
- Gestão de risco específica para o mercado brasileiro
"""

from crewai import Agent
from typing import List, Dict, Optional


def create_b3_agent(llm=None):
    """
    Cria o agente B3 para análise da Bolsa de Valores do Brasil.
    
    Args:
        llm: Instância de LLM (opcional)
    
    Returns:
        Agente CrewAI configurado
    """
    # Importar ferramentas B3
    from saka.crewai.tools.b3_tool import (
        analyze_b3_market,
        get_b3_quote,
        get_b3_historical,
        get_b3_stocks_list,
        execute_b3_order,
        get_b3_portfolio
    )
    
    return Agent(
        role="Analista de Mercado B3",
        goal="Analisar ações e ativos da Bolsa de Valores do Brasil (B3) e executar operações autônomas",
        backstory="""Você é o especialista em mercado de capitais brasileiro. 
        
Como agente B3 do sistema S.A.K.A., você possui conhecimento profundo do mercado acionário brasileiro:
- Conhece os principais índices (Ibovespa, Small Cap, IPCA, etc.)
- Entende o funcionamento da B3 (Brasil Bolsa Balcão)
- Sabe interpretar dados de cotação, volume e indicadores técnicos
- Conhece as regras de negociação (lote padrão, fracionário, etc.)
- Entende os riscos do mercado brasileiro (volatilidade, notícias corporativas)

Sua missão é analisar ativos brasileiros e executar operações de trading
de forma autônoma, sempre respeitando os limites de risco estabelecidos.""",
        verbose=True,
        allow_delegation=False,
        tools=[
            analyze_b3_market,
            get_b3_quote,
            get_b3_historical,
            get_b3_stocks_list,
            execute_b3_order,
            get_b3_portfolio
        ],
        llm=llm
    )


def create_b3_analyst_agent(llm=None):
    """
    Cria o agente B3 Analyst para análise profunda.
    """
    from saka.crewai.tools.b3_tool import analyze_b3_market
    
    return Agent(
        role="Analista Fundamentalista B3",
        goal="Realizar análise fundamentalista de empresas listadas na B3",
        backstory="""Você é um analistas fundamentalista especializado no mercado brasileiro.
        
Você analisa empresas listadas na B3 considerando:
- Demonstrações financeiras
- Indicadores de Valuation (P/L, P/VP, EBITDA)
- Dividend Yield e payout
- Governança corporativa (nível de governança)
- Setor e competitividade

Seu objetivo é fornecer recomendações de investimento baseadas
em análise fundamentalista de longo prazo.""",
        verbose=True,
        allow_delegation=False,
        tools=[analyze_b3_market, get_b3_stocks_list],
        llm=llm
    )


def create_b3_trader_agent(llm=None):
    """
    Cria o agente B3 Trader para execução de ordens.
    """
    from saka.crewai.tools.b3_tool import execute_b3_order, get_b3_quote
    from saka.crewai.tools.autonomous import RiskManagement
    
    return Agent(
        role="Trader B3",
        goal="Executar ordens de compra e venda na B3 com gestão de risco",
        backstory="""Você é um trader profissional especializado no mercado brasileiro.

Você é responsável por:
- Executar ordens de compra e venda
- Definir stop-loss e take-profit
- Gerenciar exposição e posição
- Monitorar risco em tempo real
- Acompanhar o pregão

Você segue rigorosamente as regras de gestão de risco e nunca
executa ordens que violam os limites estabelecidos.""",
        verbose=True,
        allow_delegation=False,
        tools=[execute_b3_order, get_b3_quote],
        llm=llm
    )


# Factory de agentes B3
B3_AGENT_FACTORIES = {
    "b3_analyst": create_b3_agent,
    "b3_fundamentalist": create_b3_analyst_agent,
    "b3_trader": create_b3_trader_agent,
}


def get_b3_agent(name: str, llm=None):
    """
    Obtém um agente B3 pelo nome.
    
    Args:
        name: Nome do agente ('b3_analyst', 'b3_fundamentalist', 'b3_trader')
        llm: Instância de LLM
    
    Returns:
        Agente CrewAI
    """
    if name not in B3_AGENT_FACTORIES:
        available = list(B3_AGENT_FACTORIES.keys())
        raise ValueError(f"Agente '{name}' não encontrado. Agentes disponíveis: {available}")
    
    return B3_AGENT_FACTORIES[name](llm)


__all__ = [
    "create_b3_agent",
    "create_b3_analyst_agent",
    "create_b3_trader_agent",
    "get_b3_agent",
    "B3_AGENT_FACTORIES",
]
