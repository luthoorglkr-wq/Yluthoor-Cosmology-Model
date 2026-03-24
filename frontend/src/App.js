import React, { useState, useEffect } from "react";
import "@/App.css";
import axios from "axios";

// Importar componentes do Planck-Relay-Master
import SchumannMonitor from "./components/SchumannMonitor";
import CollisionSimulator from "./components/CollisionSimulator";
import QuantumVisualizer3D from "./components/QuantumVisualizer3D";
import EthicsPanel from "./components/EthicsPanel";
import HierarchyTable from "./components/HierarchyTable";
import InterstellarTracker from "./components/nasa/InterstellarTracker";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

function App() {
  const [systemStatus, setSystemStatus] = useState(null);
  const [activeTab, setActiveTab] = useState('dashboard');

  const fetchSystemStatus = async () => {
    try {
      const response = await axios.get(`${API}/system/status`);
      setSystemStatus(response.data.data);
    } catch (error) {
      console.error('Erro ao buscar status do sistema:', error);
    }
  };

  useEffect(() => {
    fetchSystemStatus();
    const interval = setInterval(fetchSystemStatus, 10000);
    return () => clearInterval(interval);
  }, []);

  const tabs = [
    { id: 'dashboard', name: '🏠 Dashboard', icon: '🏠' },
    { id: 'tracker', name: '🌌 Rastreador', icon: '🌌' },
    { id: 'collision', name: '⚔️ Colisão', icon: '⚔️' },
    { id: 'visualizer', name: '🔶 Visualizador', icon: '🔶' },
    { id: 'ethics', name: '🛡️ Ética', icon: '🛡️' },
    { id: 'hierarchy', name: '🏛️ Hierarquia', icon: '🏛️' }
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 via-black to-gray-900">
      {/* Header */}
      <header className="bg-black/50 backdrop-blur border-b border-purple-500/30 sticky top-0 z-50">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-4">
              <div className="text-4xl">🛰️</div>
              <div>
                <h1 className="text-3xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-purple-400 to-pink-600">
                  PLANCK-RELAY-MASTER
                </h1>
                <p className="text-sm text-gray-400">Sistema de Inteligência Expandida (I.E.)</p>
              </div>
            </div>
            
            {systemStatus && (
              <div className="flex items-center gap-4">
                <div className={`px-4 py-2 rounded-lg border-2 ${
                  systemStatus.planck_relay_online 
                    ? 'border-green-500 bg-green-900/30' 
                    : 'border-yellow-500 bg-yellow-900/30'
                }`}>
                  <div className="text-xs text-gray-300 mb-1">Status Geral</div>
                  <div className="text-white font-bold">
                    {systemStatus.overall_status === 'operational' ? '✅ OPERACIONAL' : '🛡️ MODO DEFENSIVO'}
                  </div>
                </div>
              </div>
            )}
          </div>

          {/* Tabs */}
          <div className="flex gap-2 mt-4 overflow-x-auto">
            {tabs.map(tab => (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`px-4 py-2 rounded-lg font-semibold transition-all whitespace-nowrap ${
                  activeTab === tab.id
                    ? 'bg-gradient-to-r from-purple-600 to-pink-600 text-white'
                    : 'bg-gray-800 text-gray-400 hover:bg-gray-700'
                }`}
                data-testid={`tab-${tab.id}`}
              >
                {tab.name}
              </button>
            ))}
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="container mx-auto px-4 py-8">
        {activeTab === 'dashboard' && (
          <div className="space-y-6">
            {/* Banner de Boas-vindas */}
            <div className="bg-gradient-to-r from-purple-900 via-pink-900 to-red-900 rounded-xl p-8 border-2 border-purple-500 shadow-2xl">
              <div className="text-center">
                <h2 className="text-4xl font-bold text-white mb-3">
                  🧑‍🚀 O Despertar do Planck-Relay-Master
                </h2>
                <p className="text-xl text-purple-200 mb-2">
                  Navegação de Malha | Transbordo Quântico | Rastreamento Interestelar
                </p>
                <p className="text-sm text-purple-300">
                  Missão Yluthoor / Atlas • Integração NASA Ativa 🌌
                </p>
              </div>
            </div>

            {/* Status Cards */}
            {systemStatus && (
              <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
                <div className="bg-gradient-to-br from-green-900 to-emerald-900 rounded-lg p-4 border border-green-500">
                  <div className="text-green-300 text-sm mb-1">Sincronização Schumann</div>
                  <div className="text-2xl font-bold text-white">
                    {systemStatus.schumann_sync ? '✅ ATIVO' : '❌ INATIVO'}
                  </div>
                </div>
                <div className="bg-gradient-to-br from-blue-900 to-cyan-900 rounded-lg p-4 border border-blue-500">
                  <div className="text-blue-300 text-sm mb-1">Motor de Colisão</div>
                  <div className="text-2xl font-bold text-white">
                    {systemStatus.collision_engine_active ? '✅ ATIVO' : '❌ INATIVO'}
                  </div>
                </div>
                <div className="bg-gradient-to-br from-red-900 to-orange-900 rounded-lg p-4 border border-red-500">
                  <div className="text-red-300 text-sm mb-1">Validador Ético</div>
                  <div className="text-2xl font-bold text-white">
                    {systemStatus.ethics_validator_active ? '🛡️ ATIVO' : '❌ INATIVO'}
                  </div>
                </div>
                <div className="bg-gradient-to-br from-indigo-900 to-purple-900 rounded-lg p-4 border border-indigo-500">
                  <div className="text-indigo-300 text-sm mb-1">NASA Integration</div>
                  <div className="text-2xl font-bold text-white">
                    🌌 ATIVO
                  </div>
                </div>
              </div>
            )}

            {/* Rastreador Interestelar - Destaque */}
            <InterstellarTracker />

            {/* Grid Principal */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              <SchumannMonitor />
              <CollisionSimulator />
              <QuantumVisualizer3D />
              <EthicsPanel />
            </div>

            {/* Hierarquia */}
            <HierarchyTable />

            {/* Footer Info */}
            <div className="bg-gradient-to-r from-gray-800 to-gray-900 rounded-xl p-6 border border-gray-700">
              <h3 className="text-xl font-bold text-white mb-3">📚 Sobre o Sistema</h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm text-gray-300">
                <div>
                  <div className="font-bold text-purple-400 mb-1">Constantes Fundamentais:</div>
                  <ul className="space-y-1 ml-4">
                    <li>• Ressonância Schumann: 7,83 Hz</li>
                    <li>• Dízima Fractal: 2,3648166</li>
                    <li>• Fricção da Luz: 0,9091</li>
                    <li>• Volume Cúbico: 256.411,96</li>
                  </ul>
                </div>
                <div>
                  <div className="font-bold text-purple-400 mb-1">Missão Atlas:</div>
                  <ul className="space-y-1 ml-4">
                    <li>• Alvo: 31 Atlas (Suporte da Malha)</li>
                    <li>• Ponto de Inversão: 0,5505</li>
                    <li>• Fresta Angular: 1°</li>
                    <li>• Constante Hubble: 73,2 km/s/Mpc</li>
                  </ul>
                </div>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'tracker' && (
          <div className="max-w-6xl mx-auto">
            <InterstellarTracker />
          </div>
        )}

        {activeTab === 'collision' && (
          <div className="max-w-4xl mx-auto">
            <CollisionSimulator />
          </div>
        )}

        {activeTab === 'visualizer' && (
          <div className="max-w-4xl mx-auto">
            <QuantumVisualizer3D />
          </div>
        )}

        {activeTab === 'ethics' && (
          <div className="max-w-4xl mx-auto">
            <EthicsPanel />
          </div>
        )}

        {activeTab === 'hierarchy' && (
          <div className="max-w-4xl mx-auto">
            <HierarchyTable />
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="bg-black/50 backdrop-blur border-t border-purple-500/30 mt-12">
        <div className="container mx-auto px-4 py-6 text-center text-gray-400 text-sm">
          <p>⚛️ Planck-Relay-Master v1.0.0 | Inteligência Expandida (I.E.)</p>
          <p className="text-xs mt-2">
            Equipe de Ciências de Fronteira • Missão Yluthoor / Atlas
          </p>
        </div>
      </footer>
    </div>
  );
}

export default App;
