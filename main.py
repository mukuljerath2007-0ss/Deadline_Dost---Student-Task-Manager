# Desktop app: python main.py
import runpy, sys
from pathlib import Path

folder = Path(__file__).resolve().parent / "desktop"
sys.path.insert(0, str(folder))
runpy.run_path(str(folder / "main.py"), run_name="__main__")
