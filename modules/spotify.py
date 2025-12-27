import subprocess

class SpotifyService:
    def execute(self, script):
        try:
            subprocess.run(['osascript', '-e', script], capture_output=True)
        except: pass

    def command(self, action):
        cmd = {
            "PLAY": 'tell application "Spotify" to play',
            "PAUSE": 'tell application "Spotify" to pause',
            "NEXT": 'tell application "Spotify" to next track',
            "PREV": 'tell application "Spotify" to previous track'
        }
        if action in cmd:
            print(f"🎵 {action}")
            self.execute(cmd[action])

    def set_volume(self, level):
        self.execute(f'set volume output volume {int(level)}')