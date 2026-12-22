# KIYUJU — Clean UI / Mac Voice Control

## Run

```bash
python3.12 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

If you already have the API key configured in `config/api_keys.json`, KIYUJU opens directly into the clean home screen. No initialization overlay is shown.

Alternatively set the key before launch:

```bash
export GEMINI_API_KEY="YOUR_KEY"
python main.py
```

## macOS permissions

For voice and Mac-control actions, allow the Python/VS Code process in:

- System Settings → Privacy & Security → Microphone
- System Settings → Privacy & Security → Accessibility
- System Settings → Privacy & Security → Screen Recording (only for screen-related tools)

## UI

The application launches into the clean KIYUJU home screen with the animated central orb and waveform. Google/YouTube quick-tool buttons and the old initialization HUD are not part of the new home screen.

## Voice

- Boy voice: Charon
- Girl voice: Aoede

The buttons save the selected voice and request a Live-session rebuild.
