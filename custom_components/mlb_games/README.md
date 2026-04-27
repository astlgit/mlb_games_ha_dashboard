# MLB Games Home Assistant Integration

## Overview
This is a Home Assistant custom component that provides MLB game data integration. Users can select their favorite MLB team, and the component will fetch and display game information including:

- Current game status
- Upcoming games
- Game scores and play-by-play data
- Opponent information
- Game schedules

## Architecture

### Folder Structure
```
custom_components/mlb_games/
├── __init__.py                 # Main integration setup
├── manifest.json               # Integration metadata
├── const.py                    # Constants and team mappings
├── config_flow.py              # Team selection UI (popup)
├── coordinator/
│   ├── __init__.py
│   ├── fetcher.py              # MLB API communication (statsapi)
│   └── coordinator.py          # Data coordination and refresh logic
├── sensors/
│   └── __init__.py             # Sensor entities (future)
├── translations/
│   ├── __init__.py
│   └── en.json                 # English translations
└── utils/
    ├── __init__.py
    └── logging.py              # Logging utilities
```

## API Details

### Data Source
- **API**: MLB-STATSAPI (free, unofficial)
- **Base URL**: `https://statsapi.mlb.com/api/v1`
- **Authentication**: None required

### Key API Endpoints Used

#### 1. **Get Team Information**
```
GET /teams/{teamId}
```
Retrieves basic team information (name, abbreviation, location, etc.)

#### 2. **Get Schedule/Games**
```
GET /schedule?sportId=1&teamId={teamId}&date=YYYY-MM-DD
```
Fetches games for a specific team on a given date. Returns:
- Game ID
- Opponent information
- Game status (Scheduled, In Progress, Final)
- Game time
- Venue

#### 3. **Get Game Details (Live Score)**
```
GET /game/{gameId}/livescore
```
Real-time game data during live games:
- Current score
- Inning/situation
- Runners on base
- Count

#### 4. **Get Play-by-Play Data**
```
GET /game/{gameId}/playByPlay
```
Detailed play-by-play information:
- All plays in the game
- Description of each play
- Result of each play
- Player information

#### 5. **Get Boxscore**
```
GET /game/{gameId}/boxscore
```
Final game statistics:
- Final score
- Team statistics
- Player statistics
- Performance metrics

## Configuration Flow

1. User installs the integration
2. User selects their favorite team from dropdown (30 MLB teams)
3. Component creates a coordinator instance for that team
4. Coordinator fetches today's games
5. If a game is live or pre-game, updates every 30 seconds
6. If no game, updates every hour

## Component Classes

### MLBFetcher (`fetcher.py`)
Handles all API communication with statsapi.

**Key Methods:**
- `get_team_by_id(team_id)` - Get team info
- `get_team_by_name(team_name)` - Search for team by name/abbreviation
- `get_games_for_team(team_id, date)` - Get schedule
- `get_game_details(game_id)` - Get live game data
- `get_game_plays(game_id)` - Get play-by-play
- `get_game_boxscore(game_id)` - Get final stats

### MLBGamesCoordinator (`coordinator.py`)
Manages data updates and caching.

**Key Methods:**
- `_async_update_data()` - Fetches and updates game data
- `set_team(team_id)` - Change team selection
- `get_game_plays(game_id)` - Get plays for game
- `get_game_boxscore(game_id)` - Get boxscore for game

**Features:**
- Automatic update interval adjustment (30s during games, 1hr when idle)
- Exception handling and logging
- Team caching
- Current game detection

### Config Flow (`config_flow.py`)
Handles the team selection popup and options flow.

**Features:**
- Dropdown list of all 30 MLB teams
- Team validation
- Options flow for changing teams
- Unique ID to prevent duplicates

## Next Steps

1. **Sensors** - Create sensor entities for:
   - Current game status
   - Today's opponent
   - Score
   - Game time
   - Schedule for next games

2. **Lovelace Dashboard** - Create YAML configuration for displaying:
   - Game scores
   - Play-by-play updates
   - Team logos/images
   - Schedule

3. **Automations** - Enable:
   - Notifications when games start
   - Score updates
   - Game results

## Configuration

### Installation
1. Copy the `mlb_games` folder to `custom_components/`
2. Restart Home Assistant
3. Go to Settings → Devices & Services → Create Integration
4. Select "MLB Games"
5. Choose your team

### Requirements
- `statsapi==0.4.4` (installed via manifest)
- Home Assistant 2024.6.0+

## Data Flow

```
User selects team
     ↓
ConfigFlow validates team ID
     ↓
Coordinator initialized with team ID
     ↓
Fetcher calls statsapi endpoints
     ↓
Data cached in coordinator
     ↓
Sensors read from coordinator
     ↓
Dashboard displays data
     ↓
Auto-refresh based on game status
```

## Error Handling

- API timeouts: 10 second timeout on all requests
- Missing games: Returns empty list
- Invalid team: Caught in config flow
- Network errors: Logged and gracefully handled

