"""Enable noVNC 1.6.0's existing RFB username support with mandatory settings."""
from pathlib import Path

path = Path('/usr/share/novnc/app/ui.js')
source = path.read_text()
replacements = {
    "        UI.initSetting('password');":
        "        UI.initSetting('password');\n        UI.initSetting('username');",
    'credentials: { password: password }':
        "credentials: { password: password, username: UI.getSetting('username') }",
}
for old, new in replacements.items():
    if source.count(old) != 1:
        raise SystemExit('Unexpected noVNC source; review username patch')
    source = source.replace(old, new, 1)
path.write_text(source)
