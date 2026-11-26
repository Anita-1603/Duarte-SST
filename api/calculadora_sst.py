from http.server import BaseHTTPRequestHandler
from urllib.parse import parse_qs
from html import escape


# =====================================================
# 1. SERVICIOS DISPONIBLES
# =====================================================

SERVICIOS_SST = {
    "650000": "Diseño e Implementación SG-SST",
    "280000": "Matriz de EPP y Capacitación",
    "350000": "Inspecciones y Auditoría en Campo",
    "480000": "Plan de Prevención y Emergencias",
}


# =====================================================
# 2. CÓDIGOS PROMOCIONALES
# =====================================================

CODIGOS_PROMO = {
    "PYME20": 0.20,
}


# =====================================================
# 3. FUNCIÓN PARA CALCULAR LA COTIZACIÓN
# =======================…