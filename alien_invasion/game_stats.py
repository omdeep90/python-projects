
import json
import os

class GameStats:
    """Track statistics for Alien Invasion."""

    def __init__(self, ai_settings):
        """Initialize statistics."""
        self.ai_settings = ai_settings

        # High score should persist
        self.high_score_file = 'highscore.json'
        self.high_score = self._load_high_score()

        # Start game inactive
        self.game_active = False

        # Initialize dynamic stats
        self.reset_stats()

    def reset_stats(self):
        """Initialize statistics that can change during the game."""
        self.ships_left = self.ai_settings.ship_limit
        self.score = 0
        self.level = 1

    def _load_high_score(self):
        """Load high score from file if it exists."""
        try:
            if os.path.exists(self.high_score_file):
                with open(self.high_score_file, 'r') as f:
                    return int(json.load(f))
        except Exception:
            pass
        return 0

    def save_high_score(self):
        """Save the current high score to a file."""
        try:
            with open(self.high_score_file, 'w') as f:
                json.dump(int(self.high_score), f)
        except Exception:
            # Ignore errors silently
            pass
