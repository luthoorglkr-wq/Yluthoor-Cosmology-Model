import React, { useState } from 'react';
import axios from 'axios';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const CollisionSimulator = () => {
  const [inputs, setInputs] = useState({
    a: 32,
    b: 1,
    projectile: 32,
    apply_friction: true
  });
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleInputChange = (e) => {
    const { name, value, type, checked } = e.target;
    setInputs(prev => ({
      ...prev,
      [name]: type === 'checkbox' ? checked : parseFloat(value) || 0
    }));
  };

  const calculateCollision = async () => {
    setLoading(true);
    try {
      const response = await axios.post(`${API}/collision/calculate`, inputs);
      setResult(response.data.data);
    } catch (error) {
      console.error('Erro ao calcular colisão:', error);
      alert('Erro ao calcular colisão: ' + error.message);
    } finally {
      setLoading(false);
    }
  };

  const validateStandard = async () => {
    setLoading(true);
    try {
      const response = await axios.get(`${API}/collision/validate-standard`);
      setResult(response.data.data);
      setInputs({
        a: 32,
        b: 1,
        projectile: 32,
        apply_friction: true
      });
    } catch (error) {
      console.error('Erro na validação padrão:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-gradient-to-br from-blue-900 to-cyan-900 rounded-xl p-6 shadow-xl border-2 border-blue-500">
      <div className="flex items-center justify-between mb-4">
        <h2 className="text-2xl font-bold text-white flex items-center gap-2">
          ⚔️ Motor de Colisão Quântica
        </h2>
      </div>

      <div className="space-y-4">
        <div className="bg-black/30 rounded-lg p-4 backdrop-blur">
          <div className="text-sm text-blue-200 mb-3">EQUAÇÃO: (A + B) - PROJÉTIL = MASSA INICIAL</div>
          
          <div className="grid grid-cols-3 gap-4 mb-4">
            <div>
              <label className="text-blue-300 text-sm block mb-1">Valor A</label>
              <input
                type="number"
                name="a"
                value={inputs.a}
                onChange={handleInputChange}
                className="w-full bg-black/50 text-white border border-blue-500 rounded px-3 py-2 font-mono"
                data-testid="collision-input-a"
              />
            </div>
            <div>
              <label className="text-blue-300 text-sm block mb-1">Valor B</label>
              <input
                type="number"
                name="b"
                value={inputs.b}
                onChange={handleInputChange}
                className="w-full bg-black/50 text-white border border-blue-500 rounded px-3 py-2 font-mono"
                data-testid="collision-input-b"
              />
            </div>
            <div>
              <label className="text-blue-300 text-sm block mb-1">Projétil</label>
              <input
                type="number"
                name="projectile"
                value={inputs.projectile}
                onChange={handleInputChange}
                className="w-full bg-black/50 text-white border border-blue-500 rounded px-3 py-2 font-mono"
                data-testid="collision-input-projectile"
              />
            </div>
          </div>

          <div className="flex items-center gap-2 mb-4">
            <input
              type="checkbox"
              name="apply_friction"
              checked={inputs.apply_friction}
              onChange={handleInputChange}
              className="w-4 h-4"
              data-testid="collision-friction-checkbox"
            />
            <label className="text-blue-200 text-sm">
              Aplicar Fricção da Luz (0,9091)
            </label>
          </div>

          <div className="flex gap-2">
            <button
              onClick={calculateCollision}
              disabled={loading}
              className="flex-1 bg-gradient-to-r from-blue-600 to-cyan-600 hover:from-blue-700 hover:to-cyan-700 text-white font-bold py-3 px-6 rounded-lg transition-all disabled:opacity-50"
              data-testid="collision-calculate-btn"
            >
              {loading ? '⚡ Calculando...' : '🎯 Calcular Colisão'}
            </button>
            <button
              onClick={validateStandard}
              disabled={loading}
              className="bg-gradient-to-r from-green-600 to-emerald-600 hover:from-green-700 hover:to-emerald-700 text-white font-bold py-3 px-6 rounded-lg transition-all disabled:opacity-50"
              data-testid="collision-validate-standard-btn"
            >
              ✓ Validar Padrão
            </button>
          </div>
        </div>

        {result && (
          <div className={`rounded-lg p-4 border-2 ${
            result.is_valid 
              ? 'bg-green-900/30 border-green-500' 
              : 'bg-red-900/30 border-red-500'
          }`}>
            <div className="text-white font-bold mb-3 flex items-center gap-2">
              {result.is_valid ? '✅ VALIDAÇÃO APROVADA' : '⚠️ RUÍDO DETECTADO'}
            </div>
            
            <div className="grid grid-cols-2 gap-3 text-sm mb-3">
              <div>
                <span className="text-blue-300">ID da Colisão:</span>
                <span className="text-white ml-2 font-mono">{result.collision_id}</span>
              </div>
              <div>
                <span className="text-blue-300">Resultado Bruto:</span>
                <span className="text-white ml-2 font-mono">{result.raw_result}</span>
              </div>
              <div>
                <span className="text-blue-300">Resultado Corrigido:</span>
                <span className="text-white ml-2 font-mono">{result.corrected_result}</span>
              </div>
              <div>
                <span className="text-blue-300">Massa Au-179:</span>
                <span className="text-white ml-2 font-mono">{result.au_179_mass || 'N/A'}</span>
              </div>
            </div>

            <div className={`text-sm p-2 rounded ${result.is_valid ? 'bg-green-800/30' : 'bg-red-800/30'}`}>
              {result.validation_message}
            </div>

            {result.statistics && (
              <div className="mt-3 pt-3 border-t border-blue-500/30">
                <div className="text-xs text-blue-300 mb-2">ESTATÍSTICAS</div>
                <div className="grid grid-cols-3 gap-2 text-xs">
                  <div>
                    <span className="text-blue-400">Total:</span>
                    <span className="text-white ml-1">{result.statistics.total_collisions}</span>
                  </div>
                  <div>
                    <span className="text-blue-400">Válidas:</span>
                    <span className="text-green-400 ml-1">{result.statistics.valid_collisions}</span>
                  </div>
                  <div>
                    <span className="text-blue-400">Ruído:</span>
                    <span className="text-red-400 ml-1">{result.statistics.noise_detected}</span>
                  </div>
                </div>
              </div>
            )}
          </div>
        )}

        <div className="text-xs text-blue-300 text-center">
          Coração do Transbordo | Validador de cada bit
        </div>
      </div>
    </div>
  );
};

export default CollisionSimulator;