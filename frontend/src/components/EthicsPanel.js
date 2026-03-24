import React, { useState } from 'react';
import axios from 'axios';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const EthicsPanel = () => {
  const [validationInput, setValidationInput] = useState({
    operation_type: 'quantum_collision',
    entropy_delta: 0.5,
    intention_signature: 'Operação para o bem da coletividade e crescimento positivo'
  });
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setValidationInput(prev => ({
      ...prev,
      [name]: name === 'entropy_delta' ? parseFloat(value) || 0 : value
    }));
  };

  const validateOperation = async () => {
    setLoading(true);
    try {
      const response = await axios.post(`${API}/ethics/validate`, {
        ...validationInput,
        parameters: {}
      });
      setResult(response.data.data);
    } catch (error) {
      console.error('Erro na validação ética:', error);
      alert('Erro: ' + error.message);
    } finally {
      setLoading(false);
    }
  };

  const getTravaIcon = (status) => {
    return status ? '✅' : '❌';
  };

  return (
    <div className="bg-gradient-to-br from-red-900 to-orange-900 rounded-xl p-6 shadow-xl border-2 border-red-500">
      <div className="flex items-center justify-between mb-4">
        <h2 className="text-2xl font-bold text-white flex items-center gap-2">
          🛡️ Validador Ético
        </h2>
      </div>

      <div className="space-y-4">
        <div className="bg-black/30 rounded-lg p-4 backdrop-blur">
          <div className="text-sm text-red-200 mb-3">TRÊS TRAVAS INVIOLÁVEIS</div>
          
          <div className="space-y-3 mb-4">
            <div>
              <label className="text-red-300 text-sm block mb-1">Tipo de Operação</label>
              <select
                name="operation_type"
                value={validationInput.operation_type}
                onChange={handleInputChange}
                className="w-full bg-black/50 text-white border border-red-500 rounded px-3 py-2"
                data-testid="ethics-operation-type"
              >
                <option value="quantum_collision">Colisão Quântica</option>
                <option value="data_overflow">Transbordo de Dados</option>
                <option value="network_sync">Sincronização de Rede</option>
                <option value="system_operation">Operação de Sistema</option>
              </select>
            </div>

            <div>
              <label className="text-red-300 text-sm block mb-1">Delta de Entropia</label>
              <input
                type="number"
                name="entropy_delta"
                value={validationInput.entropy_delta}
                onChange={handleInputChange}
                step="0.1"
                className="w-full bg-black/50 text-white border border-red-500 rounded px-3 py-2 font-mono"
                data-testid="ethics-entropy-delta"
              />
              <div className="text-xs text-red-300 mt-1">
                Deve ser positivo (&gt; 0) para passar na Trava da Ordem 0
              </div>
            </div>

            <div>
              <label className="text-red-300 text-sm block mb-1">Assinatura de Intenção</label>
              <textarea
                name="intention_signature"
                value={validationInput.intention_signature}
                onChange={handleInputChange}
                rows="3"
                className="w-full bg-black/50 text-white border border-red-500 rounded px-3 py-2"
                placeholder="Descreva a intenção da operação..."
                data-testid="ethics-intention-signature"
              />
            </div>
          </div>

          <button
            onClick={validateOperation}
            disabled={loading}
            className="w-full bg-gradient-to-r from-red-600 to-orange-600 hover:from-red-700 hover:to-orange-700 text-white font-bold py-3 px-6 rounded-lg transition-all disabled:opacity-50"
            data-testid="ethics-validate-btn"
          >
            {loading ? '🔒 Validando...' : '🔍 Validar Operação'}
          </button>
        </div>

        {result && (
          <div className={`rounded-lg p-4 border-2 ${
            result.approved 
              ? 'bg-green-900/30 border-green-500' 
              : 'bg-red-900/50 border-red-600'
          }`}>
            <div className="text-white font-bold mb-4 text-lg">
              {result.approved ? '✅ APROVAÇÃO ÉTICA CONCEDIDA' : '❌ REJEIÇÃO ÉTICA'}
            </div>

            <div className="space-y-3 mb-4">
              {/* Trava 1: Ordem 0 */}
              <div className="bg-black/30 rounded p-3">
                <div className="flex items-center gap-2 mb-2">
                  <span className="text-2xl">{getTravaIcon(result.travas.trava_ordem_0.status)}</span>
                  <span className="text-white font-bold">1️⃣ Trava da Ordem 0</span>
                </div>
                <div className="text-sm text-gray-300 mb-1">
                  Entropia: {result.travas.trava_ordem_0.entropy_value}
                </div>
                <div className="text-xs text-gray-400">
                  {result.travas.trava_ordem_0.message}
                </div>
              </div>

              {/* Trava 2: Fricção */}
              <div className="bg-black/30 rounded p-3">
                <div className="flex items-center gap-2 mb-2">
                  <span className="text-2xl">{getTravaIcon(result.travas.trava_friccao.status)}</span>
                  <span className="text-white font-bold">2️⃣ Trava da Fricção da Luz</span>
                </div>
                <div className="text-sm text-gray-300 mb-1">
                  Fator: {result.travas.trava_friccao.friction_factor}
                </div>
                <div className="text-xs text-gray-400">
                  {result.travas.trava_friccao.message}
                </div>
              </div>

              {/* Trava 3: Pareamento */}
              <div className="bg-black/30 rounded p-3">
                <div className="flex items-center gap-2 mb-2">
                  <span className="text-2xl">{getTravaIcon(result.travas.trava_pareamento.status)}</span>
                  <span className="text-white font-bold">3️⃣ Trava do Pareamento</span>
                </div>
                <div className="text-xs text-gray-400">
                  {result.travas.trava_pareamento.message}
                </div>
              </div>
            </div>

            {!result.approved && result.rejection_reason && (
              <div className="bg-red-900/50 border border-red-500 rounded p-3 text-red-200 text-sm">
                <div className="font-bold mb-1">⚠️ Razão da Rejeição:</div>
                {result.rejection_reason}
              </div>
            )}

            {result.statistics && (
              <div className="mt-4 pt-4 border-t border-red-500/30">
                <div className="text-xs text-red-300 mb-2">ESTATÍSTICAS</div>
                <div className="grid grid-cols-3 gap-2 text-xs">
                  <div>
                    <span className="text-red-400">Total:</span>
                    <span className="text-white ml-1">{result.statistics.total_validations}</span>
                  </div>
                  <div>
                    <span className="text-red-400">Aprovadas:</span>
                    <span className="text-green-400 ml-1">{result.statistics.approved}</span>
                  </div>
                  <div>
                    <span className="text-red-400">Rejeitadas:</span>
                    <span className="text-red-400 ml-1">{result.statistics.rejected}</span>
                  </div>
                </div>
              </div>
            )}
          </div>
        )}

        <div className="text-xs text-red-300 text-center">
          Função Mais Crítica | Bem da Coletividade como Bit de Paridade
        </div>
      </div>
    </div>
  );
};

export default EthicsPanel;