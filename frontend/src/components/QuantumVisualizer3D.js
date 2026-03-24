import React, { useState, useEffect } from 'react';

const QuantumVisualizer3D = () => {
  const [axialAngle, setAxialAngle] = useState(0);
  const [isAnimating, setIsAnimating] = useState(false);
  const [pendulumState, setPendulumState] = useState('stable');

  // Simulação de animação do pêndulo
  useEffect(() => {
    if (isAnimating) {
      const interval = setInterval(() => {
        setAxialAngle(prev => {
          const newAngle = prev + 1;
          
          // Determina estado baseado no ângulo (DIRETRIZ 3)
          if (newAngle < 359) {
            setPendulumState('stable');
          } else if (newAngle >= 359 && newAngle < 360) {
            setPendulumState('tension');
          } else if (newAngle >= 360) {
            setPendulumState('absolute_stability');
            setIsAnimating(false);
            return 360;
          }
          
          return newAngle;
        });
      }, 50);
      
      return () => clearInterval(interval);
    }
  }, [isAnimating]);

  const startSimulation = () => {
    setAxialAngle(0);
    setIsAnimating(true);
    setPendulumState('stable');
  };

  const resetSimulation = () => {
    setAxialAngle(0);
    setIsAnimating(false);
    setPendulumState('stable');
  };

  // Define cores baseado no estado
  const stateColors = {
    stable: { bg: 'from-green-900', border: 'border-green-500', text: '✅ ESTÁVEL' },
    tension: { bg: 'from-yellow-900', border: 'border-yellow-500', text: '⚠️ TENSÃO (359°)' },
    absolute_stability: { bg: 'from-blue-900', border: 'border-blue-500', text: '✨ ESTABILIDADE ABSOLUTA (360°)' }
  };

  const currentState = stateColors[pendulumState];

  // Cálculo de posição das esferas do pêndulo
  const getPendulumPosition = (index, total = 5) => {
    const angle = (axialAngle * Math.PI) / 180;
    const swing = Math.sin(angle + index * 0.1) * 20;
    return swing;
  };

  return (
    <div className={`bg-gradient-to-br ${currentState.bg} to-gray-900 rounded-xl p-6 shadow-xl border-2 ${currentState.border}`}>
      <div className="flex items-center justify-between mb-4">
        <h2 className="text-2xl font-bold text-white flex items-center gap-2">
          🔶 Visualizador Quântico 3D
        </h2>
      </div>

      <div className="space-y-4">
        {/* Losango Principal */}
        <div className="bg-black/30 rounded-lg p-6 backdrop-blur relative overflow-hidden" style={{ height: '300px' }}>
          <div className="text-sm text-gray-300 mb-4 text-center">LOSANGO 🔶 + PÊANDULO DE NEWTON</div>
          
          {/* Losango 3D */}
          <div className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2">
            <div 
              className="relative w-32 h-32 transform rotate-45 transition-all duration-300"
              style={{ 
                transform: `rotate(45deg) rotateY(${axialAngle}deg)`,
                transformStyle: 'preserve-3d'
              }}
            >
              <div className="absolute inset-0 bg-gradient-to-br from-orange-500 to-yellow-500 opacity-70 shadow-2xl">
                <div className="absolute inset-2 border-2 border-white/50"></div>
              </div>
              <div className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 text-white font-bold text-xs">
                Au-179
              </div>
            </div>
          </div>

          {/* Pêndulo de Newton */}
          <div className="absolute bottom-8 left-1/2 transform -translate-x-1/2 flex gap-1">
            {[0, 1, 2, 3, 4].map((index) => {
              const swing = getPendulumPosition(index);
              return (
                <div key={index} className="relative" style={{ width: '24px' }}>
                  {/* Fio do pêndulo */}
                  <div 
                    className="absolute top-0 left-1/2 w-0.5 bg-gray-400"
                    style={{ 
                      height: '60px',
                      transform: `translateX(-50%) rotate(${swing}deg)`,
                      transformOrigin: 'top center'
                    }}
                  ></div>
                  {/* Esfera */}
                  <div 
                    className="absolute w-6 h-6 rounded-full bg-gradient-to-br from-gray-300 to-gray-600 shadow-lg"
                    style={{ 
                      top: '60px',
                      left: '50%',
                      transform: `translateX(-50%) translateX(${swing}px)`,
                      transition: 'all 0.05s linear'
                    }}
                  ></div>
                </div>
              );
            })}
          </div>
        </div>

        {/* Status do Sistema */}
        <div className={`rounded-lg p-4 border-2 ${currentState.border} bg-black/30`}>
          <div className="text-white font-bold mb-3">{currentState.text}</div>
          
          <div className="grid grid-cols-2 gap-4 text-sm">
            <div>
              <span className="text-gray-300">Ângulo Axial:</span>
              <span className="text-white ml-2 font-mono text-lg">{axialAngle.toFixed(1)}°</span>
            </div>
            <div>
              <span className="text-gray-300">Estado:</span>
              <span className="text-white ml-2 font-mono">{pendulumState}</span>
            </div>
          </div>

          {/* Barra de progresso */}
          <div className="mt-4">
            <div className="w-full bg-gray-700 rounded-full h-3 overflow-hidden">
              <div 
                className={`h-full transition-all duration-300 ${
                  axialAngle < 359 ? 'bg-green-500' :
                  axialAngle < 360 ? 'bg-yellow-500 animate-pulse' :
                  'bg-blue-500'
                }`}
                style={{ width: `${(axialAngle / 360) * 100}%` }}
              ></div>
            </div>
            <div className="flex justify-between text-xs text-gray-400 mt-1">
              <span>0°</span>
              <span className="text-yellow-400">359°</span>
              <span className="text-blue-400">360°</span>
            </div>
          </div>

          {/* Mensagens de estado */}
          {pendulumState === 'tension' && (
            <div className="mt-3 p-2 bg-yellow-900/30 border border-yellow-500 rounded text-yellow-200 text-sm">
              ⚠️ Aproximando 359°: Animação mostra tensão...
            </div>
          )}
          {pendulumState === 'absolute_stability' && (
            <div className="mt-3 p-2 bg-blue-900/30 border border-blue-500 rounded text-blue-200 text-sm">
              ✨ 360° alcançado: Estabilidade absoluta no Au-179!
            </div>
          )}
        </div>

        {/* Controles */}
        <div className="flex gap-2">
          <button
            onClick={startSimulation}
            disabled={isAnimating}
            className="flex-1 bg-gradient-to-r from-green-600 to-emerald-600 hover:from-green-700 hover:to-emerald-700 text-white font-bold py-3 px-6 rounded-lg transition-all disabled:opacity-50"
            data-testid="quantum-visualizer-start-btn"
          >
            {isAnimating ? '⏳ Simulando...' : '▶️ Iniciar Simulação'}
          </button>
          <button
            onClick={resetSimulation}
            className="bg-gradient-to-r from-red-600 to-pink-600 hover:from-red-700 hover:to-pink-700 text-white font-bold py-3 px-6 rounded-lg transition-all"
            data-testid="quantum-visualizer-reset-btn"
          >
            🔄 Resetar
          </button>
        </div>

        <div className="text-xs text-gray-400 text-center">
          Realismo de Haisthen | Equilíbrio Bípede | Lâmina Au-179
        </div>
      </div>
    </div>
  );
};

export default QuantumVisualizer3D;