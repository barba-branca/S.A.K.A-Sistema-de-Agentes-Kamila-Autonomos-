# S.A.K.A. CrewAI Tasks
"""
Definição de todas as tarefas especializadas do sistema S.A.K.A.
Cada tarefa representa uma ação específica que um agente pode executar.
"""
# Verificar se CrewAI está disponível
try:
    from crewai import Task
    CREWAI_AVAILABLE = True
except ImportError:
    CREWAI_AVAILABLE = False
    Task = None

from saka.crewai.agents import (
    create_cronos_agent,
    create_sentinel_agent,
    create_orion_agent,
    create_athena_agent,
    create_gaia_agent,
    create_hermes_agent,
    create_polaris_agent,
    create_aethertrader_agent,
    create_kamila_agent,
)


def create_rsi_analysis_task(asset: str, historical_prices: list):
    """
    Tarefa de Análise de RSI
    Cronos calcula o RSI para identificar condições de sobrecompra/sobrevenda.
    """
    if not CREWAI_AVAILABLE:
        return None
        
    cronos = create_cronos_agent()
    prices_json = str(historical_prices)
    
    return Task(
        description=f"""
        Calcule o RSI (Índice de Força Relativa) de 14 períodos para o ativo {asset}.
        
        Utilize os seguintes preços históricos (em formato JSON):
        {prices_json[:500]}...
        
        Interprete o resultado:
        - RSI < 30: Ativo sobrevendido (sinal de COMPRA)
        - RSI > 70: Ativo sobrecomprado (sinal de VENDA)
        - RSI entre 30 e 70: Sem sinal claro
        
        Retorne o valor do RSI e sua interpretação.
        """,
        agent=cronos,
        expected_output="Um JSON contendo o valor do RSI, o sinal (buy/sell/hold) e uma interpretação detalhada.",
    )


def create_risk_analysis_task(asset: str, historical_prices: list):
    """
    Tarefa de Análise de Risco
    Sentinel analisa a volatilidade para determinar se é seguro operar.
    """
    if not CREWAI_AVAILABLE:
        return None
        
    sentinel = create_sentinel_agent()
    prices_json = str(historical_prices)
    
    return Task(
        description=f"""
        Analise o risco do ativo {asset} calculando a volatilidade dos preços históricos.
        
        Utilize os seguintes preços históricos (em formato JSON):
        {prices_json[:500]}...
        
        Calcule:
        - Volatilidade (desvio padrão dos retornos)
        - Nível de risco (0 a 1)
        - Se é seguro operar (can_trade)
        
        O limite de volatilidade é 5% (0.05). Se a volatilidade for maior que isso,
        a operação deve ser bloqueada.
        
        Retorne os resultados em formato JSON.
        """,
        agent=sentinel,
        expected_output="Um JSON contendo o nível de risco, volatilidade, e se é permitido operar.",
    )


def create_macro_analysis_task(asset: str):
    """
    Tarefa de Análise Macroeconômica
    Orion analisa eventos macroeconômicos que podem impactar o mercado.
    """
    if not CREWAI_AVAILABLE:
        return None
        
    orion = create_orion_agent()
    
    return Task(
        description=f"""
        Analise o calendário macroeconômico em busca de eventos de alto impacto
        que possam afetar a negociação do ativo {asset}.
        
        Verifique eventos como:
        - Relatórios de CPI (Índice de Preços ao Consumidor)
        - Decisões de política monetária do Fed
        - Dados de emprego (NFP)
        - Discurso de chefes do Fed
        
        Retorne:
        - Nível de impacto (high/medium/low)
        - Nome do evento se houver
        - Resumo da análise
        - Se deve vetar a operação
        """,
        agent=orion,
        expected_output="Um JSON contendo o impacto macroeconômico e recomendação de veto.",
    )


def create_sentiment_analysis_task(asset: str):
    """
    Tarefa de Análise de Sentimento
    Athena analisa o sentimento do mercado via notícias e redes sociais.
    """
    if not CREWAI_AVAILABLE:
        return None
        
    athena = create_athena_agent()
    
    return Task(
        description=f"""
        Analise o sentimento de mercado para o ativo {asset}.
        
        Varra fontes como:
        - Twitter/X
        - Reddit (r/cryptocurrency, r/Bitcoin)
        - NewsAPI
        - Fóruns especializados
        
        Classifique o sentimento como:
        - Positivo (> 0.3): Mercado otimista
        - Negativo (< -0.3): Mercado pessimista
        - Neutro: Sem tendência clara
        
        Retorne o score de sentimento (-1 a 1), o sinal e a confiança.
        """,
        agent=athena,
        expected_output="Um JSON contendo score de sentimento, sinal e confiança.",
    )


def create_portfolio_analysis_task(asset: str, current_allocation_pct: float = 0.0):
    """
    Tarefa de Análise de Portfolio
    Gaia analisa a diversificação e recomendações de alocação.
    """
    if not CREWAI_AVAILABLE:
        return None
        
    gaia = create_gaia_agent()
    
    return Task(
        description=f"""
        Analise a diversificação do portfólio para o ativo {asset}.
        
        A alocação atual é de {current_allocation_pct}%.
        
        Verifique os limites de diversificação:
        - BTC/USD: máximo 40%
        - ETH/USD: máximo 25%
        - SOL/USD: máximo 15%
        - Outros: máximo 10%
        
        Determine se o ativo está:
        - Sobrexposto (recommend: reduce)
        - Abaixo do ideal (recommend: increase)
        - Adequado (recommend: maintain)
        
        Retorne a recomendação e justificativa.
        """,
        agent=gaia,
        expected_output="Um JSON contendo recomendação, alocação atual, máxima e justificativa.",
    )


def create_execution_optimization_task(asset: str, side: str, amount_usd: float):
    """
    Tarefa de Otimização de Execução
    Hermes otimiza a execução do trade para minimizar slippage.
    """
    if not CREWAI_AVAILABLE:
        return None
        
    hermes = create_hermes_agent()
    
    return Task(
        description=f"""
        Otimize a execução de uma ordem para {side} {amount_usd} USD do ativo {asset}.
        
        Considere:
        - Tipo de ordem mais adequado (market, limit, stop-loss)
        - Tamanho da ordem vs liquidez do mercado
        - Slippage esperado
        - Melhores práticas de execução
        
        Para ordens grandes, considere dividir em tranches (TWAP, VWAP).
        
        Retorne a estratégia de execução recomendada.
        """,
        agent=hermes,
        expected_output="Uma recomendação de estratégia de execução com justificativa.",
    )


def create_trade_execution_task(asset: str, side: str, amount_usd: float, trade_type: str = "market"):
    """
    Tarefa de Execução de Trade
    Aethertrader executa a ordem no mercado.
    """
    if not CREWAI_AVAILABLE:
        return None
        
    aethertrader = create_aethertrader_agent()
    
    return Task(
        description=f"""
        Execute uma ordem de {side} para o ativo {asset}.
        
        Parâmetros:
        - Ativo: {asset}
        - Lado: {side}
        - Valor: {amount_usd} USD
        - Tipo de ordem: {trade_type}
        
        Execute a ordem e retorne um recibo de execução contendo:
        - trade_id
        - status (success/failed)
        - preço executado
        - timestamp
        """,
        agent=aethertrader,
        expected_output="Um recibo de execução em formato JSON.",
    )


def create_advisory_task(analyses: dict):
    """
    Tarefa de Assessoria Estratégica
    Polaris fornece validação estratégica antes de decisões importantes.
    """
    if not CREWAI_AVAILABLE:
        return None
        
    polaris = create_polaris_agent()
    
    return Task(
        description=f"""
        Você é o conselheiro estratégico da Kamila. Analise as seguintes informações
        de todos os agentes e forneça sua recomendação:
        
        --- Análise de Risco (Sentinel) ---
        {analyses.get('risk', 'Aguardando análise...')}
        
        --- Análise Técnica (Cronos - RSI) ---
        {analyses.get('rsi', 'Aguardando análise...')}
        
        --- Análise Macroeconômica (Orion) ---
        {analyses.get('macro', 'Aguardando análise...')}
        
        --- Análise de Sentimento (Athena) ---
        {analyses.get('sentiment', 'Aguardando análise...')}
        
        --- Análise de Portfolio (Gaia) ---
        {analyses.get('portfolio', 'Aguardando análise...')}
        
        Com base em todas essas análises, forneça:
        1. Uma avaliação geral do momento
        2. Recomendação (buy/sell/hold)
        3. Justificativa resumida
        4. Riscos a considerar
        """,
        agent=polaris,
        expected_output="Uma recomendação estratégica com justificativa.",
    )


def create_decision_task(analyses: dict):
    """
    Tarefa de Decisão Final
    Kamila toma a decisão final de trading.
    """
    if not CREWAI_AVAILABLE:
        return None
        
    kamila = create_kamila_agent()
    
    # Formatando as análises para o prompt
    risk_info = analyses.get('risk', 'Aguardando análise de risco...')
    rsi_info = analyses.get('rsi', 'Aguardando análise técnica...')
    macro_info = analyses.get('macro', 'Aguardando análise macroeconômica...')
    sentiment_info = analyses.get('sentiment', 'Aguardando análise de sentimento...')
    portfolio_info = analyses.get('portfolio', 'Aguardando análise de portfolio...')
    
    return Task(
        description=f"""
        Você é Kamila, a CEO do sistema S.A.K.A. É hora de tomar a decisão final de trading.
        
        Considere todas as análises abaixo:
        
        === ANÁLISE DE RISCO (Sentinel) ===
        {risk_info}
        
        === ANÁLISE TÉCNICA (Cronos - RSI) ===
        {rsi_info}
        
        === ANÁLISE MACROECONÔMICA (Orion) ===
        {macro_info}
        
        === ANÁLISE DE SENTIMENTO (Athena) ===
        {sentiment_info}
        
        === ANÁLISE DE PORTFÓLIO (Gaia) ===
        {portfolio_info}
        
        Regras de decisão:
        1. Se Sentinel vetou (can_trade=False): HOLD
        2. Se Orion detectou evento de alto impacto: HOLD
        3. Se RSI < 30: sinal de COMPRA
        4. Se RSI > 70: sinal de VENDA
        5. Considere o sentimento: positivo reforça compra, negativo reforça venda
        6. Verifique diversificação antes de comprar
        
        Retorne sua decisão final contendo:
        - action: 'execute_trade' ou 'hold'
        - side: 'buy', 'sell' ou null
        - amount_usd: valor recomendado (padrão 100 USD)
        - reason: justificativa detalhada
        """,
        agent=kamila,
        expected_output="Uma decisão final de trading em formato JSON.",
    )


# Factory de tarefas para uso rápido
def create_analysis_tasks(asset: str, historical_prices: list, current_allocation_pct: float = 0.0):
    """
    Cria todas as tarefas de análise em paralelo.
    Retorna um dicionário com as tarefas.
    """
    return {
        "rsi": create_rsi_analysis_task(asset, historical_prices),
        "risk": create_risk_analysis_task(asset, historical_prices),
        "macro": create_macro_analysis_task(asset),
        "sentiment": create_sentiment_analysis_task(asset),
        "portfolio": create_portfolio_analysis_task(asset, current_allocation_pct),
    }
