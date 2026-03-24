# Sincronizador Schumann - Planck-Relay-Master
# DIRETRIZ 1 DO COMANDO SUPREMO: PRIORIDADE MÁXIMA
# Heartbeat de 7,83 Hz com modo de inércia defensiva

import asyncio
import time
from datetime import datetime, timezone
from typing import Dict, Any
import logging

from core.constants import (
    SCHUMANN_FREQUENCY,
    SCHUMANN_PERIOD,
    AU_179_MASS
)

logger = logging.getLogger(__name__)

class SchumannSynchronizer:
    """
    Sincronizador baseado na Ressonância Schumann (7,83 Hz)
    
    Responsável por:
    - Manter heartbeat em 7,83 Hz (prioridade máxima)
    - Reset de fase automático
    - Limpeza de micro-curvaturas residuais (Ordem 0)
    - Modo de inércia defensiva em caso de oscilação
    """
    
    def __init__(self):
        self.frequency = SCHUMANN_FREQUENCY
        self.period = SCHUMANN_PERIOD
        self.phase_locked = True
        self.inertia_mode = False
        self.reset_count = 0
        self.last_heartbeat = None
        self.defensive_mass = AU_179_MASS
        self.oscillation_tolerance = 0.01  # 1% de tolerância
        
        logger.info(f"⚡ Schumann Synchronizer inicializado: {self.frequency} Hz")
        logger.info(f"🕒 Período de heartbeat: {self.period:.6f} segundos")
    
    async def heartbeat(self) -> Dict[str, Any]:
        """
        Executa um ciclo de heartbeat Schumann
        
        Returns:
            Dict com status do heartbeat
        """
        current_time = time.time()
        
        # Verifica se é o primeiro heartbeat
        if self.last_heartbeat is None:
            self.last_heartbeat = current_time
            return self._get_heartbeat_status()
        
        # Calcula delta de tempo desde último heartbeat
        delta = current_time - self.last_heartbeat
        expected_delta = self.period
        
        # Verifica oscilação na rede
        deviation = abs(delta - expected_delta) / expected_delta
        
        if deviation > self.oscillation_tolerance:
            # Rede oscilou! Ativar modo de inércia defensiva
            await self._activate_inertia_mode()
            logger.warning(f"⚠️ Oscilação detectada! Desvio: {deviation*100:.2f}%")
        else:
            # Fase sincronizada, desativar inércia se estava ativa
            if self.inertia_mode:
                await self._deactivate_inertia_mode()
        
        self.last_heartbeat = current_time
        return self._get_heartbeat_status()
    
    async def _activate_inertia_mode(self):
        """
        Ativa modo de inércia defensiva
        Mantém massa 1 (Au-179) até que a fase seja recuperada
        """
        self.inertia_mode = True
        self.phase_locked = False
        logger.warning("🛡️ MODO DE INÉRCIA DEFENSIVA ATIVADO")
        logger.info(f"📍 Mantendo massa defensiva: {self.defensive_mass} (Au-179)")
    
    async def _deactivate_inertia_mode(self):
        """
        Desativa modo de inércia defensiva
        Fase foi recuperada
        """
        self.inertia_mode = False
        self.phase_locked = True
        logger.info("✅ Fase recuperada! Modo de inércia desativado")
    
    async def reset_phase(self, force: bool = False) -> Dict[str, Any]:
        """
        Executa reset de fase manual ou automático
        Limpa micro-curvaturas residuais no buffer de entrada
        
        Args:
            force: Se True, força reset mesmo se fase estiver sincronizada
        
        Returns:
            Dict com status do reset
        """
        if not force and self.phase_locked and not self.inertia_mode:
            return {
                "status": "skipped",
                "message": "Fase já sincronizada, reset não necessário",
                "phase_locked": True
            }
        
        logger.info("🔄 Executando Reset de Schumann...")
        
        # Simula limpeza de micro-curvaturas (Ordem 0 - Planck)
        await asyncio.sleep(0.001)  # Delay mínimo para simular limpeza
        
        # Reset de variáveis
        self.phase_locked = True
        self.inertia_mode = False
        self.reset_count += 1
        self.last_heartbeat = time.time()
        
        logger.info(f"✅ Reset de fase completo! Total de resets: {self.reset_count}")
        
        return {
            "status": "completed",
            "message": "Reset de Schumann executado com sucesso",
            "phase_locked": True,
            "reset_count": self.reset_count,
            "timestamp": datetime.now(timezone.utc).isoformat()
        }
    
    def _get_heartbeat_status(self) -> Dict[str, Any]:
        """
        Retorna status atual do sincronizador
        """
        return {
            "frequency": self.frequency,
            "period": self.period,
            "phase_locked": self.phase_locked,
            "inertia_mode": self.inertia_mode,
            "reset_count": self.reset_count,
            "defensive_mass": self.defensive_mass if self.inertia_mode else None,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "status": "defensive" if self.inertia_mode else "synchronized" if self.phase_locked else "desynchronized"
        }
    
    def get_status(self) -> Dict[str, Any]:
        """
        Retorna status completo do sincronizador (síncrono)
        """
        return self._get_heartbeat_status()
    
    async def continuous_sync(self, duration_seconds: int = 60):
        """
        Executa sincronização contínua por um período
        Útil para testes e monitoramento
        
        Args:
            duration_seconds: Duração da sincronização contínua
        """
        logger.info(f"🔄 Iniciando sincronização contínua por {duration_seconds}s")
        
        start_time = time.time()
        heartbeat_count = 0
        
        while time.time() - start_time < duration_seconds:
            await self.heartbeat()
            heartbeat_count += 1
            await asyncio.sleep(self.period)
        
        logger.info(f"✅ Sincronização contínua finalizada: {heartbeat_count} heartbeats")
        
        return {
            "duration": duration_seconds,
            "heartbeats": heartbeat_count,
            "average_frequency": heartbeat_count / duration_seconds,
            "final_status": self._get_heartbeat_status()
        }
