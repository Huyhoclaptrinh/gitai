import json
import os
from pathlib import Path

CONFIG_DIR = Path.home() / ".gitai"
CONFIG_FILE = CONFIG_DIR / "config.json"


def config_exists() -> bool:
    return CONFIG_FILE.exists()


def load_config() -> dict:
    if not config_exists():
        return {}
    with open(CONFIG_FILE, "r") as f:
        return json.load(f)


def save_config(data: dict) -> None:
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    with open(CONFIG_FILE, "w") as f:
        json.dump(data, f, indent=2)


def get(key: str, fallback=None):
    return load_config().get(key, fallback)


def set_key(key: str, value) -> None:
    config = load_config()
    config[key] = value
    save_config(config)
