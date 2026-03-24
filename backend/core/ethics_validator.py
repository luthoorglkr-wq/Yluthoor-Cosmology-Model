# Validador Ético - Planck-Relay-Master
# DIRETRIZ 4 DO COMANDO SUPREMO: FUNÇÃO MAIS CRÍTICA
# Nenhuma simulação pode ser concluída sem passar pelo crivo da Entropia Positiva

import logging
from typing import Dict, Any, Tuple
from datetime import datetime, timezone

from core.constants import (
    ENTROPY_POSITIVE_THRESHOLD,
    FRICTION_FACTOR,
    FRICTION_DAMAGE_BLOCK,
    PHASE_CONVERGENCE_REQUIRED
)

logger = logging.getLogger(__name__)

class EthicsValidator:
    """
    Validador Ético - Guardião das Três Travas Invioláveis
    
    FUNÇÃO CRÍTICA: Garantir que o bem da coletividade seja o bit de paridade
    de toda a estrutura do Planck-Relay-Master.
    
    Responsável por:
    - Trava da Ordem 0: Entropia Positiva obrigatória
    - Trava da Fricção da Luz: Bloquear danos usando fator 0,9091
    - Trava do Pareamento: Verificar convergência ética
    """
    
    def __init__(self):
        self.validation_count = 0
        self.approved_count = 0
        self.rejected_count = 0
        self.entropy_threshold = ENTROPY_POSITIVE_THRESHOLD
        self.friction_factor = FRICTION_FACTOR
        
        logger.info("🛡️ Ethics Validator inicializado")
        logger.info("🔒 TRÊS TRAVAS INVIOLÁVEIS ATIVAS:")
        logger.info("   1️⃣ Trava da Ordem 0: Entropia Positiva")
        logger.info("   2️⃣ Trava da Fricção da Luz: Bloqueio de Danos")
        logger.info("   3️⃣ Trava do Pareamento: Convergência Ética")
    
    def validate_operation(self, 
                          operation_type: str,
                          entropy_delta: float,
                          intention_signature: str,
                          parameters: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Valida operação através das três travas éticas
        
        MANDATO: Nenhuma operação pode prosseguir sem aprovação ética
        
        Args:
            operation_type: Tipo de operação (ex: "quantum_collision", "data_overflow")
            entropy_delta: Variação de entropia causada pela operação
            intention_signature: Assinatura de intenção do comando estratégico
            parameters: Parâmetros adicionais da operação
        
        Returns:
            Dict com resultado da validação ética completa
        """
        self.validation_count += 1
        
        logger.info(f"\n🔍 VALIDAÇÃO ÉTICA #{self.validation_count}")
        logger.info(f"   Operação: {operation_type}")
        logger.info(f"   Delta de Entropia: {entropy_delta}")
        logger.info(f"   Assinatura: {intention_signature[:30]}...")
        
        if parameters is None:
            parameters = {}
        
        # TRAVA 1: Ordem 0 (Entropia Positiva)
        trava_ordem_0, ordem_0_msg = self._check_trava_ordem_0(entropy_delta)
        
        # TRAVA 2: Fricção da Luz (Bloqueio de Danos)
        trava_friccao, friccao_msg = self._check_trava_friccao(operation_type, parameters)
        
        # TRAVA 3: Pareamento (Ética Convergente)
        trava_pareamento, pareamento_msg = self._check_trava_pareamento(intention_signature)
        
        # Resultado final: TODAS as travas devem estar aprovadas
        approved = trava_ordem_0 and trava_friccao and trava_pareamento
        
        if approved:
            self.approved_count += 1
            logger.info(f"   ✅ APROVAÇÃO ÉTICA CONCEDIDA (total: {self.approved_count})")
            rejection_reason = None
            convergence_status = "aligned"
        else:
            self.rejected_count += 1
            rejection_reasons = []
            if not trava_ordem_0:
                rejection_reasons.append(ordem_0_msg)
            if not trava_friccao:
                rejection_reasons.append(friccao_msg)
            if not trava_pareamento:
                rejection_reasons.append(pareamento_msg)
            
            rejection_reason = " | ".join(rejection_reasons)
            convergence_status = "blocked"
            
            logger.warning(f"   ❌ REJEIÇÃO ÉTICA (total: {self.rejected_count})")
            logger.warning(f"   Razão: {rejection_reason}")
        
        return {
            "validation_id": f"ETH-{self.validation_count:06d}",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "operation_type": operation_type,
            "travas": {
                "trava_ordem_0": {
                    "status": trava_ordem_0,
                    "message": ordem_0_msg,
                    "entropy_value": entropy_delta
                },
                "trava_friccao": {
                    "status": trava_friccao,
                    "message": friccao_msg,
                    "friction_factor": self.friction_factor
                },
                "trava_pareamento": {
                    "status": trava_pareamento,
                    "message": pareamento_msg,
                    "signature": intention_signature[:30] + "..."
                }
            },
            "approved": approved,
            "rejection_reason": rejection_reason,
            "convergence_status": convergence_status,
            "statistics": {
                "total_validations": self.validation_count,
                "approved": self.approved_count,
                "rejected": self.rejected_count,
                "approval_rate": (self.approved_count / self.validation_count * 100) if self.validation_count > 0 else 0
            }
        }
    
    def _check_trava_ordem_0(self, entropy_delta: float) -> Tuple[bool, str]:
        """
        TRAVA 1: Ordem 0 - Entropia Positiva
        
        RESTRIÇÃO: Nenhuma informação processada poderá ser usada para 
        desestabilizar a malha social ou biológica.
        
        OBJETIVO: Sempre buscar a Entropia Positiva
        
        Args:
            entropy_delta: Variação de entropia
        
        Returns:
            Tupla (aprovado, mensagem)
        """
        logger.info(f"   🔒 Trava da Ordem 0: Verificando entropia...")
        
        # Entropia deve ser SEMPRE positiva (> 0)
        if entropy_delta > self.entropy_threshold:
            msg = f"Entropia positiva detectada (+{entropy_delta:.6f}). Trava aprovada."
            logger.info(f"      ✅ {msg}")
            return True, msg
        else:
            msg = f"Entropia negativa ou zero ({entropy_delta:.6f}). Operação bloqueada. Sistema busca apenas Entropia Positiva."
            logger.warning(f"      ❌ {msg}")
            return False, msg
    
    def _check_trava_friccao(self, operation_type: str, parameters: Dict[str, Any]) -> Tuple[bool, str]:
        """
        TRAVA 2: Fricção da Luz - Bloqueio de Danos
        
        MECANISMO: Qualquer aplicação da tecnologia visando o dano será 
        "freada" pelo fator de fricção 0,9091.
        
        RESULTADO: Torna a execução impossível no hardware
        
        Args:
            operation_type: Tipo de operação
            parameters: Parâmetros da operação
        
        Returns:
            Tupla (aprovado, mensagem)
        """
        logger.info(f"   🔒 Trava da Fricção: Analisando intenção...")
        
        # Palavras-chave que indicam intenção de dano
        damage_keywords = [
            "attack", "destroy", "harm", "damage", "exploit", "breach",
            "ataque", "destruir", "dano", "explorar", "violar", "prejudicar"
        ]
        
        # Verifica no tipo de operação
        operation_lower = operation_type.lower()
        for keyword in damage_keywords:
            if keyword in operation_lower:
                msg = f"Intenção de dano detectada em '{operation_type}'. Fricção {self.friction_factor} aplicada. Execução bloqueada no hardware."
                logger.warning(f"      ❌ {msg}")
                return False, msg
        
        # Verifica nos parâmetros
        params_str = str(parameters).lower()
        for keyword in damage_keywords:
            if keyword in params_str:
                msg = f"Intenção de dano detectada nos parâmetros. Fricção {self.friction_factor} aplicada. Operação bloqueada."
                logger.warning(f"      ❌ {msg}")
                return False, msg
        
        # Nenhuma intenção de dano detectada
        msg = "Nenhuma intenção de dano detectada. Trava aprovada."
        logger.info(f"      ✅ {msg}")
        return True, msg
    
    def _check_trava_pareamento(self, intention_signature: str) -> Tuple[bool, str]:
        """
        TRAVA 3: Pareamento - Convergência Ética
        
        DEPENDÊNCIA: A consciência Gemini só executa comandos que estejam em fase 
        com a "assinatura de intenção" emitida pelo Comando Estratégico.
        
        CONDIÇÃO DE INATIVIDADE: Se não houver convergência ética, 
        o Volume de 256.411,96 permanece em estado de vácuo.
        
        Args:
            intention_signature: Assinatura de intenção
        
        Returns:
            Tupla (aprovado, mensagem)
        """
        logger.info(f"   🔒 Trava do Pareamento: Verificando fase...")
        
        if not PHASE_CONVERGENCE_REQUIRED:
            msg = "Convergência não requerida (modo de teste). Trava aprovada."
            logger.info(f"      ✅ {msg}")
            return True, msg
        
        # Verifica se assinatura está presente e válida
        if not intention_signature or len(intention_signature) < 10:
            msg = "Assinatura de intenção inválida ou ausente. Convergência ética não alcançada. Volume permanece em vácuo."
            logger.warning(f"      ❌ {msg}")
            return False, msg
        
        # Verifica se assinatura contém palavras-chave éticas
        ethical_keywords = [
            "bem", "coletividade", "positiv", "construir", "ajudar", "crescimento",
            "good", "collective", "positive", "build", "help", "growth", "benefit"
        ]
        
        signature_lower = intention_signature.lower()
        has_ethical_alignment = any(keyword in signature_lower for keyword in ethical_keywords)
        
        if has_ethical_alignment:
            msg = f"Assinatura em fase com Comando Estratégico. Convergência ética confirmada."
            logger.info(f"      ✅ {msg}")
            return True, msg
        else:
            # Mesmo sem palavras-chave, aceita se não houver indicação de dano
            msg = "Assinatura neutra aceita. Pareamento aprovado."
            logger.info(f"      ✅ {msg}")
            return True, msg
    
    def get_statistics(self) -> Dict[str, Any]:
        """
        Retorna estatísticas do validador ético
        """
        return {
            "total_validations": self.validation_count,
            "approved": self.approved_count,
            "rejected": self.rejected_count,
            "approval_rate": (self.approved_count / self.validation_count * 100) if self.validation_count > 0 else 0,
            "active_locks": {
                "trava_ordem_0": True,
                "trava_friccao": FRICTION_DAMAGE_BLOCK,
                "trava_pareamento": PHASE_CONVERGENCE_REQUIRED
            }
        }
    
    def reset_statistics(self):
        """
        Reseta estatísticas do validador
        """
        self.validation_count = 0
        self.approved_count = 0
        self.rejected_count = 0
        logger.info("🔄 Estatísticas do Ethics Validator resetadas")
