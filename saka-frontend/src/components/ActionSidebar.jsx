import React from 'react';
import { motion } from 'framer-motion';
import { Zap, RefreshCw } from 'lucide-react';

export function ActionSidebar() {
  return (
    <motion.div
      initial={{ opacity: 0, x: 20 }}
      animate={{ opacity: 1, x: 0 }}
      transition={{ delay: 0.2 }}
      className="w-80 glass-panel p-6 flex flex-col gap-6"
    >
      <div>
        <h3 className="text-sm font-bold tracking-wider mb-4 text-slate-300">PARAMETERS</h3>

        <div className="space-y-4">
          <div>
            <label className="block text-xs font-mono text-slate-400 mb-1">ASSET</label>
            <input
              type="text"
              defaultValue="BTC/USD"
              className="w-full bg-black/20 border border-white/10 rounded px-3 py-2 text-sm font-mono focus:outline-none focus:border-cyan-400 transition-colors"
            />
          </div>

          <div>
            <div className="flex justify-between items-center mb-1">
              <label className="block text-xs font-mono text-slate-400">MOCK DATA</label>
              <button className="text-xs text-cyan-400 hover:text-cyan-300 flex items-center gap-1">
                <RefreshCw size={12} /> Generate
              </button>
            </div>
            <textarea
              rows={4}
              defaultValue="45000.5, 44900.2, 45100.0, 45050.5, 44800.0"
              className="w-full bg-black/20 border border-white/10 rounded px-3 py-2 text-xs font-mono focus:outline-none focus:border-cyan-400 transition-colors resize-none"
            />
          </div>
        </div>
      </div>

      <div className="mt-auto">
        <div className="glass-panel p-4 mb-4 bg-black/40 border-dashed">
          <div className="text-xs text-slate-400 mb-1">LAST DECISION</div>
          <div className="text-xl font-bold tracking-wider text-rose-500">HOLD</div>
          <div className="text-xs font-mono text-slate-500 mt-1">Reason: Sentinel Veto</div>
        </div>

        <button className="w-full relative group overflow-hidden rounded-lg font-bold tracking-widest text-sm py-4 bg-cyan-900/40 border border-cyan-400/50 hover:border-cyan-400 transition-colors flex items-center justify-center gap-2">
          <div className="absolute inset-0 bg-gradient-to-r from-cyan-400/0 via-cyan-400/20 to-cyan-400/0 translate-x-[-100%] group-hover:translate-x-[100%] transition-transform duration-1000"></div>
          <Zap size={18} className="text-cyan-400" />
          <span className="text-cyan-50">TRIGGER CYCLE</span>
        </button>
      </div>
    </motion.div>
  );
}
