# S.A.K.A. - B3 Trading System
"""
Sistema de Trading para a B3 (Bolsa de Valores do Brasil).

Este módulo fornece:
- Sistema de trading autônomo para o mercado brasileiro
- Integração com dados B3
- Gestão de risco específica para ações brasileiras
- Suporte a múltiplas corretoras

支持的操作:
- Ações (PETR4, VALE3, ITUB4, etc.)
- ETFs (BOVA11, SMAL11, IVVB11, etc.)
- Frações e lotes

Exemplo de uso:
    from saka.crewai.b3 import B3TradingSystem
    
    # Criar sistema
    system = B3TradingSystem()
    
    # Adicionar ativos à watchlist
    system.add_watchlist(["PETR4", "VALE3", "ITUB4", "BBDC4"])
    
    # Configurar estratégia
    system.set_strategy("rsi")
    
    # Iniciar modo autônomo
    system.start_autonomous(interval_minutes=15)
"""

from typing import Dict, List, Optional
from datetime import datetime
import json
from pathlib import Path

# Importar componentes
from saka.crewai.tools.b3_tool import (
    analyze_b3_market,
    get_b3_quote,
    get_b3_historical,
    get_b3_stocks_list,
    execute_b3_order,
    get_b3_portfolio,
    __version__ as b3_tool_version
)

from saka.crewai.tools.autonomous import (
    AutonomousTrader,
    RiskManagement,
    MarketStatus,
    OrderSide,
    create_autonomous_trader,
    __version__ as autonomous_version
)

# Versão do módulo
__version__ = "1.0.0-B3"


class B3TradingSystem:
    """
    Sistema de Trading para a B3.
    
    Gerencia:
    - Análise de ativos B3
    - Execução autônoma de ordens
    - Gestão de risco
    - Monitoramento de mercado
    """
    
    def __init__(self, config: Dict = None):
        self.config = config or {}
        
        # Criar trader autônomo
        self.trader = create_autonomous_trader(
            watchlist=self.config.get("watchlist", []),
            strategy=self.config.get("strategy", "rsi"),
            max_daily_loss=self.config.get("max_daily_loss", 2000.0),
            max_position=self.config.get("max_position", 10000.0)
        )
        
        # Estado
        self.is_running = False
        self.start_time = None
        
        # Histórico de operações
        self.operation_log: List[Dict] = []
        
    def add_watchlist(self, tickers: List[str]):
        """
        Adiciona ativos à watchlist.
        
        Args:
            tickers: Lista de símbolos (ex: ['PETR4', 'VALE3'])
        """
        for ticker in tickers:
            self.trader.add_to_watchlist(ticker.upper())
            
    def remove_from_watchlist(self, ticker: str):
        """Remove ativo da watchlist."""
        self.trader.remove_from_watchlist(ticker.upper())
        
    def set_strategy(self, strategy: str):
        """
        Define estratégia de trading.
        
        Args:
            strategy: 'rsi', 'trend', 'mean', 'breakout', 'custom'
        """
        self.trader.strategy = strategy
        
    def set_risk_limits(
        self,
        max_daily_loss: float = 2000.0,
        max_position: float = 10000.0,
        max_exposure: float = 5000.0,
        stop_loss: float = 2.0
    ):
        """
        Define limites de risco.
        
        Args:
            max_daily_loss: Perda máxima diária (R$)
            max_position: Posição máxima por ativo (R$)
            max_exposure: Exposição máxima por ativo (R$)
            stop_loss: Stop-loss padrão (%)
        """
        self.trader.risk_manager.max_daily_loss = max_daily_loss
        self.trader.risk_manager.max_position_size = max_position
        self.trader.risk_manager.max_exposure_per_asset = max_exposure
        self.trader.risk_manager.default_stop_loss = stop_loss
        
    def set_alert_callback(self, callback):
        """Define callback para alertas."""
        self.trader.set_alert_callback(callback)
        
    def set_order_callback(self, callback):
        """Define callback para ordens."""
        self.trader.set_order_callback(callback)
        
    def analyze_asset(self, ticker: str) -> Dict:
        """
        Analisa um ativo específico.
        
        Args:
            ticker: Símbolo do ativo
        
        Returns:
            Resultado da análise
        """
        return analyze_b3_market(ticker)
        
    def analyze_watchlist(self) -> List[Dict]:
        """
        Analisa todos os ativos na watchlist.
        
        Returns:
            Lista de resultados de análise
        """
        results = []
        for ticker in self.trader.watchlist:
            try:
                result = self.analyze_asset(ticker)
                results.append(result)
            except Exception as e:
                results.append({
                    "ticker": ticker,
                    "error": str(e)
                })
        return results
        
    def execute_order(
        self,
        ticker: str,
        side: str,
        quantity: int,
        order_type: str = "MARKET",
        price: Optional[float] = None
    ) -> Dict:
        """
        Executa uma ordem.
        
        Args:
            ticker: Símbolo do ativo
            side: 'BUY' ou 'SELL'
            quantity: Quantidade
            order_type: Tipo de ordem
            price: Preço (para ordens limite)
        
        Returns:
            Resultado da execução
        """
        order_side = OrderSide.BUY if side.upper() == "BUY" else OrderSide.SELL
        
        result = self.trader.execute_order(
            ticker=ticker,
            side=order_side,
            quantity=quantity,
            order_type=order_type
        )
        
        # Registrar no log
        self.operation_log.append({
            "timestamp": datetime.now().isoformat(),
            "ticker": ticker,
            "side": side,
            "quantity": quantity,
            "result": result
        })
        
        return result
        
    def get_quote(self, ticker: str) -> Dict:
        """Obtém cotação de um ativo."""
        return get_b3_quote(ticker)
        
    def get_portfolio(self) -> Dict:
        """Obtém portfólio atual."""
        return get_b3_portfolio()
        
    def get_available_stocks(self) -> List[Dict]:
        """Lista ações disponíveis na B3."""
        return get_b3_stocks_list()
        
    def start_autonomous(self, interval_minutes: int = 15):
        """
        Inicia o modo autônomo de trading.
        
        Args:
            interval_minutes: Intervalo entre ciclos
        """
        if self.is_running:
            return
            
        self.is_running = True
        self.start_time = datetime.now()
        self.trader.start_autonomous_mode(interval_minutes)
        
    def stop_autonomous(self):
        """Para o modo autônomo."""
        self.is_running = False
        self.trader.stop_autonomous_mode()
        
    def pause(self):
        """Pausa o trading."""
        self.trader.pause()
        
    def resume(self):
        """Retoma o trading."""
        self.trader.resume()
        
    def get_status(self) -> Dict:
        """
        Retorna status do sistema.
        
        Returns:
            Dicionário com status completo
        """
        trader_status = self.trader.get_status()
        
        return {
            "is_running": self.is_running,
            "start_time": self.start_time.isoformat() if self.start_time else None,
            "trader": trader_status,
            "watchlist": self.trader.watchlist,
            "operations_today": len(self.operation_log),
            "b3_tool_version": b3_tool_version,
            "system_version": __version__
        }
        
    def get_audit_log(self, limit: int = 100) -> List[Dict]:
        """Retorna log de auditoria."""
        return self.operation_log[-limit:]
        
    def get_market_status(self) -> str:
        """Retorna status do mercado."""
        return self.trader.get_market_status().value
        
    def save_state(self, filepath: str = None):
        """
        Salva estado do sistema.
        
        Args:
            filepath: Caminho do arquivo (opcional)
        """
        if not filepath:
            filepath = f"b3_state_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            
        state = {
            "timestamp": datetime.now().isoformat(),
            "config": self.config,
            "status": self.get_status(),
            "operation_log": self.operation_log[-1000:]
        }
        
        Path(filepath).write_text(json.dumps(state, indent=2, default=str))
        return filepath
        
    def load_state(self, filepath: str):
        """
        Carrega estado do sistema.
        
        Args:
            filepath: Caminho do arquivo
        """
        state = json.loads(Path(filepath).read_text())
        self.config = state.get("config", {})
        self.operation_log = state.get("operation_log", [])


# Funções de conveniência

def create_b3_trader(
    watchlist: List[str],
    strategy: str = "rsi",
    max_daily_loss: float = 2000.0
) -> B3TradingSystem:
    """
    Cria uma instância do sistema de trading B3.
    
    Args:
        watchlist: Lista de ativos para monitorar
        strategy: Estratégia de trading
        max_daily_loss: Perda máxima diária (R$)
    
    Returns:
        Instância do B3TradingSystem
    """
    config = {
        "watchlist": watchlist,
        "strategy": strategy,
        "max_daily_loss": max_daily_loss
    }
    
    return B3TradingSystem(config)


# Exemplo de uso
if __name__ == "__main__":
    # Criar sistema de trading
    b3 = create_b3_trader(
        watchlist=["PETR4", "VALE3", "ITUB4", "BBDC4"],
        strategy="rsi",
        max_daily_loss=2000.0
    )
    
    # Definir callbacks
    def on_alert(alert):
        print(f"🔔 [{alert['level']}] {alert['message']}")
    
    def on_order(order):
        print(f"📝 Ordem: {order}")
    
    b3.set_alert_callback(on_alert)
    b3.set_order_callback(on_order)
    
    # Verificar status do mercado
    print(f"Mercado: {b3.get_market_status()}")
    
    # Verificar tickers disponíveis
    stocks = b3.get_available_stocks()
    print(f"Ativos disponíveis: {len(stocks)}")
    
    # Analisar um ativo
    print("\\n=== Análise de PETR4 ===")
    analysis = b3.analyze_asset("PETR4")
    print(json.dumps(analysis, indent=2, default=str))
    
    # Status do sistema
    print("\\n=== Status do Sistema ===")
    status = b3.get_status()
    print(json.dumps(status, indent=2, default=str))


__all__ = [
    "B3TradingSystem",
    "create_b3_trader",
]
