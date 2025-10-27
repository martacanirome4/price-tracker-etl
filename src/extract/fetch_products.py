import requests
import json
from datetime import datetime
import os

class ProductExtractor:

    """Extrae datos de productos desde Fake Store API"""

    def __init__(self, source):
        self.base_url = "https://fakestoreapi.com"
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    """Vamos a usar la librería requests para hacer las peticiones HTTP ---- investigar"""

