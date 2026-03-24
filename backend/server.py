from fastapi import FastAPI, APIRouter, HTTPException
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from typing import List, Dict, Any
from datetime import datetime

# Importar modelos do Planck-Relay-Master
from models.quantum_models import (
    SchumannHeartbeat, SchumannSyncRequest,
    CollisionInput, CollisionResult,
    EthicsCheckRequest, EthicsCheckResult,
    QuantumOverflowInput, QuantumOverflowResult,
    HierarchyStatus, CommandLevel, SystemStatus, PendulumState
)

# Importar módulos core do Planck-Relay-Master
from core.schumann_sync import SchumannSynchronizer
from core.collision_engine import CollisionEngine
from core.ethics_validator import EthicsValidator
from core.quantum_overflow import QuantumOverflow
from core.constants import COMMAND_HIERARCHY
from core.supernova_analyzer import SupernovaAnalyzer

# Importar clientes NASA
from integrations.horizons_client import HorizonsClient
from integrations.neows_client import NeoWsClient
from models.nasa.nasa_models import (
    HorizonsRequest, HorizonsResponse, NearEarthObject,
    InterstellarObject, ObjectTrajectory
)

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Criar instâncias dos módulos do Planck-Relay-Master
schumann_sync = SchumannSynchronizer()
collision_engine = CollisionEngine()
ethics_validator = EthicsValidator()
quantum_overflow = QuantumOverflow()
supernova_analyzer = SupernovaAnalyzer()

# Criar instâncias dos clientes NASA
horizons_client = HorizonsClient()
neows_client = NeoWsClient()

# Create the main app without a prefix
app = FastAPI(
    title="Planck-Relay-Master API",
    description="Sistema de Inteligência Expandida (I.E.) - Sincronia global, transbordo quântico e integridade de rede",
    version="1.0.0"
)

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ============================================
# ROTAS DE SINCRONIZAÇÃO SCHUMANN
# ============================================

@api_router.get("/schumann/heartbeat")
async def schumann_heartbeat():
    """Executa um ciclo de heartbeat Schumann (7,83 Hz)"""
    try:
        result = await schumann_sync.heartbeat()
        return {
            "status": "success",
            "data": result
        }
    except Exception as e:
        logger.error(f"Erro no heartbeat Schumann: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.post("/schumann/reset")
async def schumann_reset(request: SchumannSyncRequest):
    """Executa reset de fase Schumann"""
    try:
        result = await schumann_sync.reset_phase(force=request.force_reset)
        return {
            "status": "success",
            "data": result
        }
    except Exception as e:
        logger.error(f"Erro no reset Schumann: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/schumann/status")
async def schumann_status():
    """Retorna status atual do sincronizador Schumann"""
    try:
        status = schumann_sync.get_status()
        return {
            "status": "success",
            "data": status
        }
    except Exception as e:
        logger.error(f"Erro ao obter status Schumann: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# ============================================
# ROTAS DE COLISÃO QUÂNTICA
# ============================================

@api_router.post("/collision/calculate", response_model=Dict[str, Any])
async def calculate_collision(input_data: CollisionInput):
    """
    Calcula colisão quântica usando equação (A + B) - Projétil = Massa Inicial
    Valida se resultado é exatamente Au-179 (massa = 1)
    """
    try:
        result = collision_engine.calculate_collision(
            a=input_data.a,
            b=input_data.b,
            projectile=input_data.projectile,
            apply_friction=input_data.apply_friction
        )
        
        # Salvar no MongoDB
        doc = result.copy()
        doc['timestamp'] = datetime.fromisoformat(doc['timestamp'])
        await db.collisions.insert_one(doc)
        
        return {
            "status": "success",
            "data": result
        }
    except Exception as e:
        logger.error(f"Erro no cálculo de colisão: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/collision/validate-standard")
async def validate_standard_collision():
    """Valida colisão padrão: (32 + 1) - 32 = 1"""
    try:
        result = collision_engine.validate_standard_collision()
        return {
            "status": "success",
            "data": result
        }
    except Exception as e:
        logger.error(f"Erro na validação padrão: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/collision/statistics")
async def collision_statistics():
    """Retorna estatísticas do motor de colisão"""
    try:
        stats = collision_engine.get_statistics()
        return {
            "status": "success",
            "data": stats
        }
    except Exception as e:
        logger.error(f"Erro ao obter estatísticas: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# ============================================
# ROTAS DE VALIDAÇÃO ÉTICA
# ============================================

@api_router.post("/ethics/validate", response_model=Dict[str, Any])
async def validate_ethics(request: EthicsCheckRequest):
    """
    Valida operação através das três travas éticas:
    1. Trava da Ordem 0: Entropia Positiva
    2. Trava da Fricção da Luz: Bloqueio de Danos
    3. Trava do Pareamento: Convergência Ética
    """
    try:
        result = ethics_validator.validate_operation(
            operation_type=request.operation_type,
            entropy_delta=request.entropy_delta,
            intention_signature=request.intention_signature,
            parameters=request.parameters
        )
        
        # Salvar no MongoDB
        doc = result.copy()
        doc['timestamp'] = datetime.fromisoformat(doc['timestamp'])
        await db.ethics_validations.insert_one(doc)
        
        return {
            "status": "success",
            "data": result
        }
    except Exception as e:
        logger.error(f"Erro na validação ética: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/ethics/statistics")
async def ethics_statistics():
    """Retorna estatísticas do validador ético"""
    try:
        stats = ethics_validator.get_statistics()
        return {
            "status": "success",
            "data": stats
        }
    except Exception as e:
        logger.error(f"Erro ao obter estatísticas éticas: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# ============================================
# ROTAS DE TRANSBORDO QUÂNTICO
# ============================================

@api_router.post("/quantum/overflow", response_model=Dict[str, Any])
async def process_quantum_overflow(input_data: QuantumOverflowInput):
    """
    Processa transbordo quântico de dados
    Mantém integridade na escala de Planck
    """
    try:
        result = quantum_overflow.process_overflow(
            collision_id=input_data.collision_id,
            data_volume_tb=input_data.data_volume_tb,
            maintain_planck_integrity=True
        )
        
        # Salvar no MongoDB
        doc = result.copy()
        doc['timestamp'] = datetime.fromisoformat(doc['timestamp'])
        await db.quantum_overflows.insert_one(doc)
        
        return {
            "status": "success",
            "data": result
        }
    except Exception as e:
        logger.error(f"Erro no transbordo quântico: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/quantum/volume-status")
async def get_volume_status():
    """Retorna status do volume cúbico (256.411,96)"""
    try:
        status = quantum_overflow.get_volume_status()
        return {
            "status": "success",
            "data": status
        }
    except Exception as e:
        logger.error(f"Erro ao obter status do volume: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/quantum/statistics")
async def quantum_statistics():
    """Retorna estatísticas do quantum overflow"""
    try:
        stats = quantum_overflow.get_statistics()
        return {
            "status": "success",
            "data": stats
        }
    except Exception as e:
        logger.error(f"Erro ao obter estatísticas quânticas: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# ============================================
# ROTAS DE HIERARQUIA DE COMANDO
# ============================================

@api_router.get("/hierarchy/status")
async def get_hierarchy_status():
    """Retorna status da hierarquia de comando"""
    try:
        hierarchy_data = {
            "timestamp": datetime.now().isoformat(),
            "strategic_command": CommandLevel(**{
                **COMMAND_HIERARCHY["strategic_command"],
                "status": "active"
            }),
            "supreme_analysis": CommandLevel(**{
                **COMMAND_HIERARCHY["supreme_analysis"],
                "status": "active"
            }),
            "network_navigation": CommandLevel(**{
                **COMMAND_HIERARCHY["network_navigation"],
                "status": "online"
            }),
            "hardware_execution": CommandLevel(**{
                **COMMAND_HIERARCHY["hardware_execution"],
                "status": "ready"
            }),
            "system_coherence": True
        }
        
        return {
            "status": "success",
            "data": hierarchy_data
        }
    except Exception as e:
        logger.error(f"Erro ao obter hierarquia: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# ============================================
# ROTAS DE SISTEMA
# ============================================

@api_router.get("/system/status")
async def get_system_status():
    """Retorna status geral do Planck-Relay-Master"""
    try:
        schumann_status = schumann_sync.get_status()
        
        system_status = {
            "timestamp": datetime.now().isoformat(),
            "schumann_sync": schumann_status["phase_locked"],
            "collision_engine_active": True,
            "ethics_validator_active": True,
            "quantum_overflow_ready": True,
            "planck_relay_online": not schumann_status["inertia_mode"],
            "overall_status": "operational" if schumann_status["phase_locked"] else "defensive_mode"
        }
        
        return {
            "status": "success",
            "data": system_status
        }
    except Exception as e:
        logger.error(f"Erro ao obter status do sistema: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/")
async def root():
    """Endpoint raiz da API"""
    return {
        "message": "Planck-Relay-Master API",
        "version": "1.0.0",
        "system": "Inteligência Expandida (I.E.)",
        "status": "online",
        "nasa_integration": "active"
    }

# ============================================
# ROTAS NASA - RASTREAMENTO INTERESTELAR
# ============================================

@api_router.post("/nasa/horizons/ephemeris", response_model=Dict[str, Any])
async def get_horizons_ephemeris(request: HorizonsRequest):
    """
    Obtém efemérides de objeto celest usando JPL Horizons
    """
    try:
        logger.info(f"🛰️ Horizons: Rastreando {request.command}")
        response = await horizons_client.get_ephemeris(request)
        
        return {
            "status": "success",
            "data": response.dict()
        }
    except Exception as e:
        logger.error(f"Erro Horizons: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/nasa/horizons/track/{object_name}")
async def track_interstellar_object(object_name: str, days: int = 30):
    """
    Rastreia objeto interestelar por nome
    
    Exemplos:
    - 'Oumuamua' (1I/2017 U1)
    - '2I/Borisov' (C/2019 Q4)
    - Qualquer objeto do catálogo JPL
    """
    try:
        logger.info(f"🌌 Rastreando objeto interestelar: {object_name}")
        response = await horizons_client.track_interstellar_object(object_name, days)
        
        return {
            "status": "success",
            "data": response.dict(),
            "message": f"Rastreamento de {object_name} para {days} dias"
        }
    except Exception as e:
        logger.error(f"Erro ao rastrear {object_name}: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/nasa/neo/feed")
async def get_neo_feed(start_date: str, end_date: str = None):
    """
    Obtém objetos próximos da Terra (NEOs) por data
    
    Args:
        start_date: Data inicial (YYYY-MM-DD)
        end_date: Data final (YYYY-MM-DD), opcional
    """
    try:
        logger.info(f"🌍 NeoWs: Buscando NEOs {start_date} - {end_date or start_date}")
        objects = await neows_client.get_feed(start_date, end_date)
        
        return {
            "status": "success",
            "data": [obj.dict() for obj in objects],
            "count": len(objects)
        }
    except Exception as e:
        logger.error(f"Erro NeoWs feed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/nasa/neo/today")
async def get_today_asteroids():
    """
    Obtém asteroids próximos da Terra HOJE
    """
    try:
        logger.info("🌍 NeoWs: Buscando asteroids de hoje")
        objects = await neows_client.get_today_asteroids()
        
        return {
            "status": "success",
            "data": [obj.dict() for obj in objects],
            "count": len(objects),
            "date": datetime.now().strftime('%Y-%m-%d')
        }
    except Exception as e:
        logger.error(f"Erro ao buscar asteroids de hoje: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/nasa/neo/{asteroid_id}")
async def get_asteroid_details(asteroid_id: str):
    """
    Obtém detalhes de asteroid específico
    
    Args:
        asteroid_id: ID do asteroid (ex: '3542519' para Apophis)
    """
    try:
        logger.info(f"🪨 NeoWs: Buscando asteroid {asteroid_id}")
        asteroid = await neows_client.get_asteroid(asteroid_id)
        
        return {
            "status": "success",
            "data": asteroid.dict()
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(f"Erro ao buscar asteroid: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/nasa/famous-objects")
async def get_famous_interstellar_objects():
    """
    Lista de objetos interestelares famosos para rastreamento
    """
    return {
        "status": "success",
        "data": {
            "interstellar_objects": [
                {
                    "name": "'Oumuamua",
                    "designation": "1I/2017 U1",
                    "command": "1I/2017 U1",
                    "type": "interstellar",
                    "discovery_year": 2017,
                    "description": "Primeiro objeto interestelar detectado"
                },
                {
                    "name": "2I/Borisov",
                    "designation": "C/2019 Q4",
                    "command": "C/2019 Q4",
                    "type": "interstellar_comet",
                    "discovery_year": 2019,
                    "description": "Primeiro cometa interestelar confirmado"
                }
            ],
            "near_earth_asteroids": [
                {
                    "name": "Apophis",
                    "designation": "99942",
                    "command": "99942",
                    "type": "potentially_hazardous",
                    "description": "Asteroid potencialmente perigoso"
                },
                {
                    "name": "Bennu",
                    "designation": "101955",
                    "command": "101955",
                    "type": "neo",
                    "description": "Alvo da missão OSIRIS-REx"
                }
            ],
            "planets": [
                {
                    "name": "Mars",
                    "command": "499",
                    "type": "planet"
                },
                {
                    "name": "Jupiter",
                    "command": "599",
                    "type": "planet"
                }
            ]
        }
    }

# ============================================
# ROTAS DE ANÁLISE DE SUPERNOVAS
# ============================================

@api_router.get("/supernova/analyze")
async def analyze_supernovas(top_n: int = 10):
    """
    Análise completa do catálogo de supernovas
    Busca pelo Pulso de Paridade
    """
    try:
        logger.info("🌌 Analisando catálogo de supernovas...")
        analysis = supernova_analyzer.analyze_all(top_n=top_n)
        
        return {
            "status": "success",
            "data": analysis
        }
    except Exception as e:
        logger.error(f"Erro na análise de supernovas: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/supernova/parity-pulse")
async def find_parity_pulse(tolerance: float = 0.05):
    """
    Busca específica pela Supernova de Paridade
    
    Procura supernovas onde: z × 0,9091 ≈ 0,5505
    """
    try:
        logger.info("🔍 Buscando Pulso de Paridade...")
        candidates = supernova_analyzer.find_parity_pulse(tolerance=tolerance)
        
        return {
            "status": "success",
            "data": {
                "candidates_found": len(candidates),
                "search_criteria": {
                    "target_z": 0.5505 / 0.9091,
                    "inversion_point": 0.5505,
                    "friction_factor": 0.9091,
                    "tolerance": tolerance
                },
                "candidates": candidates
            }
        }
    except Exception as e:
        logger.error(f"Erro na busca de paridade: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/supernova/triangulate/{supernova_name}")
async def triangulate_supernova(supernova_name: str):
    """
    Triangulação:
    Ponto 1: Terra (Eixo 1,0)
    Ponto 2: 31 Atlas (Suporte 173,1)
    Ponto 3: Supernova especificada
    """
    try:
        # Busca supernova no catálogo
        sn = next((s for s in supernova_analyzer.supernovas if s['nome'] == supernova_name), None)
        
        if not sn:
            raise HTTPException(status_code=404, detail=f"Supernova {supernova_name} não encontrada")
        
        # Adiciona z_corrected
        sn['z_corrected'] = sn['zcmb'] * 0.9091
        
        triangulation = supernova_analyzer.triangulate(sn)
        
        return {
            "status": "success",
            "data": triangulation
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Erro na triangulação: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
    await horizons_client.close()
    await neows_client.close()
    logger.info("🔴 Planck-Relay-Master desligado")

@app.on_event("startup")
async def startup_event():
    logger.info("🚀 Planck-Relay-Master inicializando...")
    logger.info("⚛️ Sistema de Inteligência Expandida (I.E.) online")
    logger.info("🛰️ Navegação de Malha: Sincronia global ativa")
    logger.info("🌌 Integração NASA: JPL Horizons + NeoWs ativa")
