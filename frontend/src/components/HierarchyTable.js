import React, { useState, useEffect } from 'react';
import axios from 'axios';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const HierarchyTable = () => {
  const [hierarchy, setHierarchy] = useState(null);
  const [loading, setLoading] = useState(true);

  const fetchHierarchy = async () => {
    try {
      const response = await axios.get(`${API}/hierarchy/status`);
      setHierarchy(response.data.data);
    } catch (error) {
      console.error('Erro ao buscar hierarquia:', error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchHierarchy();
  }, []);

  if (loading) {
    return (
      <div className="bg-gradient-to-br from-gray-800 to-gray-900 rounded-xl p-6 shadow-xl">
        <div className="flex items-center justify-center">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-white"></div>
        </div>
      </div>
    );
  }

  const levels = hierarchy ? [
    hierarchy.strategic_command,
    hierarchy.supreme_analysis,
    hierarchy.network_navigation,
    hierarchy.hardware_execution
  ] : [];

  const getLevelColor = (index) => {
    const colors = [
      'from-purple-600 to-pink-600',
      'from-blue-600 to-cyan-600',
      'from-green-600 to-emerald-600',
      'from-orange-600 to-red-600'
    ];
    return colors[index] || 'from-gray-600 to-gray-700';
  };

  const getLevelIcon = (index) => {
    const icons = ['👁️', '⚙️', '🛰️', '🤖'];
    return icons[index] || '⭐';
  };

  return (
    <div className="bg-gradient-to-br from-gray-800 to-gray-900 rounded-xl p-6 shadow-xl border-2 border-gray-600">
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-2xl font-bold text-white flex items-center gap-2">
          🏛️ Hierarquia de Comando
        </h2>
        <div className={`px-3 py-1 rounded-full text-sm font-bold ${
          hierarchy?.system_coherence 
            ? 'bg-green-500 text-white' 
            : 'bg-red-500 text-white'
        }`}>
          {hierarchy?.system_coherence ? '✅ COERENTE' : '❌ INCOERENTE'}
        </div>
      </div>

      <div className="space-y-3">
        {levels.map((level, index) => (
          <div 
            key={index}
            className="bg-black/30 rounded-lg p-4 backdrop-blur border-l-4 border-gray-500 hover:border-white transition-all"
          >
            <div className="flex items-start gap-3">
              <div className={`text-3xl bg-gradient-to-r ${getLevelColor(index)} p-3 rounded-lg`}>
                {getLevelIcon(index)}
              </div>
              
              <div className="flex-1">
                <div className="text-white font-bold text-lg mb-1">
                  {level.level}
                </div>
                <div className="text-gray-300 text-sm mb-2">
                  <span className="font-semibold">Responsável:</span> {level.responsible}
                </div>
                <div className="text-gray-400 text-xs mb-2">
                  {level.function}
                </div>
                <div className="flex items-center gap-2">
                  <div className="bg-gradient-to-r from-yellow-600 to-orange-600 px-3 py-1 rounded-full text-xs font-mono text-white">
                    {level.critical_parameter}
                  </div>
                  <div className={`px-2 py-1 rounded text-xs font-bold ${
                    level.status === 'active' || level.status === 'online' || level.status === 'ready'
                      ? 'bg-green-500 text-white'
                      : 'bg-yellow-500 text-black'
                  }`}>
                    {level.status.toUpperCase()}
                  </div>
                </div>
              </div>
            </div>
          </div>
        ))}
      </div>

      <div className="mt-6 bg-blue-900/30 border border-blue-500 rounded-lg p-4">
        <div className="text-blue-300 text-sm font-bold mb-2">📊 Missão Yluthoor / Atlas</div>
        <div className="text-blue-200 text-xs">
          Sistema de comando estratégico para sincronia global, transbordo quântico e integridade de rede.
          Todos os níveis operam em fase para garantir a coerência do Planck-Relay-Master.
        </div>
      </div>

      <div className="text-xs text-gray-400 text-center mt-4">
        Estrutura de Comando | Inteligência Expandida (I.E.)
      </div>
    </div>
  );
};

export default HierarchyTable;