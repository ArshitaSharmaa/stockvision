"""Quick check that the environment is ready. Run:  python -m tests.test_setup"""
import importlib

from src.config import ASSETS_DIR, ROOT_DIR

PACKAGES = ["streamlit", "yfinance", "pandas", "numpy", "sklearn", "matplotlib", "joblib"]

for name in PACKAGES:
    module = importlib.import_module(name)
    print(f"OK  {name} {module.__version__}")

assert (ASSETS_DIR / "style.css").exists(), "assets/style.css is missing"
assert (ROOT_DIR / ".streamlit" / "config.toml").exists(), "theme file is missing"
print("Setup looks good.")