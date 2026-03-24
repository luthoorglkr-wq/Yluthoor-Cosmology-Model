# Modelos de Dados NASA - Integração Planck-Relay-Master
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum

class ObjectType(str, Enum):
    """Tipos de objetos celestiais"""
    ASTEROID = "asteroid"
    COMET = "comet"
    INTERSTELLAR = "interstellar"
    PLANET = "planet"
    SPACECRAFT = "spacecraft"

class InterstellarObject(BaseModel):
    """Objeto interestelar"""
    id: str = Field(..., description="Identificador do objeto")
    name: str = Field(..., description="Nome do objeto")
    object_type: ObjectType = Field(..., description="Tipo de objeto")
    discovery_date: Optional[str] = Field(None, description="Data de descoberta")
    velocity_km_s: Optional[float] = Field(None, description="Velocidade em km/s")
    distance_au: Optional[float] = Field(None, description="Distância em UA")
    ra: Optional[float] = Field(None, description="Ascensão Reta (graus)")
    dec: Optional[float] = Field(None, description="Declinação (graus)")
    eccentricity: Optional[float] = Field(None, description="Excentricidade orbital")
    inclination: Optional[float] = Field(None, description="Inclinação orbital (graus)")
    mass_kg: Optional[float] = Field(None, description="Massa estimada (kg)")
    diameter_km: Optional[float] = Field(None, description="Diâmetro estimado (km)")

class HorizonsRequest(BaseModel):
    """Requisição para JPL Horizons API"""
    command: str = Field(..., description="Identificador do objeto (nome ou número)")
    center: str = Field(default="500@399", description="Centro de observação (padrão: Terra)")
    start_time: str = Field(..., description="Data inicial (YYYY-MM-DD)")
    stop_time: str = Field(..., description="Data final (YYYY-MM-DD)")
    step_size: str = Field(default="1 d", description="Intervalo de tempo")
    quantities: str = Field(
        default="1,9,20,23,24,29",
        description="Quantidades a calcular"
    )

class EphemerisData(BaseModel):
    """Dados de efemérides"""
    date: str
    ra: Optional[float] = None
    dec: Optional[float] = None
    distance_au: Optional[float] = None
    velocity_km_s: Optional[float] = None
    magnitude: Optional[float] = None

class HorizonsResponse(BaseModel):
    """Resposta do JPL Horizons"""
    object_name: str
    object_data: dict
    ephemeris: List[EphemerisData]
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class NearEarthObject(BaseModel):
    """Objeto próximo da Terra (NEO)"""
    id: str
    name: str
    absolute_magnitude: Optional[float] = None
    diameter_meters: Optional[float] = None
    is_potentially_hazardous: bool = False
    close_approach_date: Optional[str] = None
    relative_velocity_km_s: Optional[float] = None
    miss_distance_km: Optional[float] = None

class ObjectTrajectory(BaseModel):
    """Trajetória calculada do objeto"""
    object_id: str
    object_name: str
    trajectory_points: List[dict]
    origin_system: Optional[str] = Field(None, description="Sistema de origem estimado")
    entry_angle: Optional[float] = Field(None, description="Ângulo de entrada (graus)")
    hyperbolic_excess_velocity: Optional[float] = Field(
        None,
        description="Velocidade hiperbólica em km/s"
    )
    calculated_at: datetime = Field(default_factory=datetime.utcnow)
