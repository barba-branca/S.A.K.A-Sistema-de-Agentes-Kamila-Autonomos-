import React from 'react';
import { Sidebar } from './components/Sidebar';
import { AgentStatusGrid } from './components/AgentStatusGrid';
import { PriceChart } from './components/PriceChart';
import { DecisionTerminal } from './components/DecisionTerminal';
import { ActionSidebar } from './components/ActionSidebar';

function App() {
  return (
    <div className="h-screen w-full flex overflow-hidden bg-[radial-gradient(ellipse_at_top_right,_var(--tw-gradient-stops))] from-slate-900 via-[#020617] to-black">
      {/* Background decoration */}
      <div className="absolute top-0 left-0 w-full h-full overflow-hidden pointer-events-none">
        <div className="absolute top-[-10%] left-[-10%] w-[40%] h-[40%] rounded-full bg-cyan-900/10 blur-[120px]"></div>
        <div className="absolute bottom-[-10%] right-[-10%] w-[30%] h-[30%] rounded-full bg-emerald-900/10 blur-[100px]"></div>
      </div>

      <Sidebar />

      <main className="flex-1 flex flex-col p-6 overflow-hidden z-10">
        <header className="mb-8">
          <h1 className="text-2xl font-bold tracking-widest text-transparent bg-clip-text bg-gradient-to-r from-cyan-400 to-emerald-400">
            S.A.K.A. ECOSYSTEM
          </h1>
          <p className="text-slate-400 text-sm font-mono mt-1">Autonomous Trading Agents Matrix</p>
        </header>

        <AgentStatusGrid />

        <div className="flex flex-col flex-1 min-h-0">
          <PriceChart />
          <DecisionTerminal />
        </div>
      </main>

      <div className="z-10 py-6 pr-6 h-full flex">
        <ActionSidebar />
      </div>
    </div>
  );
}

export default App;
