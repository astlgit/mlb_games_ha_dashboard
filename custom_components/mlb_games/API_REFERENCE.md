"""
MLB STATSAPI Quick Reference & Examples

This document provides quick reference for the MLB STATSAPI endpoints 
and example responses that will be used in this integration.
"""

# ============================================================================
# 1. GET TEAM INFORMATION
# ============================================================================
# Endpoint: GET /teams/{teamId}
# Example: https://statsapi.mlb.com/api/v1/teams/147 (New York Yankees)
#
# Response Example:
# {
#   "teams": [
#     {
#       "id": 147,
#       "name": "New York Yankees",
#       "link": "/api/v1/teams/147",
#       "season": 2024,
#       "venue": {
#         "id": 3313,
#         "name": "Yankee Stadium",
#         "link": "/api/v1/venues/3313"
#       },
#       "teamName": "Yankees",
#       "abbreviation": "NYY",
#       "teamCode": "nya",
#       "division": {
#         "id": 201,
#         "name": "AL East"
#       }
#     }
#   ]
# }


# ============================================================================
# 2. GET SCHEDULE/GAMES FOR TEAM
# ============================================================================
# Endpoint: GET /schedule
# Parameters:
#   - sportId: 1 (MLB)
#   - teamId: {teamId}
#   - date: YYYY-MM-DD (e.g., 2024-10-05)
#
# Example: https://statsapi.mlb.com/api/v1/schedule?sportId=1&teamId=147&date=2024-10-05
#
# Response Example:
# [
#   {
#     "gamePk": 758425,
#     "gameGuid": "someguid",
#     "link": "/api/v1/game/758425/livescore",
#     "metaData": {...},
#     "gameType": "W",          # W=Wild Card, L=League Champ, S=Series, R=Regular
#     "season": 2024,
#     "seasonState": "post",
#     "calendarEventID": "someid",
#     "gameNumber": 1,
#     "publicFacing": true,
#     "doubleHeader": "N",
#     "gamedayType": "P",
#     "tiebreaker": "N",
#     "gameDateTime": "2024-10-05T16:08:00Z",
#     "officialDate": "2024-10-05",
#     "status": {
#       "abstractGameState": "Scheduled",    # Scheduled, Live, Final
#       "codedGameState": "PR",              # PR=Scheduled, IN=In Progress, F=Final
#       "detailedState": "Scheduled",
#       "statusCode": "Sch",
#       "reason": null,
#       "eventTime": "2024-10-05T16:08:00Z"
#     },
#     "teams": {
#       "away": {
#         "leagueRecord": {"wins": 92, "losses": 70},
#         "score": null,
#         "team": {
#           "id": 108,
#           "name": "Los Angeles Dodgers",
#           "link": "/api/v1/teams/108",
#           "abbreviation": "LAD"
#         },
#         "isWinner": null,
#         "splitSquad": false,
#         "seriesNumber": 0
#       },
#       "home": {
#         "leagueRecord": {"wins": 94, "losses": 68},
#         "score": null,
#         "team": {
#           "id": 147,
#           "name": "New York Yankees",
#           "link": "/api/v1/teams/147",
#           "abbreviation": "NYY"
#         },
#         "isWinner": null,
#         "splitSquad": false,
#         "seriesNumber": 0
#       }
#     },
#     "venue": {
#       "id": 3313,
#       "name": "Yankee Stadium",
#       "link": "/api/v1/venues/3313"
#     },
#     "content": {
#       "link": "/api/site/ajax/eventStatus?gamePk=758425&sportId=1"
#     },
#     "isTie": false,
#     "gameInProgress": false,
#     "status": "Scheduled",
#     "seriesGameNumber": 1,
#     "seriesDescription": "Wild Card Series"
#   }
# ]


# ============================================================================
# 3. GET LIVE GAME DATA (LIVE SCORE)
# ============================================================================
# Endpoint: GET /game/{gameId}/livescore
# Example: https://statsapi.mlb.com/api/v1/game/758425/livescore
#
# Response Example:
# {
#   "gamePk": 758425,
#   "link": "/api/v1/game/758425/livescore",
#   "metaData": {
#     "timeStamp": "2024-10-05T18:35:00Z",
#     "wait": 0,
#     "gameEvents": [...]
#   },
#   "liveData": {
#     "plays": [...],           # Array of plays
#     "linescore": {
#       "currentInning": 3,
#       "inningState": "Top",
#       "inningOrdinal": "3rd",
#       "balls": 1,
#       "strikes": 2,
#       "outs": 0,
#       "teams": {
#         "away": [0, 1, 0, ...],   # Runs by inning
#         "home": [1, 0, 2, ...]
#       }
#     },
#     "boxscore": {
#       "teams": {
#         "away": {
#           "team": {"id": 108, "name": "Los Angeles Dodgers"},
#           "runs": 1,
#           "hits": 5,
#           "errors": 0
#         },
#         "home": {
#           "team": {"id": 147, "name": "New York Yankees"},
#           "runs": 3,
#           "hits": 8,
#           "errors": 1
#         }
#       }
#     },
#     "runners": [             # Current runners on base
#       {
#         "movement": {...},
#         "details": {...},
#         "person": {"id": 12345, "link": "/api/v1/people/12345"}
#       }
#     ]
#   }
# }


# ============================================================================
# 4. GET PLAY-BY-PLAY DATA
# ============================================================================
# Endpoint: GET /game/{gameId}/playByPlay
# Example: https://statsapi.mlb.com/api/v1/game/758425/playByPlay
#
# Response Example:
# {
#   "gamePk": 758425,
#   "plays": [
#     {
#       "result": {
#         "description": "Single to RF",
#         "rbi": 0,
#         "awayScore": 0,
#         "homeScore": 0
#       },
#       "about": {
#         "atBatIndex": 0,
#         "inning": 1,
#         "isScoringPlay": false,
#         "isScoringEvent": false,
#         "startTime": "2024-10-05T16:08:15Z",
#         "endTime": "2024-10-05T16:08:18Z",
#         "playCount": 1
#       },
#       "matchup": {
#         "batter": {"id": 12345, "fullName": "Player Name"},
#         "pitcher": {"id": 67890, "fullName": "Pitcher Name"},
#         "batterHotColdZones": [...],
#         "pitcherHotColdZones": [...]
#       },
#       "pitchData": {
#         "strikeZoneTop": 3.35,
#         "strikeZoneBottom": 1.6,
#         "pitches": [
#           {
#             "details": {
#               "call": {
#                 "code": "B",    # B=Ball, S=Strike, X=In Play
#                 "description": "Ball"
#               },
#               "description": "Slider",
#               "velocity": {
#                 "value": 89.3,
#                 "unit": "mph"
#               }
#             },
#             "coordinates": {"x": 99.2, "y": 144.5}
#           }
#         ]
#       }
#     }
#   ]
# }


# ============================================================================
# 5. GET BOXSCORE (FINAL STATS)
# ============================================================================
# Endpoint: GET /game/{gameId}/boxscore
# Example: https://statsapi.mlb.com/api/v1/game/758425/boxscore
#
# Response Example:
# {
#   "teams": {
#     "away": {
#       "team": {"id": 108, "name": "Los Angeles Dodgers"},
#       "teamStats": {
#         "batting": {
#           "runs": 2,
#           "hits": 8,
#           "rbi": 2,
#           "strikeOuts": 7,
#           "baseOnBalls": 3,
#           "homeRuns": 1
#         },
#         "pitching": {
#           "hits": 6,
#           "runs": 4,
#           "earnedRuns": 4,
#           "strikeOuts": 5,
#           "baseOnBalls": 2,
#           "homeRuns": 0,
#           "inningsPitched": "7.2"
#         }
#       },
#       "players": [
#         {
#           "person": {
#             "id": 12345,
#             "fullName": "Player Name",
#             "link": "/api/v1/people/12345"
#           },
#           "jerseyNumber": "7",
#           "position": {"code": "RF", "name": "Right Fielder"},
#           "stats": {
#             "batting": {
#               "runs": 1,
#               "hits": 2,
#               "rbi": 1,
#               "strikeOuts": 1,
#               "baseOnBalls": 0,
#               "homeRuns": 0,
#               "doubles": 1,
#               "triples": 0
#             }
#           }
#         }
#       ]
#     }
#   }
# }


# ============================================================================
# GAME STATUS CODES
# ============================================================================
# Schedule/Games Response Status:
#   - "Scheduled" - Game hasn't started
#   - "In Progress" - Game is currently being played
#   - "Final" - Game has ended
#   - "Delayed" - Game delayed
#   - "Cancelled" - Game cancelled
#   - "Suspended" - Game suspended
#
# Detailed Status Codes:
#   - "PR" - Pre-Game (Scheduled)
#   - "IN" - In Progress
#   - "F" - Final
#   - "FT" - Final with Tie
#   - "OT" - Overtime
#   - "D" - Delayed


# ============================================================================
# ALL 30 MLB TEAMS (with IDs)
# ============================================================================
TEAMS_BY_ID = {
    108: "Los Angeles Dodgers",
    109: "Arizona Diamondbacks",
    110: "Los Angeles Angels",
    111: "Colorado Rockies",
    112: "Texas Rangers",
    113: "St. Louis Cardinals",
    114: "Chicago Cubs",
    115: "Detroit Tigers",
    116: "Houston Astros",
    117: "Kansas City Royals",
    118: "Minneapolis Twins",
    119: "Seattle Mariners",
    120: "San Francisco Giants",
    121: "New York Yankees",
    133: "Oakland Athletics",
    134: "Pittsburgh Pirates",
    135: "San Diego Padres",
    136: "Seattle Mariners",
    137: "Tampa Bay Rays",
    138: "Boston Red Sox",
    139: "Arizona Diamondbacks",
    140: "Chicago White Sox",
    141: "Miami Marlins",
    142: "Baltimore Orioles",
    143: "Philadelphia Phillies",
    144: "Atlanta Braves",
    145: "New York Mets",
    146: "Milwaukee Brewers",
    147: "New York Yankees",
    158: "Toronto Blue Jays",
    159: "Washington Nationals",
    # Note: Some IDs may be duplicates due to historical reasons
}


# ============================================================================
# USAGE IN FETCHER
# ============================================================================
# The MLBFetcher class provides async methods for all these endpoints:
#
# fetcher = MLBFetcher()
#
# # Get team info
# team = await fetcher.get_team_by_id(147)
#
# # Get team ID from name
# team_id = await fetcher.get_team_by_name("Yankees")
#
# # Get today's games for team
# games = await fetcher.get_games_for_team(147)
#
# # Get live game data
# live_data = await fetcher.get_game_details(758425)
#
# # Get play-by-play
# plays = await fetcher.get_game_plays(758425)
#
# # Get final stats
# boxscore = await fetcher.get_game_boxscore(758425)
