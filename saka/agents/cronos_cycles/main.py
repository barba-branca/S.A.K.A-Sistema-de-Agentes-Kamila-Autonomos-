from fastapi import FastAPI, Depends, HTTPException
from saka.shared.models import AnalysisRequest, CronosTechnicalOutput, ErrorResponse, AgentName
from saka.shared.security import get_api_key
import numpy as np

app = FastAPI(
    title="Cronos (Manual RSI Agent)",
    description="Calcula o RSI (Índice de Força Relativa) manualmente a partir de dados de preços.",
    version="1.3.1" # Optimized with Numpy
)

def calculate_manual_rsi(prices: list[float], period: int = 14) -> float:
    """
    Calcula o RSI manualmente para uma dada lista de preços usando EMA.
    Otimizado para O(1) de tempo de processamento limitando o histórico e usando Numpy.
    """
    if len(prices) < period + 1:
        raise ValueError("Dados insuficientes para calcular o RSI para o período especificado.")

    # Truncate history for performance optimization
    # EMA converges quickly; 500 periods (or 35x period) is sufficient for near-perfect precision
    truncation_limit = max(500, period * 35)
    if len(prices) > truncation_limit:
        prices = prices[-truncation_limit:]

    # Convert to numpy array for faster processing
    prices_array = np.array(prices, dtype=np.float64)
    deltas = np.diff(prices_array)

    gains = np.maximum(deltas, 0.0)
    losses = -np.minimum(deltas, 0.0)

    # Implementation of EMA with adjust=True to match Pandas default behavior exactly.
    # This preserves existing functionality while removing Pandas dependency.
    # Formula: y[t] = (x[t] + (1-alpha)*x[t-1] + ... + (1-alpha)^t*x[0]) / (1 + (1-alpha) + ... + (1-alpha)^t)

    alpha = 1.0 / period

    avg_gain_n = 0.0
    avg_loss_n = 0.0
    weight = 0.0

    rsi = None

    # Iterate through all deltas to accumulate weights correctly
    for i in range(len(deltas)):
        avg_gain_n = gains[i] + (1.0 - alpha) * avg_gain_n
        avg_loss_n = losses[i] + (1.0 - alpha) * avg_loss_n
        weight = 1.0 + (1.0 - alpha) * weight

        # We need enough periods for a valid RSI
        if i < period - 1:
            continue

        ag = avg_gain_n / weight
        al = avg_loss_n / weight

        if al == 0:
            rsi = 100.0
        else:
            rs = ag / al
            rsi = 100.0 - (100.0 / (1.0 + rs))

    if rsi is None:
         raise ValueError("Não foi possível calcular um valor de RSI válido.")

    return rsi


@app.post("/analyze",
            response_model=CronosTechnicalOutput,
            responses={400: {"model": ErrorResponse}, 500: {"model": ErrorResponse}},
            dependencies=[Depends(get_api_key)])
async def analyze_rsi(request: AnalysisRequest):
    """
    Recebe uma lista de preços e retorna o RSI de 14 períodos.
    """
    try:
        rsi_value = calculate_manual_rsi(request.historical_prices)
        return CronosTechnicalOutput(asset=request.asset, rsi=rsi_value)
    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail={"error": "Bad Request", "details": str(e), "source_agent": AgentName.CRONOS}
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail={"error": "Internal Server Error", "details": str(e), "source_agent": AgentName.CRONOS}
        )

@app.get("/health", summary="Endpoint de Health Check")
def health():
    """Endpoint público para health checks."""
    return {"status": "ok"}