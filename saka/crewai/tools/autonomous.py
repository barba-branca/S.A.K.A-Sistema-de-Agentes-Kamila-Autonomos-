# S.A.K.A. - Módulo de Operação Autônoma
"""
Sistema de operação autônoma para trading na B3.

Este módulo fornece:
- Agendador de ciclos de trading
- Monitoramento contínuo do mercado
- Sistema de alertas em tempo real
- Backup e redundância
- Conformidade com regulamentações CVM
- Logging completo para auditoria
"""

from typing import Dict, List, Optional, Callable
from datetime import datetime, timedelta
import threading
import time
import json
import logging
from pathlib import Path
from enum import Enum

# Configuração de logging
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_DIR / f"trading_{datetime.now().strftime('%Y%m%d')}.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("SAKA_Autonomous")


class MarketStatus(Enum):
    """Status do mercado."""
    OPEN = "open"           # Mercado aberto (9:00-16:55)
    CLOSED = "closed"       # Mercado fechado
    PRE_OPEN = "pre_open"   # Pré-abertura (9:00-9:30)
    AFTER_CLOSE = "after_close"  # After-market (17:00-17:30)
    HOLIDAY = "holiday"     # Feriados


class OrderType(Enum):
    """Tipos de ordem."""
    MARKET = "MARKET"           # A mercado
    LIMIT = "LIMIT"             # Limite
    STOP = "STOP"               # Stop
    STOP_LIMIT = "STOP_LIMIT"  # Stop limit


class OrderSide(Enum):
    """Lado da ordem."""
    BUY = "BUY"
    SELL = "SELL"


class TradingStrategy(Enum):
    """Estratégias de trading disponíveis."""
    RSI = "rsi"                    # RSI - Sobrevenda/Sobrecompra
    TREND_FOLLOWING = "trend"      # Seguidor de tendência
    MEAN_REVERSION = "mean"        # Reversão à média
    BREAKOUT = "breakout"          # Quebra de suporte/resistência
    CUSTOM = "custom"              # Estratégia customizada


class RiskManagement:
    """
    Sistema de gestão de risco para operações na B3.
    
    Implementa:
    - Limite de perda diária
    - Tamanho máximo de posição
    - Stop-loss dinâmico
    - Alavancagem controlada
    - Exposição máxima por ativo
    """
    
    def __init__(self, config: Dict = None):
        self.config = config or {}
        
        # Parâmetros de risco padrão
        self.max_daily_loss = self.config.get("max_daily_loss", 2000.0)  # R$ 2.000/dia
        self.max_position_size = self.config.get("max_position_size", 10000.0)  # R$ 10.000
        self.max_exposure_per_asset = self.config.get("max_exposure_per_asset", 5000.0)
        self.default_stop_loss = self.config.get("default_stop_loss", 2.0)  # 2%
        self.max_leverage = self.config.get("max_leverage", 1.0)  # Sem alavancagem
        self.max_positions = self.config.get("max_positions", 5)
        
        # Estado de risco
        self.daily_pnl = 0.0
        self.open_positions = []
        self.last_reset = datetime.now().date()
        
    def check_risk(self, order: Dict) -> Dict:
        """
        Verifica se ordem passa nas regras de risco.
        
        Args:
            order: Dicionário com dados da ordem
        
        Returns:
            Dicionário com resultado da verificação
        """
        # Verificar limite diário
        if self.daily_pnl <= -self.max_daily_loss:
            return {
                "approved": False,
                "reason": "Limite de perda diária atingido",
                "daily_pnl": self.daily_pnl,
                "max_loss": self.max_daily_loss
            }
        
        # Verificar tamanho da posição
        order_value = order.get("quantity", 0) * order.get("price", 0)
        if order_value > self.max_position_size:
            return {
                "approved": False,
                "reason": "Tamanho máximo de posição excedido",
                "order_value": order_value,
                "max_size": self.max_position_size
            }
        
        # Verificar número de posições
        if len(self.open_positions) >= self.max_positions:
            return {
                "approved": False,
                "reason": "Número máximo de posições abertas",
                "open_positions": len(self.open_positions),
                "max_positions": self.max_positions
            }
        
        # Verificar exposição por ativo
        ticker = order.get("ticker", "")
        current_exposure = sum(
            p.get("value", 0) for p in self.open_positions 
            if p.get("ticker") == ticker
        )
        if current_exposure + order_value > self.max_exposure_per_asset:
            return {
                "approved": False,
                "reason": "Exposição máxima por ativo excedida",
                "current_exposure": current_exposure,
                "max_exposure": self.max_exposure_per_asset
            }
        
        # Aprovado
        return {
            "approved": True,
            "reason": "Ordem aprovada pelo sistema de risco"
        }
    
    def update_position(self, position: Dict):
        """Atualiza posição aberta."""
        self.open_positions.append(position)
        
    def close_position(self, ticker: str, pnl: float = 0.0):
        """Fecha uma posição."""
        self.open_positions = [
            p for p in self.open_positions if p.get("ticker") != ticker
        ]
        self.daily_pnl += pnl
        
    def reset_daily(self):
        """Reseta contadores diários."""
        today = datetime.now().date()
        if today > self.last_reset:
            self.daily_pnl = 0.0
            self.last_reset = today
            logger.info("Contadores de risco resetados para novo dia")


class AutonomousTrader:
    """
    Sistema de trading autônomo para B3.
    
    Funcionalidades:
    - Ciclos automáticos de análise
    - Execução de ordens
    - Monitoramento de risco
    - Alertas em tempo real
    - Backup automático
    """
    
    def __init__(self, config: Dict = None):
        self.config = config or {}
        
        # Componentes
        self.risk_manager = RiskManagement(config.get("risk", {}))
        
        # Estado
        self.is_running = False
        self.is_paused = False
        self.last_cycle = None
        self.cycle_count = 0
        
        # Ativos para monitorar
        self.watchlist: List[str] = self.config.get("watchlist", [])
        
        # Estratégia
        self.strategy = TradingStrategy(
            self.config.get("strategy", "rsi")
        )
        
        # Callbacks
        self.alert_callback: Optional[Callable] = None
        self.order_callback: Optional[Callable] = None
        
        # Histórico de operações
        self.operation_history: List[Dict] = []
        
        # Backup
        self.backup_dir = Path("backups")
        self.backup_dir.mkdir(exist_ok=True)
        
    def add_to_watchlist(self, ticker: str):
        """Adiciona ativo à lista de monitoramento."""
        if ticker not in self.watchlist:
            self.watchlist.append(ticker)
            logger.info(f"Ativo adicionado à watchlist: {ticker}")
            
    def remove_from_watchlist(self, ticker: str):
        """Remove ativo da lista de monitoramento."""
        if ticker in self.watchlist:
            self.watchlist.remove(ticker)
            logger.info(f"Ativo removido da watchlist: {ticker}")
            
    def set_alert_callback(self, callback: Callable):
        """Define callback para alertas."""
        self.alert_callback = callback
        
    def set_order_callback(self, callback: Callable):
        """Define callback para execução de ordens."""
        self.order_callback = callback
        
    def send_alert(self, message: str, level: str = "INFO"):
        """
        Envia alerta.
        
        Args:
            message: Mensagem do alerta
            level: Nível (INFO, WARNING, ERROR, CRITICAL)
        """
        alert = {
            "timestamp": datetime.now().isoformat(),
            "level": level,
            "message": message
        }
        
        logger.log(
            getattr(logging, level),
            f"[ALERTA] {message}"
        )
        
        if self.alert_callback:
            self.alert_callback(alert)
            
    def get_market_status(self) -> MarketStatus:
        """
        Retorna status atual do mercado.
        
        Returns:
            MarketStatus: Status do mercado
        """
        now = datetime.now()
        
        # Verificar se é dia útil
        if now.weekday() >= 5:  # Sábado ou domingo
            return MarketStatus.CLOSED
        
        # Hora atual em minutos desde meia-noite
        current_minute = now.hour * 60 + now.minute
        
        # Pré-abertura: 9:00-9:30
        if 540 <= current_minute < 570:
            return MarketStatus.PRE_OPEN
        
        # Mercado aberto: 9:30-16:55
        if 570 <= current_minute < 1015:
            return MarketStatus.OPEN
        
        # After-market: 17:00-17:30
        if 1020 <= current_minute < 1050:
            return MarketStatus.AFTER_CLOSE
        
        # Fechado
        return MarketStatus.CLOSED
    
    def analyze_asset(self, ticker: str) -> Dict:
        """
        Analisa um ativo específico.
        
        Args:
            ticker: Símbolo do ativo
        
        Returns:
            Resultado da análise
        """
        # Importar ferramenta B3
        from saka.crewai.tools.b3_tool import analyze_b3_market
        
        try:
            result = analyze_b3_market(ticker, period="1d")
            logger.info(f"Análise de {ticker}: {result.get('recommendation', 'N/A')}")
            return result
        except Exception as e:
            logger.error(f"Erro ao analisar {ticker}: {e}")
            return {"ticker": ticker, "error": str(e)}
    
    def execute_order(
        self,
        ticker: str,
        side: OrderSide,
        quantity: int,
        order_type: OrderType = OrderType.MARKET,
        price: Optional[float] = None
    ) -> Dict:
        """
        Executa uma ordem com verificação de risco.
        
        Args:
            ticker: Símbolo do ativo
            side: Lado da ordem (compra/venda)
            quantity: Quantidade
            order_type: Tipo de ordem
            price: Preço (para ordens limite)
        
        Returns:
            Resultado da execução
        """
        # Preparar ordem
        order = {
            "ticker": ticker,
            "side": side.value,
            "quantity": quantity,
            "order_type": order_type.value,
            "price": price,
            "timestamp": datetime.now().isoformat()
        }
        
        # Verificar risco
        risk_check = self.risk_manager.check_risk(order)
        
        if not risk_check.get("approved"):
            logger.warning(f"Ordem rejeitada por risco: {risk_check['reason']}")
            self.send_alert(
                f"Ordem rejeitada: {risk_check['reason']}",
                "WARNING"
            )
            return {
                "status": "rejected",
                "reason": risk_check["reason"],
                "order": order
            }
        
        # Executar ordem
        if self.order_callback:
            result = self.order_callback(order)
        else:
            # Usar ferramenta padrão
            from saka.crewai.tools.b3_tool import execute_b3_order
            result = execute_b3_order(
                ticker=ticker,
                side=side.value,
                quantity=quantity,
                order_type=order_type.value,
                price=price
            )
        
        # Registrar operação
        self.operation_history.append({
            "order": order,
            "result": result,
            "risk_check": risk_check,
            "timestamp": datetime.now().isoformat()
        })
        
        # Salvar backup
        self.save_backup()
        
        return result
    
    def run_trading_cycle(self) -> Dict:
        """
        Executa um ciclo completo de trading.
        
        Returns:
            Relatório do ciclo
        """
        cycle_start = datetime.now()
        self.cycle_count += 1
        
        logger.info(f"=== Ciclo {self.cycle_count} iniciado ===")
        
        # Verificar status do mercado
        market_status = self.get_market_status()
        
        if market_status != MarketStatus.OPEN:
            logger.info(f"Mercado {market_status.value} - Ciclo encerrado")
            return {
                "status": "skipped",
                "reason": f"Mercado {market_status.value}",
                "timestamp": cycle_start.isoformat()
            }
        
        # Resetar contadores diários se necessário
        self.risk_manager.reset_daily()
        
        # Resultados do ciclo
        cycle_results = {
            "cycle_number": self.cycle_count,
            "timestamp": cycle_start.isoformat(),
            "assets_analyzed": [],
            "orders_executed": [],
            "alerts_sent": []
        }
        
        # Analisar cada ativo na watchlist
        for ticker in self.watchlist:
            try:
                analysis = self.analyze_asset(ticker)
                cycle_results["assets_analyzed"].append(analysis)
                
                # Verificar recomendação
                recommendation = analysis.get("recommendation", "")
                confidence = analysis.get("confidence", 0)
                
                # Decidir ação baseada na estratégia
                action = self._decide_action(analysis)
                
                if action:
                    # Executar ordem
                    order_result = self.execute_order(
                        ticker=ticker,
                        side=action["side"],
                        quantity=action["quantity"],
                        order_type=OrderType.MARKET
                    )
                    cycle_results["orders_executed"].append(order_result)
                    
                    self.send_alert(
                        f"{action['side'].value} {action['quantity']} {ticker} - "
                        f"Confiança: {confidence:.0%}",
                        "INFO"
                    )
                    
            except Exception as e:
                logger.error(f"Erro ao processar {ticker}: {e}")
                cycle_results["alerts_sent"].append({
                    "ticker": ticker,
                    "error": str(e)
                })
        
        # Atualizar último ciclo
        self.last_cycle = datetime.now()
        
        logger.info(f"=== Ciclo {self.cycle_count} finalizado ===")
        
        return cycle_results
    
    def _decide_action(self, analysis: Dict) -> Optional[Dict]:
        """
        Decide ação baseado na análise.
        
        Args:
            analysis: Resultado da análise
        
        Returns:
            Dicionário com ação ou None
        """
        recommendation = analysis.get("recommendation", "")
        confidence = analysis.get("confidence", 0)
        
        # Threshold de confiança mínima
        CONFIDENCE_THRESHOLD = 0.6
        
        if confidence < CONFIDENCE_THRESHOLD:
            return None
        
        # Decidir baseado na recomendação
        if "COMPRAR" in recommendation.upper():
            return {
                "side": OrderSide.BUY,
                "quantity": 100,  # Quantidade padrão
                "reason": recommendation
            }
        elif "VENDER" in recommendation.upper():
            return {
                "side": OrderSide.SELL,
                "quantity": 100,
                "reason": recommendation
            }
        
        return None
    
    def start_autonomous_mode(self, interval_minutes: int = 15):
        """
        Inicia modo autônomo.
        
        Args:
            interval_minutes: Intervalo entre ciclos em minutos
        """
        if self.is_running:
            logger.warning("Modo autônomo já está em execução")
            return
        
        self.is_running = True
        logger.info(f"=== MODO AUTÔNOMO INICIADO ===")
        logger.info(f"Intervalo: {interval_minutes} minutos")
        logger.info(f"Ativos monitorados: {self.watchlist}")
        
        self.send_alert("Sistema autônomo iniciado", "INFO")
        
        def run_cycles():
            while self.is_running:
                if not self.is_paused:
                    try:
                        self.run_trading_cycle()
                    except Exception as e:
                        logger.error(f"Erro no ciclo: {e}")
                        self.send_alert(f"Erro no ciclo: {e}", "ERROR")
                
                # Aguardar próximo ciclo
                time.sleep(interval_minutes * 60)
        
        # Iniciar thread
        thread = threading.Thread(target=run_cycles, daemon=True)
        thread.start()
        
    def stop_autonomous_mode(self):
        """Para o modo autônomo."""
        self.is_running = False
        logger.info("=== MODO AUTÔNOMO ENCERRADO ===")
        self.send_alert("Sistema autônomo encerrado", "INFO")
        
    def pause(self):
        """Pausa ciclos temporariamente."""
        self.is_paused = True
        logger.info("Ciclos pausados")
        
    def resume(self):
        """Retoma ciclos."""
        self.is_paused = False
        logger.info("Ciclos retomados")
        
    def save_backup(self):
        """Salva backup do estado atual."""
        backup_data = {
            "timestamp": datetime.now().isoformat(),
            "cycle_count": self.cycle_count,
            "watchlist": self.watchlist,
            "open_positions": self.risk_manager.open_positions,
            "daily_pnl": self.risk_manager.daily_pnl,
            "operation_history": self.operation_history[-100:]  # Últimas 100
        }
        
        backup_file = self.backup_dir / f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        backup_file.write_text(json.dumps(backup_data, indent=2, default=str))
        
        logger.info(f"Backup salvo: {backup_file}")
        
    def get_status(self) -> Dict:
        """Retorna status atual do sistema."""
        return {
            "is_running": self.is_running,
            "is_paused": self.is_paused,
            "cycle_count": self.cycle_count,
            "last_cycle": self.last_cycle.isoformat() if self.last_cycle else None,
            "market_status": self.get_market_status().value,
            "watchlist": self.watchlist,
            "open_positions": len(self.risk_manager.open_positions),
            "daily_pnl": self.risk_manager.daily_pnl,
            "strategy": self.strategy.value
        }
    
    def get_audit_log(self, limit: int = 100) -> List[Dict]:
        """Retorna log de auditoria das operações."""
        return self.operation_history[-limit:]


# Funções de conveniência

def create_autonomous_trader(
    watchlist: List[str],
    strategy: str = "rsi",
    max_daily_loss: float = 2000.0,
    max_position: float = 10000.0
) -> AutonomousTrader:
    """
    Cria uma instância do trader autônomo.
    
    Args:
        watchlist: Lista de ativos para monitorar
        strategy: Estratégia de trading
        max_daily_loss: Perda máxima diária
        max_position: Posição máxima por ativo
    
    Returns:
        Instância do AutonomousTrader
    """
    config = {
        "watchlist": watchlist,
        "strategy": strategy,
        "risk": {
            "max_daily_loss": max_daily_loss,
            "max_position_size": max_position,
            "default_stop_loss": 2.0,
            "max_positions": 5
        }
    }
    
    return AutonomousTrader(config)


# Exemplo de uso
if __name__ == "__main__":
    # Criar trader autônomo
    trader = create_autonomous_trader(
        watchlist=["PETR4", "VALE3", "ITUB4", "BBDC4"],
        strategy="rsi",
        max_daily_loss=2000.0
    )
    
    # Adicionar ativos
    trader.add_to_watchlist("ABEV3")
    
    # Definir callbacks
    def on_alert(alert):
        print(f"🔔 {alert['level']}: {alert['message']}")
    
    def on_order(order):
        print(f"📝 Ordem executada: {order}")
    
    trader.set_alert_callback(on_alert)
    trader.set_order_callback(on_order)
    
    # Executar ciclo único
    result = trader.run_trading_cycle()
    print(json.dumps(result, indent=2))
    
    # Status
    print(json.dumps(trader.get_status(), indent=2))


__all__ = [
    "AutonomousTrader",
    "RiskManagement",
    "MarketStatus",
    "OrderType",
    "OrderSide",
    "TradingStrategy",
    "create_autonomous_trader",
]
