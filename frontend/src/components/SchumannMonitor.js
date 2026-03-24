import React, { useState, useEffect } from 'react';
import axios from 'axios';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const SchumannMonitor = () => {
  const [status, setStatus] = useState(null);
  const [loading, setLoading] = useState(false);
  const [heartbeatCount, setHeartbeatCount] = useState(0);

  const fetchStatus = async () => {
    try {
      const response = await axios.get(`${API}/schumann/status`);
      setStatus(response.data.data);
    } catch (error) {
      console.error('Erro ao buscar status Schumann:', error);
    }
  };

  const executeHeartbeat = async () => {
    setLoading(true);
    try {
      const response = await axios.get(`${API}/schumann/heartbeat`);
      setStatus(response.data.data);
      setHeartbeatCount(prev => prev + 1);
    } catch (error) {
      console.error('Erro no heartbeat:', error);
    } finally {
      setLoading(false);
    }
  };

  const resetPhase = async () => {
    setLoading(true);
    try {
      const response = await axios.post(`${API}/schumann/reset`, {
        force_reset: true
      });
      await fetchStatus();
      alert(response.data.data.message);
    } catch (error) {
      console.error('Erro no reset:', error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchStatus();
    const interval = setInterval(fetchStatus, 5000);
    return () => clearInterval(interval);
  }, []);

  if (!status) {
    return (
      <div className="bg-gradient-to-br from-purple-900 to-indigo-900 rounded-xl p-6 shadow-xl">
        <div className="flex items-center justify-center">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-white"></div>
        </div>
      </div>
    );
  }

  const statusColor = status.inertia_mode
    ? 'bg-yellow-500'
    : status.phase_locked
    ? 'bg-green-500'
    : 'bg-red-500';

  const statusText = status.inertia_mode
    ? '🛡️ MODO DE INÉRCIA DEFENSIVA'
    : status.phase_locked
    ? '✅ SINCRONIZADO'
    : '❌ DESSINCRONIZADO';

  return (
    <div className="bg-gradient-to-br from-purple-900 to-indigo-900 rounded-xl p-6 shadow-xl border-2 border-purple-500">
      <div className="flex items-center justify-between mb-4">
        <h2 className="text-2xl font-bold text-white flex items-center gap-2">
          ⚡ Sincronizador Schumann
        </h2>
        <div className={`${statusColor} w-4 h-4 rounded-full animate-pulse`}></div>
      </div>

      <div className="space-y-4">
        <div className="bg-black/30 rounded-lg p-4 backdrop-blur">
          <div className="text-sm text-purple-200 mb-2">STATUS DO SISTEMA</div>
          <div className="text-2xl font-bold text-white mb-2">{statusText}</div>
          <div className="grid grid-cols-2 gap-4 text-sm">
            <div>
              <span className="text-purple-300">Frequência:</span>
              <span className="text-white ml-2 font-mono">{status.frequency} Hz</span>
            </div>
            <div>
              <span className="text-purple-300">Período:</span>
              <span className="text-white ml-2 font-mono">{status.period.toFixed(6)}s</span>
            </div>
            <div>
              <span className="text-purple-300">Resets:</span>
              <span className="text-white ml-2 font-mono">{status.reset_count}</span>
            </div>
            <div>
              <span className="text-purple-300">Heartbeats:</span>
              <span className="text-white ml-2 font-mono">{heartbeatCount}</span>
            </div>
          </div>
        </div>

        {status.inertia_mode && (
          <div className="bg-yellow-900/30 border-2 border-yellow-500 rounded-lg p-4">
            <div className="text-yellow-300 font-bold mb-2">⚠️ MODO DE INÉRCIA DEFENSIVA ATIVO</div>
            <div className="text-yellow-200 text-sm">
              Mantendo massa defensiva: {status.defensive_mass} (Au-179)
            </div>
            <div className="text-yellow-200 text-sm">
              Aguardando recuperação de fase...
            </div>
          </div>
        )}

        <div className="flex gap-2">
          <button
            onClick={executeHeartbeat}
            disabled={loading}
            className="flex-1 bg-gradient-to-r from-purple-600 to-indigo-600 hover:from-purple-700 hover:to-indigo-700 text-white font-bold py-3 px-6 rounded-lg transition-all disabled:opacity-50"
            data-testid="schumann-heartbeat-btn"
          >
            {loading ? '⏳ Processando...' : '💓 Executar Heartbeat'}
          </button>
          <button
            onClick={resetPhase}
            disabled={loading}
            className="bg-gradient-to-r from-orange-600 to-red-600 hover:from-orange-700 hover:to-red-700 text-white font-bold py-3 px-6 rounded-lg transition-all disabled:opacity-50"
            data-testid="schumann-reset-btn"
          >
            🔄 Reset
          </button>
        </div>

        <div className="text-xs text-purple-300 text-center">
          Ressonância Schumann: 7,83 Hz | Ordem 0 (Planck)
        </div>
      </div>
    </div>
  );
};

export default SchumannMonitor;