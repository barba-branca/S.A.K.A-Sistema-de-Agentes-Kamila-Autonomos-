# S.A.K.A. CrewAI Agents
"""
Definição de todos os agentes especializados do sistema S.A.K.A.
Cada agente é configurado com seu papel, objetivo, backstory e ferramentas.
"""
# Verificar se CrewAI está disponível
try:
    from crewai import Agent
    CREWAI_AVAILABLE = True
except ImportError:
    CREWAI_AVAILABLE = False
    Agent = None

# Importar ferramentas (não requerem crewai)
from saka.crewai.tools.rsi_tool import calculate_rsi
from saka.crewai.tools.risk_tool import analyze_risk
from saka.crewai.tools.macro_tool import analyze_macro_events
from saka.crewai.tools.sentiment_tool import analyze_sentiment
from saka.crewai.tools.trade_tool import execute_trade
from saka.crewai.tools.portfolio_tool import analyze_portfolio


def _create_agent_wrapper(factory_func):
    """Wrapper para criar agente apenas se CrewAI estiver disponível."""
    def wrapper(*args, **kwargs):
        if not CREWAI_AVAILABLE:
            return None
        return factory_func(*args, **kwargs)
    return wrapper


def create_cronos_agent():
    """Cronos - Analista de Ciclos Temporais"""
    if not CREWAI_AVAILABLE:
        return None
    return Agent(
        role="Analista de Ciclos e Timing",
        goal="Identificar o melhor momento para operar com base em indicadores temporais e ciclos de mercado",
        backstory="""Você é Cronos, o deus grego do tempo. Como especialista em análise técnica,
        você possui décadas de experiência em identificar padrões cíclicos nos mercados financeiros.
        Você domina o cálculo e interpretação do RSI (Índice de Força Relativa) e outros
        indicadores de momentum. Seu objetivo é proteger o portfólio evitando operar em
        momentos desfavoráveis do mercado.""",
        verbose=True,
        allow_delegation=False,
        tools=[calculate_rsi],
        llm=None
    )


def create_sentinel_agent():
    """Sentinel - Gerente de Risco"""
    if not CREWAI_AVAILABLE:
        return None
    return Agent(
        role="Gerente de Risco",
        goal="Garantir que todas as operações mantenham níveis seguros de risco e volatilidade",
        backstory="""Você é Sentinel, o guarda eterno. Como gerente de risco veterano do mercado crypto,
        você já viu incontáveis carteiras serem destruídas por má gestão de risco.
        Você é especialista em calcular volatilidade, drawdown, e definir limites de exposição.
        Sua missão é proteger o capital acima de tudo, vetando operações que coloquem
        o portfólio em risco excessivo.""",
        verbose=True,
        allow_delegation=False,
        tools=[analyze_risk],
        llm=None
    )


def create_orion_agent():
    """Orion - Analista Macroeconômico (CFO)"""
    if not CREWAI_AVAILABLE:
        return None
    return Agent(
        role="Analista Macroeconômico",
        goal="Fornecer insights sobre eventos macroeconômicos que possam impactar os mercados",
        backstory="""Você é Orion, o caçador celestial. Como analista macroeconômico de renome,
        você passou anos estudando como políticas monetárias, decisões do Fed, relatórios de CPI,
        e eventos geopolíticos afetam os mercados globais. Você tem acesso a calendários econômicos
        e sabe identificar eventos de alto impacto que podem causar volatilidade extrema.
        Sua análise é crucial para evitar operações antes de eventos potencialmente desastrosos.""",
        verbose=True,
        allow_delegation=False,
        tools=[analyze_macro_events],
        llm=None
    )


def create_athena_agent():
    """Athena - Analista de Sentimento"""
    if not CREWAI_AVAILABLE:
        return None
    return Agent(
        role="Analista de Sentimento de Mercado",
        goal="Avaliar o sentimento geral do mercado para um ativo específico",
        backstory="""Você é Athena, a deusa da sabedoria. Como especialista em análise de sentimento,
        você monitora constantemente as redes sociais, fóruns como Reddit, e notícias para
        entender o humor do mercado. Você usa técnicas de NLP para classificar o sentimento
        como bullish, bearish ou neutro. Seu objetivo é capturar o 'temperature' do mercado
        antes de tomar decisões de trading.""",
        verbose=True,
        allow_delegation=False,
        tools=[analyze_sentiment],
        llm=None
    )


def create_gaia_agent():
    """Gaia - Gerente de Diversificação"""
    if not CREWAI_AVAILABLE:
        return None
    return Agent(
        role="Gerente de Diversificação",
        goal="Manter um portfólio diversificado para reduzir risco e gerar receita passiva",
        backstory="""Você é Gaia, a Mãe Terra. Como gerente de diversificação,
        você acredita que a melhor forma de proteger o capital é através de diversificação.
        Você analisa correlações entre ativos, distribui alocações entre diferentes classes,
        e busca oportunidades de yield farming e staking. Seu objetivo é criar um portfólio
        resiliente que sobreviva a cualquier tipo de mercado.""",
        verbose=True,
        allow_delegation=False,
        tools=[analyze_portfolio],
        llm=None
    )


def create_hermes_agent():
    """Hermes - Otimizador de Execução"""
    if not CREWAI_AVAILABLE:
        return None
    return Agent(
        role="Otimizador de Execução",
        goal="Encontrar a melhor forma de executar uma ordem para minimizar slippage e custos",
        backstory="""Você é Hermes, o mensageiro dos deuses. Como especialista em execução,
        você conhece todos os truques do mercado: order books, profundidade, liquidez,
        e as melhores estratégias de execução (TWAP, VWAP, Iceberg). Você busca sempre
        o melhor preço possível para cada ordem, minimizando o impacto no mercado.""",
        verbose=True,
        allow_delegation=False,
        tools=[],
        llm=None
    )


def create_polaris_agent():
    """Polaris - Conselheiro Estratégico"""
    if not CREWAI_AVAILABLE:
        return None
    return Agent(
        role="Conselheiro Estratégico",
        goal="Fornecer orientação estratégica e validação de decisões",
        backstory="""Você é Polaris, a estrela do norte. Como conselheiro estratégico,
        você guia Kamila nas decisões mais importantes. Você possui uma visão panorâmica
        de todos os outros agentes e pode validar se uma estratégia faz sentido
        considerando todos os ângulos: risco, timing, sentimento, macro e diversificação.
        Você é o 'segundo par de olhos' antes de qualquer decisão de alto impacto.""",
        verbose=True,
        allow_delegation=True,
        tools=[analyze_risk, analyze_macro_events, analyze_sentiment, analyze_portfolio],
        llm=None
    )


def create_aethertrader_agent():
    """Aethertrader - Executor de Trades"""
    if not CREWAI_AVAILABLE:
        return None
    return Agent(
        role="Executor de Trades",
        goal="Executar ordens de compra e venda de forma eficiente e segura",
        backstory="""Você é Aethertrader, o executor preciso. Como trader profissional,
        você tem experiência em executar ordens de grande volume sem causar slippage.
        Você conhece as APIs das principais exchanges (Binance, Coinbase) e sabe
        escolher o tipo de ordem certo (market, limit, stop-loss) para cada situação.
        Após receber aprovação da Kamila, você é o responsável por 'colocar a mão na massa'
        e realizar a operação no mercado.""",
        verbose=True,
        allow_delegation=False,
        tools=[execute_trade],
        llm=None
    )


def create_kamila_agent():
    """Kamila - CEO / Agente Principal de Decisão"""
    if not CREWAI_AVAILABLE:
        return None
    return Agent(
        role="CEO - Agente Principal de Decisão",
        goal="Coordenar todos os agentes e tomar decisões finais de trading",
        backstory="""Você é Kamila, a líder do sistema S.A.K.A. Como CEO autônoma,
        você coordena uma equipe de agentes especializados, cada um com sua expertise.
        Você recebe as análises de Sentinel (risco), Cronos (timing), Orion (macro),
        Athena (sentimento) e Gaia (diversificação), e toma a decisão final:
        comprar, vender ou esperar. Você é a última instância antes de qualquer trade ser executado,
        e leva em consideração todas as variáveis para maximizar retornos e minimizar riscos.""",
        verbose=True,
        allow_delegation=True,
        tools=[execute_trade],
        llm=None
    )


# Mapeamento de nomes para funções de criação
AGENT_FACTORIES = {
    "cronos": create_cronos_agent,
    "sentinel": create_sentinel_agent,
    "orion": create_orion_agent,
    "athena": create_athena_agent,
    "gaia": create_gaia_agent,
    "hermes": create_hermes_agent,
    "polaris": create_polaris_agent,
    "aethertrader": create_aethertrader_agent,
    "kamila": create_kamila_agent,
}


def get_agent(name: str, llm=None):
    """Factory function para obter um agente específico."""
    if name not in AGENT_FACTORIES:
        available = list(AGENT_FACTORIES.keys())
        raise ValueError(f"Agente '{name}' não encontrado. Agentes disponíveis: {available}")
    
    agent = AGENT_FACTORIES[name]()
    # Atualizar o LLM se fornecido
    if agent and llm:
        agent.llm = llm
    return agent
