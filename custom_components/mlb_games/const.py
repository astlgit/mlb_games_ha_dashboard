"""Constants for the MLB Games integration."""

DOMAIN = "mlb_games"
COORDINATOR = "coordinator"

# MLB Teams - Add all 30 teams
MLB_TEAMS = {
    "ARI": "Arizona Diamondbacks",
    "ATL": "Atlanta Braves",
    "BAL": "Baltimore Orioles",
    "BOS": "Boston Red Sox",
    "CHC": "Chicago Cubs",
    "CWS": "Chicago White Sox",
    "CIN": "Cincinnati Reds",
    "CLE": "Cleveland Guardians",
    "COL": "Colorado Rockies",
    "DET": "Detroit Tigers",
    "HOU": "Houston Astros",
    "KC": "Kansas City Royals",
    "LAA": "Los Angeles Angels",
    "LAD": "Los Angeles Dodgers",
    "MIA": "Miami Marlins",
    "MIL": "Milwaukee Brewers",
    "MIN": "Minnesota Twins",
    "NYM": "New York Mets",
    "NYY": "New York Yankees",
    "OAK": "Oakland Athletics",
    "PHI": "Philadelphia Phillies",
    "PIT": "Pittsburgh Pirates",
    "SD": "San Diego Padres",
    "SEA": "Seattle Mariners",
    "SF": "San Francisco Giants",
    "STL": "St. Louis Cardinals",
    "TB": "Tampa Bay Rays",
    "TEX": "Texas Rangers",
    "TOR": "Toronto Blue Jays",
    "WSH": "Washington Nationals",
}

# Update intervals
SCAN_INTERVAL_LIVE = 30  # seconds during live games
SCAN_INTERVAL_IDLE = 3600  # 1 hour when no games

# Game statuses
GAME_STATUS_PRE = "Pre-Game"
GAME_STATUS_LIVE = "Live"
GAME_STATUS_FINAL = "Final"
GAME_STATUS_SCHEDULED = "Scheduled"

# API settings
MLB_STATSAPI_BASE = "https://statsapi.mlb.com/api/v1"
