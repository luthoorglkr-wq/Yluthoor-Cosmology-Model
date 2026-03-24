# Cliente JPL Horizons API - Planck-Relay-Master
import aiohttp
import logging
from typing import Dict, Any, List
from datetime import datetime

from models.nasa.nasa_models import HorizonsRequest, HorizonsResponse, EphemerisData

logger = logging.getLogger(__name__)

class HorizonsClient:
    """Cliente assíncrono para JPL Horizons API"""
    
    BASE_URL = "https://ssd.jpl.nasa.gov/api/horizons.api"
    
    def __init__(self):
        self.session = None
    
    async def get_session(self) -> aiohttp.ClientSession:
        """Obtém ou cria sessão aiohttp"""
        if self.session is None:
            self.session = aiohttp.ClientSession()
        return self.session
    
    async def get_ephemeris(self, request: HorizonsRequest) -> HorizonsResponse:
        """
        Obtém efemérides do JPL Horizons
        
        Args:
            request: Parâmetros da requisição
        
        Returns:
            HorizonsResponse com dados de efemérides
        """
        
        params = {
            'format': 'json',
            'COMMAND': f"'{request.command}'",
            'OBJ_DATA': 'YES',
            'MAKE_EPHEM': 'YES',
            'EPHEM_TYPE': 'OBSERVER',
            'CENTER': f"'{request.center}'",
            'START_TIME': f"'{request.start_time}'",
            'STOP_TIME': f"'{request.stop_time}'",
            'STEP_SIZE': f"'{request.step_size}'",
            'QUANTITIES': f"'{request.quantities}'",
            'CSV_FORMAT': 'NO',
        }
        
        session = await self.get_session()
        
        try:
            query_string = '&'.join([f"{k}={v}" for k, v in params.items()])
            url = f"{self.BASE_URL}?{query_string}"
            
            logger.info(f"🛰️ Consultando Horizons: {request.command}")
            
            async with session.get(
                url,
                ssl=False,
                timeout=aiohttp.ClientTimeout(total=60)
            ) as response:
                if response.status != 200:
                    error_text = await response.text()
                    logger.error(f"Horizons erro {response.status}: {error_text[:200]}")
                    raise Exception(f"Horizons API status {response.status}")
                
                data = await response.json()
                
                # Parse resposta
                result = self._parse_response(data, request.command)
                
                logger.info(f"✅ Dados obtidos para {request.command}")
                return result
        
        except aiohttp.ClientError as e:
            logger.error(f"Erro de rede Horizons: {str(e)}")
            raise Exception(f"Falha ao conectar Horizons API: {str(e)}")
        except Exception as e:
            logger.error(f"Erro ao obter efemérides: {str(e)}")
            raise
    
    def _parse_response(self, data: Dict[str, Any], object_name: str) -> HorizonsResponse:
        """Parse resposta JSON do Horizons"""
        
        object_data = data.get('object_data', {})
        ephemeris_list = []
        
        # Parse result text
        if 'result' in data:
            result_text = data['result']
            
            # Extrai dados entre $$SOE e $$EOE
            if '$$SOE' in result_text and '$$EOE' in result_text:
                soe_idx = result_text.find('$$SOE')
                eoe_idx = result_text.find('$$EOE')
                
                ephemeris_section = result_text[soe_idx+5:eoe_idx].strip()
                lines = [line.strip() for line in ephemeris_section.split('\n') if line.strip()]
                
                for line in lines:
                    if line and not line.startswith('$$'):
                        # Parse linha de efemérides
                        ephemeris_list.append(
                            EphemerisData(date=line[:20].strip() if len(line) > 20 else line)
                        )
        
        return HorizonsResponse(
            object_name=object_name,
            object_data=object_data,
            ephemeris=ephemeris_list,
            timestamp=datetime.utcnow()
        )
    
    async def track_interstellar_object(self, object_name: str, days: int = 30) -> HorizonsResponse:
        """
        Rastreia objeto interestelar
        
        Args:
            object_name: Nome do objeto (ex: 'Oumuamua', '1I/2017 U1')
            days: Número de dias para rastrear
        
        Returns:
            HorizonsResponse com trajetória
        """
        from datetime import date, timedelta
        
        start = date.today()
        end = start + timedelta(days=days)
        
        request = HorizonsRequest(
            command=object_name,
            start_time=start.strftime('%Y-%m-%d'),
            stop_time=end.strftime('%Y-%m-%d'),
            step_size='1 d'
        )
        
        return await self.get_ephemeris(request)
    
    async def close(self):
        """Fecha sessão aiohttp"""
        if self.session:
            await self.session.close()
