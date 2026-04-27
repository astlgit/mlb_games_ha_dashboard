# MLB Games Home Assistant Integration

A Home Assistant custom component for tracking MLB games for your favorite team.

## Features

- 🏟️ Select your favorite MLB team
- 📊 Real-time game data and scores
- 📈 Play-by-play updates
- 🔄 Automatic update intervals (30s during games, 1h when idle)
- 🎯 Current opponent information
- 📅 Game schedule

## Installation

### HACS (Recommended)
1. Go to HACS in Home Assistant
2. Click "Integrations"
3. Click the three-dot menu and select "Custom repositories"
4. Add `https://github.com/yourusername/mlb_games_ha_dashboard` with category "Integration"
5. Search for "MLB Games" and install
6. Restart Home Assistant

### Manual
1. Copy the `custom_components/mlb_games` folder to your `custom_components` directory
2. Restart Home Assistant

## Configuration

1. Go to **Settings → Devices & Services**
2. Click **"Create Integration"**
3. Select **"MLB Games"**
4. Choose your favorite MLB team from the dropdown
5. Done! Sensors will be created automatically

## Supported Teams

All 30 MLB teams:
- AL East: Orioles, Red Sox, Rays, Blue Jays, Yankees
- AL Central: White Sox, Guardians, Twins, Royals, Tigers
- AL West: Astros, Angels, Athletics, Mariners, Rangers
- NL East: Braves, Marlins, Mets, Phillies, Nationals
- NL Central: Cubs, Reds, Brewers, Pirates, Cardinals
- NL West: Diamondbacks, Rockies, Dodgers, Padres, Giants

## How It Works

The integration uses the free MLB-STATSAPI to fetch:
- Game schedules and times
- Live game scores and updates
- Play-by-play information
- Final game statistics

### Update Intervals
- **During Live/Pre-Game**: Every 30 seconds
- **No Games**: Every 1 hour

## API Documentation

See [API_REFERENCE.md](custom_components/mlb_games/API_REFERENCE.md) in the component folder for detailed API information.

## Support

For issues and questions, please open an issue on GitHub.

## License

MIT License - see LICENSE file for details
