"""Fetcher for MLB games data from statsapi."""
import logging
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional

import aiohttp

_LOGGER = logging.getLogger(__name__)


class MLBFetcher:
    """Fetch MLB games data from statsapi."""

    def __init__(self):
        """Initialize the fetcher."""
        self.base_url = "https://statsapi.mlb.com/api/v1"
        self.session: Optional[aiohttp.ClientSession] = None

    async def get_team_by_id(self, team_id: int) -> Optional[Dict[str, Any]]:
        """Get team information by team ID."""
        try:
            url = f"{self.base_url}/teams/{team_id}"
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as response:
                    if response.status == 200:
                        return await response.json()
                    _LOGGER.warning(f"Failed to fetch team {team_id}: {response.status}")
                    return None
        except Exception as e:
            _LOGGER.error(f"Error fetching team {team_id}: {e}")
            return None

    async def get_team_by_name(self, team_name: str) -> Optional[int]:
        """Get team ID by team name or abbreviation."""
        try:
            url = f"{self.base_url}/teams"
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as response:
                    if response.status == 200:
                        data = await response.json()
                        for team in data.get("teams", []):
                            if (
                                team["name"].upper() == team_name.upper()
                                or team["teamName"].upper() == team_name.upper()
                                or team["abbreviation"].upper() == team_name.upper()
                            ):
                                return team["id"]
                    _LOGGER.warning(f"Team {team_name} not found")
                    return None
        except Exception as e:
            _LOGGER.error(f"Error fetching team {team_name}: {e}")
            return None

    async def get_games_for_team(self, team_id: int, date: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Get games for a specific team on a given date.
        
        Args:
            team_id: MLB team ID
            date: Date string in format 'YYYY-MM-DD' (defaults to today)
        
        Returns:
            List of games for the team
        """
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")

        try:
            url = f"{self.base_url}/schedule"
            params = {
                "sportId": 1,  # MLB
                "teamId": team_id,
                "date": date,
            }

            async with aiohttp.ClientSession() as session:
                async with session.get(
                    url, params=params, timeout=aiohttp.ClientTimeout(total=10)
                ) as response:
                    if response.status == 200:
                        data = await response.json()
                        return data
                    _LOGGER.warning(f"Failed to fetch games for team {team_id}: {response.status}")
                    return []
        except Exception as e:
            _LOGGER.error(f"Error fetching games for team {team_id}: {e}")
            return []

    async def get_game_details(self, game_id: int) -> Optional[Dict[str, Any]]:
        """Get detailed information about a specific game."""
        try:
            url = f"{self.base_url}/game/{game_id}/livescore"
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as response:
                    if response.status == 200:
                        return await response.json()
                    _LOGGER.warning(f"Failed to fetch game details {game_id}: {response.status}")
                    return None
        except Exception as e:
            _LOGGER.error(f"Error fetching game details {game_id}: {e}")
            return None

    async def get_game_plays(self, game_id: int) -> Optional[Dict[str, Any]]:
        """Get play-by-play data for a game."""
        try:
            url = f"{self.base_url}/game/{game_id}/playByPlay"
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as response:
                    if response.status == 200:
                        return await response.json()
                    _LOGGER.warning(f"Failed to fetch plays for game {game_id}: {response.status}")
                    return None
        except Exception as e:
            _LOGGER.error(f"Error fetching plays for game {game_id}: {e}")
            return None

    async def get_game_boxscore(self, game_id: int) -> Optional[Dict[str, Any]]:
        """Get boxscore data for a game."""
        try:
            url = f"{self.base_url}/game/{game_id}/boxscore"
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as response:
                    if response.status == 200:
                        return await response.json()
                    _LOGGER.warning(f"Failed to fetch boxscore for game {game_id}: {response.status}")
                    return None
        except Exception as e:
            _LOGGER.error(f"Error fetching boxscore for game {game_id}: {e}")
            return None
