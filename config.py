# config.py

# ===== API LIMITS =====
DEFAULT_RESULTS_LIMIT = 5
MAX_RESULTS_LIMIT = 100000000
MAX_RUNTIME_SECONDS = 6000000000
MAX_REQUESTS_PER_HOUR = 2000

# ===== CACHE SETTINGS =====
CACHE_ENABLED = True
CACHE_EXPIRY_HOURS = 24
CACHE_FOLDER = "cache/data"

# ===== OUTPUT FORMATS =====
ALLOWED_OUTPUT_FORMATS = ["json", "csv", "excel"]

# ===== APP SETTINGS =====
APP_NAME = "Google Maps Business Scraper API"
DEBUG = True
