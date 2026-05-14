import React from 'react';
import { motion } from 'framer-motion';

const agents = [
  { name: 'KAMILA', role: 'CEO', status: 'active', score: 95 },
  { name: 'CRONOS', role: 'Technical', status: 'active', score: 88 },
  { name: 'SENTINEL', role: 'Risk', status: 'alert', score: 45 },
  { name: 'ORION', role: 'Macro', status: 'active', score: 92 },
];

const containerVariants = {
  hidden: { opacity: 0 },
  visible: {
    opacity: 1,
    transition: { staggerChildren: 0.1 }
  }
};

const itemVariants = {
  hidden: { opacity: 0, y: 20 },
  visible: { opacity: 1, y: 0, transition: { type: 'spring', stiffness: 300 } }
};

export function AgentStatusGrid() {
  return (
    <motion.div
      variants={containerVariants}
      initial="hidden"
      animate="visible"
      className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 mb-6"
    >
      {agents.map((agent) => {
        const isAlert = agent.status === 'alert';
        const statusColor = isAlert ? 'bg-rose-500' : 'bg-emerald-400';
        const textColor = isAlert ? 'text-rose-500' : 'text-emerald-400';
        const ringColor = isAlert ? 'ring-rose-500/50' : 'ring-emerald-400/50';

        return (
          <motion.div
            key={agent.name}
            variants={itemVariants}
            whileHover={{ y: -5 }}
            className="glass-panel p-4 flex items-center justify-between"
          >
            <div>
              <div className="flex items-center gap-2 mb-1">
                <span className={`w-2 h-2 rounded-full ${statusColor} animate-pulse`}></span>
                <span className="font-bold tracking-wider text-sm">{agent.name}</span>
              </div>
              <span className="text-xs text-slate-400 font-mono">{agent.role}</span>
            </div>

            <div className="relative w-12 h-12 flex items-center justify-center">
              {/* Fake radial progress */}
              <svg className="w-full h-full transform -rotate-90">
                <circle cx="24" cy="24" r="20" stroke="currentColor" strokeWidth="4" fill="transparent" className="text-slate-700" />
                <circle
                  cx="24" cy="24" r="20"
                  stroke="currentColor" strokeWidth="4" fill="transparent"
                  strokeDasharray={`${2 * Math.PI * 20}`}
                  strokeDashoffset={`${2 * Math.PI * 20 * (1 - agent.score / 100)}`}
                  className={`${textColor}`}
                />
              </svg>
              <span className="absolute text-[10px] font-mono">{agent.score}</span>
            </div>
          </motion.div>
        );
      })}
    </motion.div>
  );
}
