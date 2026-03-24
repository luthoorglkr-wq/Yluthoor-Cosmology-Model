# Analisador de Supernovas - Planck-Relay-Master
# Busca pelo Pulso de Paridade no Catálogo Pantheon

import json
import logging
from typing import List, Dict, Any, Tuple
from pathlib import Path

logger = logging.getLogger(__name__)

# Constantes do sistema
FRICTION_FACTOR = 0.9091
INVERSION_POINT = 0.5505
FRACTAL_DECIMAL = 2.3648166
ATLAS_SUPPORT = 173.1046  # Interseção Fractal × Hubble
EARTH_AXIS = 1.0

class SupernovaAnalyzer:
    """
    Analisador de Supernovas para Busca de Pulso de Paridade
    
    Procura supernovas cujo redshift (z), quando corrigido pela fricção 0,9091,
    resulta no ponto de inversão 0,5505
    """
    
    def __init__(self, catalog_path: str = "/app/backend/data/supernova_catalog.txt"):
        self.catalog_path = Path(catalog_path)
        self.supernovas = []
        self.load_catalog()
    
    def load_catalog(self):
        """Carrega catálogo de supernovas"""
        try:
            if not self.catalog_path.exists():
                logger.warning(f"Catálogo não encontrado: {self.catalog_path}")
                return
            
            with open(self.catalog_path, 'r') as f:
                lines = f.readlines()
            
            # Parse do formato texto
            for line in lines[1:]:  # Pula cabeçalho
                if line.strip():
                    parts = line.strip().split()
                    if len(parts) >= 5:
                        sn = {
                            'nome': parts[0],
                            'zcmb': float(parts[1]),
                            'zhel': float(parts[2]),
                            'dz': float(parts[3]),
                            'mb': float(parts[4]),
                            'dmb': float(parts[5]) if len(parts) > 5 else 0.0
                        }
                        self.supernovas.append(sn)
            
            logger.info(f"📊 Catálogo carregado: {len(self.supernovas)} supernovas")
        
        except Exception as e:
            logger.error(f"Erro ao carregar catálogo: {e}")
    
    def find_parity_pulse(self, tolerance: float = 0.01) -> List[Dict[str, Any]]:
        """
        Busca Supernova de Paridade
        
        Condição: z × 0,9091 ≈ 0,5505
        Portanto: z ≈ 0,5505 / 0,9091 = 0,6054
        
        Args:
            tolerance: Tolerância para matching (padrão 1%)
        
        Returns:
            Lista de supernovas candidatas
        """
        target_z = INVERSION_POINT / FRICTION_FACTOR
        logger.info(f"🔍 Buscando Pulso de Paridade: z_alvo = {target_z:.6f}")
        
        candidates = []
        
        for sn in self.supernovas:
            z = sn['zcmb']
            z_corrected = z * FRICTION_FACTOR
            
            # Verifica se z corrigido está próximo do ponto de inversão
            deviation = abs(z_corrected - INVERSION_POINT) / INVERSION_POINT
            
            if deviation <= tolerance:
                sn_analysis = {
                    **sn,
                    'z_corrected': z_corrected,
                    'deviation_percent': deviation * 100,
                    'matches_inversion': True,
                    'parity_score': 1.0 - deviation
                }
                candidates.append(sn_analysis)
        
        # Ordena por parity_score (mais próximo primeiro)
        candidates.sort(key=lambda x: x['parity_score'], reverse=True)
        
        logger.info(f"✅ Encontradas {len(candidates)} supernovas candidatas")
        return candidates
    
    def triangulate(self, supernova: Dict[str, Any]) -> Dict[str, Any]:
        """
        Triangulação:
        Ponto 1: Terra (Eixo 1,0)
        Ponto 2: 31 Atlas (Suporte 173,1)
        Ponto 3: Supernova de Paridade
        
        Args:
            supernova: Dados da supernova
        
        Returns:
            Dados de triangulação
        """
        z = supernova['zcmb']
        z_corrected = supernova.get('z_corrected', z * FRICTION_FACTOR)
        
        # Calcula distância usando Hubble (aproximação simplificada)
        # d = c × z / H0  (em Mpc)
        c = 299792.458  # km/s
        H0 = 73.2  # km/s/Mpc (Constante Hubble)
        distance_mpc = (c * z) / H0
        
        # Vetores de triangulação
        triangulation = {
            'point_1_earth': {
                'axis': EARTH_AXIS,
                'description': 'Terra - Observador'
            },
            'point_2_atlas': {
                'support': ATLAS_SUPPORT,
                'description': '31 Atlas - Suporte da Malha',
                'fractal_hubble_intersection': ATLAS_SUPPORT
            },
            'point_3_supernova': {
                'name': supernova['nome'],
                'z': z,
                'z_corrected': z_corrected,
                'distance_mpc': distance_mpc,
                'description': 'Supernova de Paridade'
            },
            'analysis': {
                'inversion_point': INVERSION_POINT,
                'friction_factor': FRICTION_FACTOR,
                'matches_criteria': abs(z_corrected - INVERSION_POINT) < 0.01,
                'fractal_decimal': FRACTAL_DECIMAL
            }
        }
        
        return triangulation
    
    def analyze_all(self, top_n: int = 10) -> Dict[str, Any]:
        """
        Análise completa do catálogo
        
        Args:
            top_n: Número de melhores candidatas a retornar
        
        Returns:
            Análise completa
        """
        candidates = self.find_parity_pulse(tolerance=0.05)  # 5% tolerância
        
        # Estatísticas
        all_z = [sn['zcmb'] for sn in self.supernovas]
        
        analysis = {
            'catalog_stats': {
                'total_supernovas': len(self.supernovas),
                'z_min': min(all_z) if all_z else 0,
                'z_max': max(all_z) if all_z else 0,
                'z_mean': sum(all_z) / len(all_z) if all_z else 0
            },
            'search_params': {
                'target_z': INVERSION_POINT / FRICTION_FACTOR,
                'inversion_point': INVERSION_POINT,
                'friction_factor': FRICTION_FACTOR
            },
            'candidates_found': len(candidates),
            'top_candidates': candidates[:top_n],
            'best_match': candidates[0] if candidates else None
        }
        
        if analysis['best_match']:
            analysis['triangulation'] = self.triangulate(analysis['best_match'])
        
        return analysis

# Instância global
supernova_analyzer = SupernovaAnalyzer()
