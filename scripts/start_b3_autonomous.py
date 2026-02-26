#!/usr/bin/env python3
# S.A.K.A. - B3 Autonomous Trading Starter
"""
Script para iniciar o sistema de trading autônomo B3.

Uso:
    python scripts/start_b3_autonomous.py

Este script:
1. Configura o sistema de trading B3
2. Define a watchlist de ativos
3. Configura parâmetros de risco
4. Inicia o modo autônomo
"""

import sys
import os
from pathlib import Path

# Adicionar diretório raiz ao path
sys.path.insert(0, str(Path(__file__).parent.parent))

import argparse
import json
from datetime import datetime


def load_config(config_file: str = None) -> dict:
    """Carrega configuração de arquivo ou usa padrões."""
    if config_file and Path(config_file).exists():
        return json.loads(Path(config_file).read_text())
    
    # Configuração padrão
    return {
        "watchlist": ["PETR4", "VALE3", "ITUB4", "BBDC4", "ABEV3"],
        "strategy": "rsi",
        "max_daily_loss": 2000.0,
        "max_position": 10000.0,
        "max_exposure_per_asset": 5000.0,
        "default_stop_loss": 2.0,
        "max_positions": 5,
        "interval_minutes": 15,
        "broker": None  # Configure sua corretora aqui
    }


def setup_alerts(trader):
    """Configura sistema de alertas."""
    def print_alert(alert):
        level = alert.get("level", "INFO")
        message = alert.get("message", "")
        timestamp = alert.get("timestamp", "")
        
        emoji = {
            "INFO": "ℹ️",
            "WARNING": "⚠️",
            "ERROR": "❌",
            "CRITICAL": "🚨"
        }.get(level, "📝")
        
        print(f"{emoji} [{level}] {timestamp}: {message}")
        
    trader.set_alert_callback(print_alert)


def main():
    parser = argparse.ArgumentParser(
        description="Iniciar sistema de trading autônomo B3"
    )
    parser.add_argument(
        "--config", "-c",
        help="Arquivo de configuração JSON",
        default=None
    )
    parser.add_argument(
        "--watchlist", "-w",
        nargs="+",
        help="Ativos para monitorar",
        default=None
    )
    parser.add_argument(
        "--interval", "-i",
        type=int,
        help="Intervalo entre ciclos (minutos)",
        default=15
    )
    parser.add_argument(
        "--strategy", "-s",
        choices=["rsi", "trend", "mean", "breakout"],
        default="rsi",
        help="Estratégia de trading"
    )
    parser.add_argument(
        "--max-loss",
        type=float,
        help="Perda máxima diária (R$)",
        default=2000.0
    )
    parser.add_argument(
        "--once",
        action="store_true",
        help="Executar apenas um ciclo e sair"
    )
    parser.add_argument(
        "--status",
        action="store_true",
        help="Mostrar status atual"
    )
    
    args = parser.parse_args()
    
    # Importar sistema B3
    try:
        from saka.crewai.b3 import B3TradingSystem
    except ImportError as e:
        print(f"❌ Erro ao importar módulo B3: {e}")
        sys.exit(1)
    
    # Carregar configuração
    config = load_config(args.config)
    
    # Sobrescrever com argumentos
    if args.watchlist:
        config["watchlist"] = args.watchlist
    if args.interval:
        config["interval_minutes"] = args.interval
    if args.strategy:
        config["strategy"] = args.strategy
    if args.max_loss:
        config["max_daily_loss"] = args.max_loss
    
    # Criar sistema
    print("=" * 50)
    print("🚀 S.A.K.A. - B3 Autonomous Trading")
    print("=" * 50)
    print(f"Versão: 1.0.0-B3")
    print(f"Iniciado em: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)
    
    b3_system = B3TradingSystem(config)
    
    # Configurar alertas
    setup_alerts(b3_system)
    
    # Definir callbacks
    def on_order(order):
        result = order.get("result", {})
        status = result.get("status", "unknown")
        print(f"\n📋 Ordem {status}: {order.get('side')} {order.get('quantity')} {order.get('ticker')}")
    
    b3_system.set_order_callback(on_order)
    
    # Status
    print(f"\n📊 Configuração:")
    print(f"   - Ativos: {config['watchlist']}")
    print(f"   - Estratégia: {config['strategy']}")
    print(f"   - Perda máx diária: R$ {config['max_daily_loss']}")
    print(f"   - Posição máx: R$ {config.get('max_position', 10000)}")
    print(f"   - Intervalo: {config['interval_minutes']} min")
    
    # Verificar status do mercado
    market_status = b3_system.get_market_status()
    print(f"\n📈 Status do mercado: {market_status}")
    
    if args.status:
        print("\n📋 Status detalhado:")
        print(json.dumps(b3_system.get_status(), indent=2, default=str))
        sys.exit(0)
    
    # Executar
    if args.once:
        print("\n🔄 Executando ciclo único...")
        result = b3_system.trader.run_trading_cycle()
        print("\n📋 Resultado:")
        print(json.dumps(result, indent=2, default=str))
    else:
        print("\n🔄 Iniciando modo autônomo...")
        b3_system.start_autonomous(config["interval_minutes"])
        
        print("\n" + "=" * 50)
        print("✅ Sistema autônomo em execução!")
        print("=" * 50)
        print("\nPressione Ctrl+C para encerrar.\n")
        
        try:
            # Manter script em execução
            import time
            while True:
                time.sleep(60)
                
                # Mostrar status periodicamente
                status = b3_system.get_status()
                print(f"⏰ {datetime.now().strftime('%H:%M:%S')} | "
                      f"Ciclos: {status['trader']['cycle_count']} | "
                      f"Mercado: {status['trader']['market_status']}")
                
        except KeyboardInterrupt:
            print("\n\n🛑 Encerrando sistema...")
            b3_system.stop_autonomous()
            print("✅ Sistema encerrado.")
    
    # Salvar estado
    b3_system.save_state()
    print(f"\n💾 Estado salvo.")


if __name__ == "__main__":
    main()
