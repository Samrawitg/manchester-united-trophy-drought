# =============================================================================
# config.py
# Central configuration for the Man Utd analysis project.
# Every other file imports from here — nothing is hardcoded elsewhere.
# =============================================================================

import os
import pathlib
from dotenv import load_dotenv

# Load the .env file so our API key is available as an environment variable
load_dotenv()


# -----------------------------------------------------------------------------
# API credentials and endpoints
# Sign up for a free key at: https://www.football-data.org/client/register
# -----------------------------------------------------------------------------

API_KEY = os.getenv("FOOTBALL_DATA_API_KEY", "NOT_SET")
BASE_URL = "https://api.football-data.org/v4"


# We define a function instead of a plain dict so the key is always
# read at the time of the call, not when the module first loads
def get_headers():
    return {"X-Auth-Token": os.getenv("FOOTBALL_DATA_API_KEY", "NOT_SET")}

EP_STANDINGS = f"{BASE_URL}/competitions/PL/standings" # ?season=YYYY
EP_MATCHES   = f"{BASE_URL}/competitions/PL/matches"  # ?season=YYYY


# -----------------------------------------------------------------------------
# Project scope
# football-data.org uses the season start year, so 2012 = the 2012/13 season
# -----------------------------------------------------------------------------

TEAM_NAME = "Manchester United FC"
SEASONS = list(range(2009, 2024))  # 2009/10 through 2023/24
FERGIE_LAST_SEASON = 2012   # his final season was 2012/13


# -----------------------------------------------------------------------------
# File paths — pathlib makes these work on both Mac and Windows
# -----------------------------------------------------------------------------

ROOT       = pathlib.Path(__file__).parent.parent # the manutd_analysis/ folder
DATA_RAW   = ROOT / "data" / "raw" # cached API responses (JSON)
DATA_PROC  = ROOT / "data" / "processed"  # clean CSVs
FIGURES    = ROOT / "outputs" / "figures" # saved chart PNGs


# -----------------------------------------------------------------------------
# Colours used consistently across all charts
# -----------------------------------------------------------------------------

COLORS = {
    "utd_red" : "#DA291C", # Man Utd official red
    "utd_dark" : "#8A0000", # darker red for accents
    "fergie_green" : "#1D9E75", # highlights the Fergie era
    "gray" : "#888780",  # neutral lines e.g. champions comparison
    "warning" : "#BA7517", # amber for mid-table finishes
}