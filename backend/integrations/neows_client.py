# Cliente NASA NeoWs API - Planck-Relay-Master
import aiohttp
import logging
from typing import List, Optional, Dict, Any
from datetime import datetime, date, timedelta

from models.nasa.nasa_models import NearEarthObject

logger = logging.getLogger(__name__)

class NeoWsClient:
    """Cliente assíncrono para NASA NeoWs API"""
    
    BASE_URL = "https://api.nasa.gov/neo/rest/v1"
    # Chave demo - em produção usar chave registrada
    API_KEY = "DEMO_KEY"
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or self.API_KEY
        self.session = None
    
    async def get_session(self) -> aiohttp.ClientSession:
        """Obtém ou cria sessão aiohttp"""
        if self.session is None:
            self.session = aiohttp.ClientSession()
        return self.session
    
    async def get_feed(self, start_date: str, end_date: Optional[str] = None) -> List[NearEarthObject]:
        """
        Obtém objetos próximos da Terra por data
        
        Args:
            start_date: Data inicial (YYYY-MM-DD)
            end_date: Data final (YYYY-MM-DD), padrão = start_date
        
        Returns:
            Lista de NearEarthObject
        """
        
        if not end_date:
            end_date = start_date
        
        session = await self.get_session()
        url = f"{self.BASE_URL}/feed"
        params = {
            "start_date": start_date,
            "end_date": end_date,
            "api_key": self.api_key
        }
        
        try:
            logger.info(f"🌌 Consultando NeoWs feed: {start_date} - {end_date}")
            
            async with session.get(
                url,
                params=params,
                timeout=aiohttp.ClientTimeout(total=30)
            ) as response:
                if response.status != 200:
                    error_text = await response.text()
                    logger.error(f"NeoWs erro {response.status}: {error_text[:200]}")
                    raise Exception(f"NeoWs API status {response.status}")
                
                data = await response.json()
                objects = self._parse_feed_response(data)
                
                logger.info(f"✅ {len(objects)} objetos encontrados")
                return objects
        
        except aiohttp.ClientError as e:
            logger.error(f"Erro de rede NeoWs: {str(e)}")
            raise Exception(f"Falha ao conectar NeoWs API: {str(e)}")
        except Exception as e:
            logger.error(f"Erro ao obter feed NeoWs: {str(e)}")
            raise
    
    async def get_asteroid(self, asteroid_id: str) -> NearEarthObject:
        """
        Obtém dados de asteroid específico
        
        Args:
            asteroid_id: ID do asteroid
        
        Returns:
            NearEarthObject com dados detalhados
        """
        
        session = await self.get_session()
        url = f"{self.BASE_URL}/neo/{asteroid_id}"
        params = {"api_key": self.api_key}
        
        try:
            logger.info(f"🌠 Consultando asteroid: {asteroid_id}")
            
            async with session.get(
                url,
                params=params,
                timeout=aiohttp.ClientTimeout(total=30)
            ) as response:
                if response.status == 404:
                    raise ValueError(f"Asteroid {asteroid_id} não encontrado")
                elif response.status != 200:
                    raise Exception(f"NeoWs API status {response.status}")
                
                data = await response.json()
                asteroid = self._parse_asteroid_data(data)
                
                logger.info(f"✅ Dados obtidos para asteroid {asteroid_id}")
                return asteroid
        
        except ValueError:
            raise
        except Exception as e:
            logger.error(f"Erro ao obter asteroid: {str(e)}")
            raise
    
    async def get_today_asteroids(self) -> List[NearEarthObject]:
        """Obtém asteroids próximos hoje"""
        today = date.today().strftime('%Y-%m-%d')
        return await self.get_feed(today, today)
    
    def _parse_feed_response(self, data: Dict[str, Any]) -> List[NearEarthObject]:
        """Parse resposta do feed NeoWs"""
        objects = []
        
        if 'near_earth_objects' in data:
            for date_key, asteroids in data['near_earth_objects'].items():
                for asteroid_data in asteroids:
                    obj = self._parse_asteroid_data(asteroid_data)
                    objects.append(obj)
        
        return objects
    
    def _parse_asteroid_data(self, data: Dict[str, Any]) -> NearEarthObject:
        """Parse dados de asteroid individual"""
        
        # Diâmetro
        diameter = None
        if 'estimated_diameter' in data and 'meters' in data['estimated_diameter']:
            diameter = data['estimated_diameter']['meters'].get('estimated_diameter_max')
        
        # Close approach
        close_approach_date = None
        relative_velocity = None
        miss_distance = None
        
        if 'close_approach_data' in data and len(data.get('close_approach_data', [])) > 0:
            approach = data['close_approach_data'][0]
            close_approach_date = approach.get('close_approach_date')
            
            if 'relative_velocity' in approach:
                relative_velocity = float(
                    approach['relative_velocity'].get('kilometers_per_second', 0)
                )
            
            if 'miss_distance' in approach:
                miss_distance = float(
                    approach['miss_distance'].get('kilometers', 0)
                )
        
        return NearEarthObject(
            id=data.get('id', ''),
            name=data.get('name', ''),
            absolute_magnitude=data.get('absolute_magnitude_h'),
            diameter_meters=diameter,
            is_potentially_hazardous=data.get('is_potentially_hazardous_asteroid', False),
            close_approach_date=close_approach_date,
            relative_velocity_km_s=relative_velocity,
            miss_distance_km=miss_distance
        )
    
    async def close(self):
        """Fecha sessão aiohttp"""
        if self.session:
            await self.session.close()
