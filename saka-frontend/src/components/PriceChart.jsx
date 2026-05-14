import React from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { motion } from 'framer-motion';

const generateData = () => {
  let base = 45000;
  return Array.from({ length: 30 }).map((_, i) => {
    base = base + (Math.random() - 0.5) * 500;
    return { time: i, price: base };
  });
};

const data = generateData();

export function PriceChart() {
  return (
    <motion.div
      initial={{ opacity: 0, scale: 0.95 }}
      animate={{ opacity: 1, scale: 1 }}
      transition={{ delay: 0.3, duration: 0.5 }}
      className="glass-panel p-6 mb-6 h-80"
    >
      <div className="flex justify-between items-center mb-4">
        <h2 className="text-lg font-semibold tracking-wide">MARKET ANALYSIS (BTC/USD)</h2>
        <span className="text-cyan-400 font-mono text-sm bg-cyan-400/10 px-2 py-1 rounded">LIVE</span>
      </div>
      <div className="w-full h-64" style={{ filter: 'drop-shadow(0 0 8px rgba(34, 211, 238, 0.3))' }}>
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={data}>
            <CartesianGrid strokeDasharray="3 3" stroke="#ffffff10" vertical={false} />
            <XAxis dataKey="time" hide />
            <YAxis domain={['auto', 'auto']} stroke="#ffffff30" tick={{ fill: '#94a3b8', fontSize: 12, fontFamily: 'JetBrains Mono' }} tickFormatter={(val) => `$${val.toLocaleString()}`} />
            <Tooltip
              contentStyle={{ backgroundColor: '#0f172a', borderColor: '#22d3ee', color: '#fff', fontFamily: 'JetBrains Mono' }}
              itemStyle={{ color: '#22d3ee' }}
              labelStyle={{ display: 'none' }}
              formatter={(value) => [`$${value.toFixed(2)}`, 'Price']}
            />
            <Line type="monotone" dataKey="price" stroke="#22d3ee" strokeWidth={2} dot={false} activeDot={{ r: 6, fill: '#22d3ee', stroke: '#020617', strokeWidth: 2 }} />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </motion.div>
  );
}
