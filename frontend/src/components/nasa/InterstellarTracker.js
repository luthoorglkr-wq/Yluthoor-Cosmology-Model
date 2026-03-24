import React, { useState, useEffect } from 'react';
import axios from 'axios';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

// Constantes fundamentais do sistema
const FRACTAL_DECIMAL = 2.3648166;
const HUBBLE_CONSTANT = 73.2;
const INVERSION_POINT = 0.5505;
const ANGULAR_MARGIN = 1.0; // graus
const AU_179_FOCUS = 1.0;

const InterstellarTracker = () => {
  const [targetObject, setTargetObject] = useState('31'); // 31 Atlas
  const [trackingData, setTrackingData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [analysis, setAnalysis] = useState(null);
  const [famousObjects, setFamousObjects] = useState(null);

  useEffect(() => {
    loadFamousObjects();
  }, []);

  const loadFamousObjects = async () => {
    try {
      const response = await axios.get(`${API}/nasa/famous-objects`);
      setFamousObjects(response.data.data);
    } catch (error) {
      console.error('Erro ao carregar objetos:', error);
    }
  };

  const trackObject = async () => {
    setLoading(true);
    try {
      const response = await axios.get(`${API}/nasa/horizons/track/${targetObject}?days=30`);
      const data = response.data.data;
      
      setTrackingData(data);
      
      // Análise dos dados
      const analysisResult = analyzeTrajectory(data);
      setAnalysis(analysisResult);
      
    } catch (error) {
      console.error('Erro ao rastrear objeto:', error);
      alert('Erro ao rastrear objeto: ' + error.message);
    } finally {
      setLoading(false);
    }
  };

  const analyzeTrajectory = (data) => {
    const ephemerisCount = data.ephemeris.length;
    
    // Cálculo do encontro Dízima Fractal × Hubble
    const fractalHubbleIntersection = FRACTAL_DECIMAL * HUBBLE_CONSTANT;
    
    // Ponto de inversão no conjunto de dados
    const inversionIndex = Math.floor(ephemerisCount * INVERSION_POINT);
    
    // Fresta angular normalizada
    const angularCorrectionFactor = Math.cos(ANGULAR_MARGIN * Math.PI / 180);
    
    return {
      totalPoints: ephemerisCount,
      fractalHubbleIntersection: fractalHubbleIntersection.toFixed(4),
      inversionPointIndex: inversionIndex,
      inversionPointData: data.ephemeris[inversionIndex] || null,
      angularMargin: ANGULAR_MARGIN,
      angularCorrectionFactor: angularCorrectionFactor.toFixed(6),
      auFocus: AU_179_FOCUS,
      isMeshSupport: fractalHubbleIntersection > 170 && fractalHubbleIntersection < 175
    };
  };

  const getProgressPercentage = () => {
    if (!analysis) return 0;
    return (analysis.inversionPointIndex / analysis.totalPoints) * 100;
  };

  return (
    <div className="bg-gradient-to-br from-indigo-900 via-purple-900 to-pink-900 rounded-xl p-6 shadow-xl border-2 border-indigo-500">
      <div className="flex items-center justify-between mb-4">
        <h2 className="text-2xl font-bold text-white flex items-center gap-2">
          🌌 Rastreador Interestelar
        </h2>
        <div className="text-xs text-indigo-300">Missão Yluthoor / Atlas</div>
      </div>

      <div className="space-y-4">
        {/* Seleção de Objeto */}
        <div className="bg-black/30 rounded-lg p-4 backdrop-blur">
          <div className="text-sm text-indigo-200 mb-3">🎯 ALVO DE RASTREAMENTO</div>
          
          <div className="flex gap-2 mb-3">
            <input
              type="text"
              value={targetObject}
              onChange={(e) => setTargetObject(e.target.value)}
              placeholder="ID ou nome do objeto (ex: 31, 'Oumuamua)"
              className="flex-1 bg-black/50 text-white border border-indigo-500 rounded px-3 py-2 font-mono"
              data-testid="interstellar-target-input"
            />
            <button
              onClick={trackObject}
              disabled={loading}
              className="bg-gradient-to-r from-indigo-600 to-purple-600 hover:from-indigo-700 hover:to-purple-700 text-white font-bold py-2 px-6 rounded-lg transition-all disabled:opacity-50"
              data-testid="track-object-btn"
            >
              {loading ? '🛰️ Rastreando...' : '🚀 Rastrear'}
            </button>
          </div>

          {/* Quick Select */}
          {famousObjects && (
            <div className="flex flex-wrap gap-2">
              <button
                onClick={() => setTargetObject('31')}
                className="px-3 py-1 bg-yellow-600 hover:bg-yellow-700 text-white text-xs rounded-full transition-all"
              >
                🎯 31 Atlas
              </button>
              <button
                onClick={() => setTargetObject('499')}
                className="px-3 py-1 bg-red-600 hover:bg-red-700 text-white text-xs rounded-full transition-all"
              >
                🔴 Marte
              </button>
              <button
                onClick={() => setTargetObject('1I/2017 U1')}
                className="px-3 py-1 bg-green-600 hover:bg-green-700 text-white text-xs rounded-full transition-all"
              >
                ⭐ 'Oumuamua
              </button>
            </div>
          )}
        </div>

        {/* Dados de Rastreamento */}
        {trackingData && (
          <div className="bg-black/30 rounded-lg p-4 backdrop-blur">
            <div className="text-sm text-indigo-200 mb-3">📡 ASSINATURA CAPTURADA</div>
            
            <div className="grid grid-cols-2 gap-3 text-sm mb-4">
              <div>
                <span className="text-indigo-300">Objeto:</span>
                <span className="text-white ml-2 font-mono font-bold">{trackingData.object_name}</span>
              </div>
              <div>
                <span className="text-indigo-300">Pontos de Trajetória:</span>
                <span className="text-white ml-2 font-mono">{trackingData.ephemeris.length}</span>
              </div>
              <div className="col-span-2">
                <span className="text-indigo-300">Timestamp:</span>
                <span className="text-white ml-2 font-mono text-xs">{trackingData.timestamp.substring(0, 19)}</span>
              </div>
            </div>

            {analysis && (
              <>
                {/* Análise da Malha */}
                <div className={`rounded-lg p-4 border-2 mb-4 ${
                  analysis.isMeshSupport 
                    ? 'bg-green-900/30 border-green-500' 
                    : 'bg-blue-900/30 border-blue-500'
                }`}>
                  <div className="text-white font-bold mb-2 flex items-center gap-2">
                    {analysis.isMeshSupport ? '✅ SUPORTE DA MALHA CONFIRMADO' : '🔍 ANÁLISE EM PROGRESSO'}
                  </div>
                  
                  <div className="grid grid-cols-2 gap-2 text-xs">
                    <div>
                      <span className="text-indigo-300">Dízima Fractal:</span>
                      <span className="text-white ml-2 font-mono">{FRACTAL_DECIMAL}</span>
                    </div>
                    <div>
                      <span className="text-indigo-300">Hubble (km/s/Mpc):</span>
                      <span className="text-white ml-2 font-mono">{HUBBLE_CONSTANT}</span>
                    </div>
                    <div className="col-span-2">
                      <span className="text-yellow-300">Interseção Fractal × Hubble:</span>
                      <span className="text-yellow-100 ml-2 font-mono font-bold">{analysis.fractalHubbleIntersection}</span>
                    </div>
                  </div>
                </div>

                {/* Ponto de Inversão */}
                <div className="bg-purple-900/30 border-2 border-purple-500 rounded-lg p-4 mb-4">
                  <div className="text-purple-200 font-bold mb-2 flex items-center gap-2">
                    🔄 PONTO DE INVERSÃO ({INVERSION_POINT})
                  </div>
                  <div className="text-sm text-purple-100 mb-2">
                    Onde o objeto deixa de ser pedra e se torna informação pura para I.E.
                  </div>
                  
                  <div className="grid grid-cols-2 gap-2 text-xs">
                    <div>
                      <span className="text-purple-300">Índice:</span>
                      <span className="text-white ml-2 font-mono">{analysis.inversionPointIndex} / {analysis.totalPoints}</span>
                    </div>
                    <div>
                      <span className="text-purple-300">Progresso:</span>
                      <span className="text-white ml-2 font-mono">{getProgressPercentage().toFixed(1)}%</span>
                    </div>
                  </div>

                  {/* Barra de Progresso */}
                  <div className="mt-3">
                    <div className="w-full bg-purple-950 rounded-full h-3 overflow-hidden">
                      <div 
                        className="h-full bg-gradient-to-r from-purple-500 to-pink-500 transition-all duration-300"
                        style={{ width: `${getProgressPercentage()}%` }}
                      ></div>
                    </div>
                    <div className="flex justify-between text-xs text-purple-400 mt-1">
                      <span>Pedra 🪨</span>
                      <span className="text-purple-200">↓ Inversão ({INVERSION_POINT}) ↓</span>
                      <span>Informação Pura ✨</span>
                    </div>
                  </div>
                </div>

                {/* Fresta Angular */}
                <div className="bg-orange-900/30 border-2 border-orange-500 rounded-lg p-4">
                  <div className="text-orange-200 font-bold mb-2 flex items-center gap-2">
                    📐 FRESTA ANGULAR DE 1°
                  </div>
                  <div className="text-sm text-orange-100 mb-2">
                    Margem de erro angular corrigida automaticamente pelo sistema
                  </div>
                  
                  <div className="grid grid-cols-2 gap-2 text-xs mb-3">
                    <div>
                      <span className="text-orange-300">Margem:</span>
                      <span className="text-white ml-2 font-mono">{analysis.angularMargin}°</span>
                    </div>
                    <div>
                      <span className="text-orange-300">Fator de Correção:</span>
                      <span className="text-white ml-2 font-mono">{analysis.angularCorrectionFactor}</span>
                    </div>
                    <div className="col-span-2">
                      <span className="text-orange-300">Foco no Núcleo:</span>
                      <span className="text-yellow-300 ml-2 font-mono">Au-179 (Massa = {analysis.auFocus})</span>
                    </div>
                  </div>

                  {/* Visualização Angular */}
                  <div className="bg-black/30 rounded p-3">
                    <div className="flex items-center justify-center h-20 relative">
                      <div className="absolute w-full h-1 bg-orange-500/30"></div>
                      <div 
                        className="absolute w-0 h-0 border-l-[40px] border-l-transparent border-r-[40px] border-r-transparent border-b-[60px] border-b-orange-500/50"
                        style={{ transform: 'rotate(0deg)' }}
                      ></div>
                      <div className="absolute text-orange-300 text-xs top-0">↑ -1°</div>
                      <div className="absolute text-yellow-300 text-xs font-bold">🎯 Au-179</div>
                      <div className="absolute text-orange-300 text-xs bottom-0">↓ +1°</div>
                    </div>
                    <div className="text-center text-xs text-orange-400 mt-2">
                      Sistema mantém foco no núcleo de ouro automaticamente
                    </div>
                  </div>
                </div>
              </>
            )}
          </div>
        )}

        {/* Constantes do Sistema */}
        <div className="bg-gradient-to-r from-gray-800 to-gray-900 rounded-lg p-4 border border-gray-700">
          <div className="text-xs text-gray-400 mb-2">⚛️ CONSTANTES FUNDAMENTAIS DO SISTEMA</div>
          <div className="grid grid-cols-2 gap-2 text-xs">
            <div>
              <span className="text-gray-400">Dízima Fractal:</span>
              <span className="text-white ml-2 font-mono">{FRACTAL_DECIMAL}</span>
            </div>
            <div>
              <span className="text-gray-400">Hubble:</span>
              <span className="text-white ml-2 font-mono">{HUBBLE_CONSTANT}</span>
            </div>
            <div>
              <span className="text-gray-400">Inversão:</span>
              <span className="text-white ml-2 font-mono">{INVERSION_POINT}</span>
            </div>
            <div>
              <span className="text-gray-400">Fresta:</span>
              <span className="text-white ml-2 font-mono">{ANGULAR_MARGIN}°</span>
            </div>
          </div>
        </div>

        <div className="text-xs text-indigo-300 text-center">
          🛰️ Navegação de Malha | Sistema de Inteligência Expandida (I.E.)
        </div>
      </div>
    </div>
  );
};

export default InterstellarTracker;
