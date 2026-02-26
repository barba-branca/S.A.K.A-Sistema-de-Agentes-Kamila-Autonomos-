# S.A.K.A. - Integração com B3

## Visão Geral

Este documento descreve a integração do sistema S.A.K.A. com a B3 (Bolsa de Valores do Brasil), permitindo trading autônomo de ações, ETFs e outros ativos brasileiros.

## Índice

1. [Introdução](#introdução)
2. [Funcionalidades](#funcionalidades)
3. [Configuração](#configuração)
4. [Uso](#uso)
5. [Estratégias](#estratégias)
6. [Gestão de Risco](#gestão-de-risco)
7. [Corretoras](#corretoras)
8. [Monitoramento](#monitoramento)
9. [Conformidade CVM](#conformidade-cvm)
10. [Segurança](#segurança)

---

## Introdução

O módulo B3 do S.A.K.A. permite:

- 📊 **Análise de mercado**: Dados em tempo real de ações, ETFs, índices
- 🤖 **Trading autônomo**: Execução automática de estratégias
- ⚠️ **Gestão de risco**: Limites de perda e exposição
- 📈 **Múltiplos ativos**: PETR4, VALE3, ITUB4, BOVA11, etc.

---

## Funcionalidades

### 1. Conexão com Dados B3

```python
from saka.crewai.tools.b3_tool import get_b3_quote, analyze_b3_market

# Obter cotação
quote = get_b3_quote("PETR4")
print(f"Preço: R$ {quote['price']}")

# Análise completa
analysis = analyze_b3_market("VALE3")
print(f"Recomendação: {analysis['recommendation']}")
```

### 2. Sistema Autônomo

```python
from saka.crewai.b3 import B3TradingSystem

# Criar sistema
b3 = B3TradingSystem()

# Adicionar ativos
b3.add_watchlist(["PETR4", "VALE3", "ITUB4"])

# Configurar estratégia
b3.set_strategy("rsi")

# Iniciar autônomo
b3.start_autonomous(interval_minutes=15)
```

### 3. Execução de Ordens

```python
# Executar ordem
result = b3.execute_order(
    ticker="PETR4",
    side="BUY",
    quantity=100
)
print(f"Ordem: {result['status']}")
```

---

## Configuração

### Variáveis de Ambiente

Adicione ao seu `.env`:

```env
# =============================================================================
# B3 - Configurações da Bolsa de Valores do Brasil
# =============================================================================

# Corretora (escolha uma)
# Opções: mercado_bitcoin, xp, rico, clear, orama, etc.
B3_BROKER_NAME=mercado_bitcoin

# Credenciais da Corretora (obtenha no site da corretora)
B3_BROKER_API_KEY=sua_api_key_aqui
B3_BROKER_API_SECRET=seu_api_secret_aqui
B3_BROKER_ACCOUNT_ID=sua_conta_aqui

# Limites de Trading (R$)
MAX_DAILY_LOSS=2000.0
MAX_POSITION_SIZE=10000.0
MAX_EXPOSURE_PER_ASSET=5000.0
DEFAULT_STOP_LOSS=2.0

# Ativos para Monitoramento (watchlist)
B3_WATCHLIST=PETR4,VALE3,ITUB4,BBDC4,ABEV3,WEGE3,MGLU3

# Estratégia (rsi, trend, mean, breakout)
B3_STRATEGY=rsi

# Intervalo de ciclos (minutos)
B3_CYCLE_INTERVAL=15

# Alertas
ALERT_WHATSAPP=true
ALERT_EMAIL=seu@email.com
```

### Configuração via arquivo JSON

Crie `b3_config.json`:

```json
{
    "watchlist": ["PETR4", "VALE3", "ITUB4", "BBDC4", "ABEV3"],
    "strategy": "rsi",
    "max_daily_loss": 2000.0,
    "max_position": 10000.0,
    "max_exposure_per_asset": 5000.0,
    "default_stop_loss": 2.0,
    "max_positions": 5,
    "interval_minutes": 15,
    "broker": "nome_da_corretora"
}
```

---

## Uso

### Linha de Comando

```bash
# Iniciar sistema autônomo
python scripts/start_b3_autonomous.py

# Com argumentos
python scripts/start_b3_autonomous.py --watchlist PETR4 VALE3 --strategy rsi --interval 10

# Executar apenas um ciclo
python scripts/start_b3_autonomous.py --once

# Ver status
python scripts/start_b3_autonomous.py --status
```

### Python

```python
from saka.crewai.b3 import B3TradingSystem

# Criar sistema com configuração
b3 = B3TradingSystem({
    "watchlist": ["PETR4", "VALE3"],
    "strategy": "rsi",
    "max_daily_loss": 2000
})

# Análise única
analysis = b3.analyze_asset("PETR4")
print(analysis)

# Iniciar autônomo
b3.start_autonomous()
```

---

## Estratégias

### RSI (Índice de Força Relativa)

- **Comprar** quando RSI < 30 (sobrevendido)
- **Vender** quando RSI > 70 (sobrecomprado)

```python
b3.set_strategy("rsi")
```

### Trend Following (Tendência)

- **Comprar** quando MM20 > MM50 (alta confirmada)
- **Vender** quando MM20 < MM50 (baixa confirmada)

```python
b3.set_strategy("trend")
```

### Mean Reversion (Reversão à Média)

- Comprar quando preço < média móvel - desvio
- Vender quando preço > média móvel + desvio

```python
b3.set_strategy("mean")
```

### Breakout (Quebra)

- Comprar quando preço rompe resistência
- Vender quando preço rompe suporte

```python
b3.set_strategy("breakout")
```

---

## Gestão de Risco

O sistema inclui gestão de risco robusta:

### Limites Automáticos

| Parâmetro | Padrão | Descrição |
|-----------|--------|-----------|
| Perda diária | R$ 2.000 | Bloqueia operações após atingir |
| Posição máxima | R$ 10.000 | Por ativo |
| Exposição | R$ 5.000 | Por ativo |
| Stop-loss | 2% | Por operação |
| Posições abertas | 5 | Máximo simultâneo |

### Configuração Personalizada

```python
b3.set_risk_limits(
    max_daily_loss=3000.0,      # R$ 3.000 por dia
    max_position=15000.0,      # R$ 15.000 por ativo
    max_exposure=8000.0,       # R$ 8.000 exposição
    stop_loss=3.0              # 3% stop-loss
)
```

---

## Corretoras

### Corretoras Suportadas

| Corretora | Status | API |
|-----------|--------|-----|
| Mercado Bitcoin | ✅ Disponível | Sim |
| XP Investimentos | 🔜 Em breve | - |
| Rico | 🔜 Em breve | - |
| Clear | 🔜 Em breve | - |
| Orama | 🔜 Em breve | - |

### Configurar Corretora

```python
from saka.crewai.tools.b3_tool import set_broker_credentials

set_broker_credentials(
    broker="nome_da_corretora",
    api_key="sua_api_key",
    api_secret="seu_secret",
    account_id="sua_conta"
)
```

---

## Monitoramento

### Status do Sistema

```python
status = b3.get_status()
print(json.dumps(status, indent=2))
```

**Saída:**
```json
{
    "is_running": true,
    "start_time": "2024-02-25T10:00:00",
    "trader": {
        "cycle_count": 15,
        "market_status": "open",
        "daily_pnl": 150.50,
        "open_positions": 2
    },
    "watchlist": ["PETR4", "VALE3", "ITUB4"]
}
```

### Log de Auditoria

```python
# Ver últimas operações
audit_log = b3.get_audit_log(limit=100)

for op in audit_log:
    print(f"{op['timestamp']} | {op['side']} {op['quantity']} {op['ticker']}")
```

---

## Conformidade CVM

### Regulamentações

O sistema foi desenvolvido seguindo as regulamentações da CVM:

1. **Resolução CVM 77/2024** - Trading algorítmico
2. **Resolução CVM 30/2021** - Gestão de riscos
3. **LGPD** - Proteção de dados pessoais

### Boas Práticas Implementadas

- ✅ **Limites de perda**: Protege contra perdas excessivas
- ✅ **Auditoria completa**: Todas as operações são registradas
- ✅ **Transparência**: Relatórios detalhados de todas as ações
- ✅ **Supervisão humana**: Interface para intervenção quando necessário
- ✅ **Backup**: Sistema de redundância e recuperação

---

## Segurança

### Medidas de Proteção

1. **Credenciais**: Armazenadas em arquivo separado (não versionado)
2. **Comunicação**: HTTPS/TLS para todas as conexões
3. **Backups**: Estado salvo automaticamente
4. **Logging**: Todas as operações registradas

### Recomendações

- ⚠️ **NUNCA** use dados reais para testes
- ⚠️ Comece com valores baixos
- ⚠️ Mantenha supervisão humana ativa
- ⚠️ Monitore frequentemente o sistema
- ⚠️ Configure limites de perda

---

## Troubleshooting

### Problemas Comuns

#### "Dados não disponíveis"
- Verifique conexão com internet
- Configure corretora com API

#### "Ordem rejeitada"
- Verifique limites de risco
- Confirme se mercado está aberto

#### "Módulo não encontrado"
```bash
pip install -r requirements.txt
```

---

## Suporte

- 📧 Email: suporte@saka.autonomos
- 📚 Documentação: docs/b3.md
- 💬 Issues: GitHub Issues

---

## Licença

MIT License - © 2024 S.A.K.A. Sistema de Agentes Kamila Autônomos
