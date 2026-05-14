import React from 'react';
import { LayoutDashboard, Users, Activity, Settings } from 'lucide-react';

export function Sidebar() {
  return (
    <div className="w-16 flex-shrink-0 flex flex-col items-center py-6 glass-panel border-l-0 border-t-0 border-b-0 rounded-none h-full">
      <div className="mb-10 text-cyan-400 font-bold text-xl tracking-wider">SK</div>
      <div className="flex flex-col gap-8 flex-1">
        <button className="text-cyan-400 p-2 rounded-lg bg-white/5 hover:bg-white/10 transition-colors">
          <LayoutDashboard size={24} />
        </button>
        <button className="text-slate-400 hover:text-cyan-400 transition-colors p-2 rounded-lg hover:bg-white/5">
          <Users size={24} />
        </button>
        <button className="text-slate-400 hover:text-cyan-400 transition-colors p-2 rounded-lg hover:bg-white/5">
          <Activity size={24} />
        </button>
      </div>
      <div>
        <button className="text-slate-400 hover:text-cyan-400 transition-colors p-2 rounded-lg hover:bg-white/5">
          <Settings size={24} />
        </button>
      </div>
    </div>
  );
}
