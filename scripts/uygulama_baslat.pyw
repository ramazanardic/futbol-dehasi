"""Futbol Dehası masaüstü uygulamasını konsol penceresi açmadan başlatır (pythonw ile çift tıklanır).

Kısayol için: scripts/uygulama_kisayol.ps1. Kurulum: pip install -e ".[app]" (pywebview).
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantfoot.uygulama.pencere import main  # noqa: E402

raise SystemExit(main())
