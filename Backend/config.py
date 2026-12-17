"""
config.py — All constants and hardware configuration for PlantMind AI.
Change values here to affect the whole application.
"""
import os
import board
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")

# ── Timing intervals ──────────────────────────────────────────────────────────
CAPTURE_INTERVAL_SECONDS = 86400                   # capture images every 24 hours
HEALTH_CHECK_INTERVAL_SECONDS = 86400              # call Plant.id API every 24 hours
RESOURCES_CONSUMPTION_LOG_AND_RESET_INTERVAL = 1   # hours between resource log & reset

# ── Hardware pin assignments ──────────────────────────────────────────────────
DHT22_PIN               = board.D26
WATER_FLOW_SENSOR_PIN   = 12
ADS1115_SOIL_CH         = 0
ADS1115_LIGHT_CH        = 1
ADS1115_SOIL_DRY_VAL    = 18000
ADS1115_SOIL_WET_VAL    = 7000

# ── ESP32 I2C ─────────────────────────────────────────────────────────────────
ESP32_I2C_ADDRESS  = 0x30
ESP32_ENDIANNESS   = 'big'

# ── MQTT (HiveMQ cloud) ──────────────────────────
MQTT_HOST = os.environ["MQTT_HOST"]
MQTT_PORT = int(os.getenv("MQTT_PORT", "8883"))
MQTT_USER = os.environ["MQTT_USER"]
MQTT_PASS = os.environ["MQTT_PASS"]

# ── MongoDB Atlas ───────────────────────────────
MONGO_URI = os.environ["MONGO_URI"]
MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "GreenHouse")

# ── AWS S3 ────────────────────────────────────────────────────────────────────
AWS_S3_BUCKET = os.environ.get('AWS_S3_BUCKET', 'plant-mindai')
AWS_REGION    = os.environ.get('AWS_REGION', 'eu-west-1')

# ── Resource cost constants (Israeli prices 2026) ─────────────────────────────
WATER_PRICE_PER_LITER_NIS         = 0.00851  # 8.51 ₪/m³ low domestic tariff → ₪/L
ELECTRICITY_PRICE_PER_KWH_NIS     = 0.6432   # ₪/kWh including VAT
FERTILIZER_PRICE_PER_5_LITERS_NIS = 1.0      # ₪ per 5 litres of fertilizer solution
