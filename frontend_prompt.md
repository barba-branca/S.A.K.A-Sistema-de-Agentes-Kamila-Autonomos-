# Google AI Studio Prompt for S.A.K.A. Frontend

Act as an expert Senior Frontend Developer. I need you to build a **React Dashboard** for my algorithmic trading system called **S.A.K.A.** (Sistema de Agentes Kamila Autônomos).

## Tech Stack
- **Framework:** React (using Vite)
- **Styling:** Tailwind CSS (modern, clean, dark mode preferred)
- **HTTP Client:** Axios or native Fetch

## Application Context
S.A.K.A. is a multi-agent system where a central Orchestrator coordinates specialized agents (Sentinel for Risk, Cronos for Technicals, Orion for Macro) to make trading decisions.
**Crucially, this dashboard is designed for the B3 (Brazilian Stock Exchange).**

## Goal
Create a Single Page Application (SPA) dashboard that allows me to:
1.  **Input Trading Parameters:**
    -   **Asset Name:** (e.g., "PETR4", "VALE3", "ITUB4")
    -   **Historical Prices:** A list of float numbers. *Crucial:* The backend requires at least 10 data points to calculate volatility.
2.  **Trigger Analysis:** A button to send the data to the Orchestrator.
3.  **Visualize Results:** Display the decision returned by the "Kamila" agent.

## Backend API Specification

**Base URL:** `http://localhost:8000`

### Endpoint: `POST /trigger_decision_cycle_sync`

**Request Body (JSON):**
```json
{
  "asset": "PETR4",
  "historical_prices": [34.50, 34.80, 34.20, ...] // Must have >10 items
}
```

**Response Body (JSON):**
```json
{
  "action": "execute_trade" | "hold",
  "agent_target": "aethertrader_manager",
  "asset": "PETR4",
  "trade_type": "market",
  "side": "buy" | "sell",
  "amount_usd": 1000.0,
  "reason": "Description of why the decision was made..."
}
```

## Features & UI Requirements

1.  **Header:** Title "S.A.K.A. B3 Dashboard" and a status indicator (mocked or real) for the Orchestrator connection.
2.  **Input Section:**
    -   Text Input for `Asset` (Default placeholder: "PETR4").
    -   Text Area for `Historical Prices` (accepting comma-separated values).
    -   **"Generate Dummy Data" Button:** A helper button that automatically fills the `Historical Prices` input with 50 random realistic price points (e.g., starting at R$ 30.00 and walking randomly) so I can test easily without typing numbers.
3.  **Action Section:**
    -   "Analyze Market" button (Primary CTA). Show a loading spinner while fetching.
4.  **Results Section:**
    -   Show the **Final Decision** (`action`) prominently (Green for Buy, Red for Sell, Gray for Hold).
    -   Show the **Reason** text clearly.
    -   Display the raw JSON response in a collapsible "Debug Details" section.
5.  **Error Handling:** Display API errors gracefully (e.g., if connection fails or validation errors occur).

## Implementation Instructions
Please provide the complete code for:
1.  `App.jsx` (Main logic)
2.  `components/AnalysisForm.jsx` (Inputs)
3.  `components/ResultCard.jsx` (Display)
4.  Any necessary CSS/Tailwind configuration.

Make the UI look professional, using a dark theme inspired by financial terminals (Bloomberg/Binance), but adapted for the Brazilian market context.
