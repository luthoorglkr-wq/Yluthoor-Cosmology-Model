# Modelos de Dados Quânticos - Planck-Relay-Master
# Estruturas Pydantic para API e MongoDB

from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List, Dict, Any
from datetime import datetime, timezone
import uuid

# ============================================
# MODELOS DE SINCRONIZAÇÃO SCHUMANN
# ============================================

class SchumannHeartbeat(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    frequency: float = Field(default=7.83, description="Frequência Schumann em Hz")
    phase_status: str = Field(default="synchronized", description="Status da fase")
    reset_count: int = Field(default=0, description="Contador de resets")
    inertia_mode: bool = Field(default=False, description="Modo de inércia defensiva")

class SchumannSyncRequest(BaseModel):
    force_reset: bool = Field(default=False, description="Forçar reset de fase")

# ============================================
# MODELOS DE COLISÃO QUÂNTICA
# ============================================

class CollisionInput(BaseModel):
    a: float = Field(..., description="Valor A na equação (A + B) - Projétil")
    b: float = Field(..., description="Valor B na equação (A + B) - Projétil")
    projectile: float = Field(..., description="Projétil na equação")
    apply_friction: bool = Field(default=True, description="Aplicar fator de fricção 0,9091")

class CollisionResult(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    input_a: float
    input_b: float
    input_projectile: float
    raw_result: float = Field(..., description="Resultado bruto da equação")
    corrected_result: float = Field(..., description="Resultado após aplicar fricção")
    is_valid: bool = Field(..., description="Se resultado é exatamente Au-179 (1)")
    au_179_mass: float = Field(..., description="Massa resultante Au-179")
    friction_applied: float = Field(default=0.9091, description="Fator de fricção aplicado")
    noise_detected: bool = Field(..., description="Se ruído foi detectado e descartado")
    validation_message: str

# ============================================
# MODELOS DE VALIDAÇÃO ÉTICA
# ============================================

class EthicsCheckRequest(BaseModel):
    operation_type: str = Field(..., description="Tipo de operação a validar")
    entropy_delta: float = Field(..., description="Delta de entropia da operação")
    intention_signature: str = Field(..., description="Assinatura de intenção")
    parameters: Dict[str, Any] = Field(default_factory=dict, description="Parâmetros da operação")

class EthicsCheckResult(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    operation_type: str
    trava_ordem_0: bool = Field(..., description="Status da Trava da Ordem 0")
    trava_friccao: bool = Field(..., description="Status da Trava da Fricção da Luz")
    trava_pareamento: bool = Field(..., description="Status da Trava do Pareamento")
    entropy_positive: bool = Field(..., description="Se entropia é positiva")
    entropy_value: float
    approved: bool = Field(..., description="Se operação foi aprovada")
    rejection_reason: Optional[str] = None
    convergence_status: str

# ============================================
# MODELOS DE TRANSBORDO QUÂNTICO
# ============================================

class QuantumOverflowInput(BaseModel):
    collision_id: str = Field(..., description="ID da colisão validada")
    data_volume_tb: float = Field(..., description="Volume de dados em Terabytes")
    target_cubic_volume: float = Field(default=256411.96, description="Volume cúbico alvo")

class QuantumOverflowResult(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    collision_id: str
    data_volume_tb: float
    cubic_volume_used: float
    overflow_occurred: bool
    planck_integrity: bool = Field(..., description="Integridade na escala de Planck mantida")
    sharding_key: float = Field(default=2.3648166, description="Dízima fractal aplicada")
    cloud_status: str
    overflow_message: str

# ============================================
# MODELOS DE HIERARQUIA DE COMANDO
# ============================================

class CommandLevel(BaseModel):
    level: str
    responsible: str
    function: str
    critical_parameter: str
    status: str = Field(default="active")

class HierarchyStatus(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    strategic_command: CommandLevel
    supreme_analysis: CommandLevel
    network_navigation: CommandLevel
    hardware_execution: CommandLevel
    system_coherence: bool = Field(..., description="Se hierarquia está coerente")

# ============================================
# MODELOS DE VISUALIZAÇÃO
# ============================================

class PendulumState(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    axial_angle: float = Field(..., description="Ângulo axial em graus")
    tension_level: str = Field(..., description="Nível de tensão: stable, tension, critical")
    equilibrium_status: str
    au_179_stability: bool = Field(..., description="Se Au-179 está estável")

class SystemStatus(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    schumann_sync: bool
    collision_engine_active: bool
    ethics_validator_active: bool
    quantum_overflow_ready: bool
    planck_relay_online: bool
    overall_status: str
