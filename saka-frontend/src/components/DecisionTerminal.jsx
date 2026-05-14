import React, { useEffect, useRef } from 'react';
import { motion } from 'framer-motion';

const logs = [
  { time: '10:42:01', agent: 'SYSTEM', msg: 'Initiating cycle for BTC/USD...' },
  { time: '10:42:02', agent: 'CRONOS', msg: 'RSI calculated at 28.5 (Oversold condition)' },
  { time: '10:42:03', agent: 'ORION', msg: 'Macro check: No high-impact events pending.' },
  { time: '10:42:04', agent: 'SENTINEL', msg: 'Risk detected: Volatility spike in last 5m.', type: 'warn' },
  { time: '10:42:05', agent: 'KAMILA', msg: 'Vetoing trade based on Sentinel risk assessment.', type: 'error' },
  { time: '10:42:05', agent: 'SYSTEM', msg: 'Cycle complete. Action: HOLD.' }
];

export function DecisionTerminal() {
  const terminalRef = useRef(null);

  useEffect(() => {
    if (terminalRef.current) {
      terminalRef.current.scrollTop = terminalRef.current.scrollHeight;
    }
  }, []);

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: 0.5 }}
      className="glass-panel flex-1 flex flex-col overflow-hidden"
    >
      <div className="bg-slate-900/80 px-4 py-2 border-b border-white/10 flex items-center gap-2">
        <span className="text-xs text-slate-400 font-mono">TERMINAL_OUTPUT</span>
        <div className="flex-1"></div>
        <span className="w-2 h-2 rounded-full bg-emerald-400"></span>
      </div>
      <div
        ref={terminalRef}
        className="p-4 overflow-y-auto font-mono text-sm flex-1 space-y-2 h-48 scrollbar-thin scrollbar-thumb-slate-700"
      >
        {logs.map((log, i) => {
          let color = 'text-slate-300';
          if (log.type === 'warn') color = 'text-amber-400';
          if (log.type === 'error') color = 'text-rose-500';
          if (log.agent === 'SYSTEM') color = 'text-slate-500';

          return (
            <motion.div
              key={i}
              initial={{ opacity: 0, x: -10 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 0.6 + (i * 0.1) }}
              className={color}
            >
              <span className="text-slate-500 mr-2">[{log.time}]</span>
              <span className="font-bold mr-2 text-cyan-400">[{log.agent}]</span>
              {log.msg}
            </motion.div>
          );
        })}
        <div className="text-cyan-400 animate-pulse mt-2">_</div>
      </div>
    </motion.div>
  );
}
