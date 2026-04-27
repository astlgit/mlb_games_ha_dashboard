"""Config flow for MLB Games integration."""
import logging
from typing import Any, Dict, Optional

import voluptuous as vol
from homeassistant import config_entries
from homeassistant.const import CONF_NAME
from homeassistant.data_entry_flow import FlowResult

from .const import DOMAIN, MLB_TEAMS
from .coordinator import MLBFetcher

_LOGGER = logging.getLogger(__name__)


class MLBGamesConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for MLB Games."""

    VERSION = 1

    def __init__(self):
        """Initialize the config flow."""
        self.fetcher = MLBFetcher()
        self.selected_team_id: Optional[int] = None

    async def async_step_user(self, user_input: Optional[Dict[str, Any]] = None) -> FlowResult:
        """Handle the initial step."""
        errors = {}

        if user_input is not None:
            team_abbr = user_input.get("team")

            # Get team ID from abbreviation
            team_id = await self.fetcher.get_team_by_name(team_abbr)

            if team_id is None:
                errors["base"] = "invalid_team"
            else:
                await self.async_set_unique_id(str(team_id))
                self._abort_if_unique_id_configured()

                return self.async_create_entry(
                    title=MLB_TEAMS.get(team_abbr, team_abbr),
                    data={"team_id": team_id, "team_abbr": team_abbr},
                )

        # Create dropdown list of teams
        team_list = [f"{abbr} - {name}" for abbr, name in MLB_TEAMS.items()]
        team_list.sort()

        schema = vol.Schema(
            {
                vol.Required("team"): vol.In(team_list),
            }
        )

        return self.async_show_form(
            step_id="user",
            data_schema=schema,
            errors=errors,
            description_placeholders={},
        )

    @staticmethod
    def async_get_options_flow(config_entry: config_entries.ConfigEntry):
        """Get the options flow for this config entry."""
        return MLBGamesOptionsFlow(config_entry)


class MLBGamesOptionsFlow(config_entries.OptionsFlow):
    """Handle options for MLB Games."""

    def __init__(self, config_entry: config_entries.ConfigEntry) -> None:
        """Initialize options flow."""
        self.config_entry = config_entry
        self.fetcher = MLBFetcher()

    async def async_step_init(self, user_input: Optional[Dict[str, Any]] = None) -> FlowResult:
        """Manage the options."""
        errors = {}

        if user_input is not None:
            team_abbr = user_input.get("team")

            # Get team ID from abbreviation
            team_id = await self.fetcher.get_team_by_name(team_abbr)

            if team_id is None:
                errors["base"] = "invalid_team"
            else:
                return self.async_create_entry(
                    title="",
                    data={"team_id": team_id, "team_abbr": team_abbr},
                )

        # Create dropdown list of teams
        team_list = [f"{abbr} - {name}" for abbr, name in MLB_TEAMS.items()]
        team_list.sort()

        # Get current team abbreviation from config entry
        current_abbr = self.config_entry.data.get("team_abbr", "")

        schema = vol.Schema(
            {
                vol.Required("team", default=f"{current_abbr} - {MLB_TEAMS.get(current_abbr, '')}"): vol.In(
                    team_list
                ),
            }
        )

        return self.async_show_form(
            step_id="init",
            data_schema=schema,
            errors=errors,
        )
