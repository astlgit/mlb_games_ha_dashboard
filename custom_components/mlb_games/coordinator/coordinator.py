"""Data coordinator for MLB Games."""
import logging
from datetime import datetime, timedelta
from typing import Any, Dict, Optional

from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from ..const import DOMAIN, SCAN_INTERVAL_LIVE, SCAN_INTERVAL_IDLE
from .fetcher import MLBFetcher

_LOGGER = logging.getLogger(__name__)


class MLBGamesCoordinator(DataUpdateCoordinator):
    """Coordinator for MLB Games data."""

    def __init__(self, hass: HomeAssistant, team_id: Optional[int] = None):
        """Initialize the coordinator."""
        super().__init__(
            hass,
            _LOGGER,
            name=DOMAIN,
            update_interval=timedelta(seconds=SCAN_INTERVAL_IDLE),
        )
        self.fetcher = MLBFetcher()
        self.team_id = team_id
        self.data: Dict[str, Any] = {
            "team": None,
            "games": [],
            "current_game": None,
            "last_updated": None,
        }

    async def _async_update_data(self) -> Dict[str, Any]:
        """Fetch data from the API."""
        try:
            if not self.team_id:
                _LOGGER.warning("No team ID configured")
                return self.data

            # Get team information
            team_info = await self.fetcher.get_team_by_id(self.team_id)
            if team_info:
                self.data["team"] = team_info.get("teams", [{}])[0] if "teams" in team_info else team_info

            # Get today's games
            games = await self.fetcher.get_games_for_team(self.team_id)
            if games:
                self.data["games"] = games

                # Check for live or upcoming games and adjust update interval
                current_game = None
                for game in games:
                    status = game.get("status", "")
                    if status in ["In Progress", "Pre-Game"]:
                        current_game = game
                        self.update_interval = timedelta(seconds=SCAN_INTERVAL_LIVE)
                        break

                if not current_game:
                    self.update_interval = timedelta(seconds=SCAN_INTERVAL_IDLE)

                self.data["current_game"] = current_game

            self.data["last_updated"] = datetime.now().isoformat()
            return self.data

        except Exception as err:
            raise UpdateFailed(f"Error communicating with MLB API: {err}") from err

    async def set_team(self, team_id: int) -> None:
        """Set the team ID and trigger update."""
        self.team_id = team_id
        await self.async_request_refresh()

    async def get_game_plays(self, game_id: int) -> Optional[Dict[str, Any]]:
        """Get play-by-play data for a specific game."""
        return await self.fetcher.get_game_plays(game_id)

    async def get_game_boxscore(self, game_id: int) -> Optional[Dict[str, Any]]:
        """Get boxscore for a specific game."""
        return await self.fetcher.get_game_boxscore(game_id)
