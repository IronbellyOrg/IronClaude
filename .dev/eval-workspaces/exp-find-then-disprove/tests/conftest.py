"""Put the experiment folder on the import path so `import ftd` works when tests run by path."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
