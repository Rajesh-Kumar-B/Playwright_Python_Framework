from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml
from dotenv import load_dotenv


ROOT_DIR = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Settings:
    env: str
    base_url: str
    api_base_url: str
    browser: str
    headless: bool
    slow_mo: int
    timeout_ms: int
    excel_suite_path: Path
    excel_suite_name: str


def _as_bool(value: Any) -> bool:
    if isinstance(value, bool):
        return value
    return str(value).strip().lower() in {"1", "true", "yes", "y"}


def load_settings() -> Settings:
    load_dotenv(ROOT_DIR / ".env")

    env = os.getenv("ENV", "qa")
    config_path = ROOT_DIR / "config" / "config.yaml"
    with config_path.open("r", encoding="utf-8") as file:
        raw_config = yaml.safe_load(file) or {}

    if env not in raw_config:
        known = ", ".join(sorted(raw_config))
        raise ValueError(f"Unknown ENV '{env}'. Available environments: {known}")

    env_config = raw_config[env]
    excel_suite_path = Path(os.getenv("EXCEL_SUITE_PATH", "test_data/test_suite.xlsx"))
    if not excel_suite_path.is_absolute():
        excel_suite_path = ROOT_DIR / excel_suite_path

    return Settings(
        env=env,
        base_url=os.getenv("BASE_URL", env_config["base_url"]),
        api_base_url=os.getenv("API_BASE_URL", env_config["api_base_url"]),
        browser=os.getenv("BROWSER", env_config["browser"]),
        headless=_as_bool(os.getenv("HEADLESS", env_config["headless"])),
        slow_mo=int(os.getenv("SLOW_MO", env_config.get("slow_mo", 0))),
        timeout_ms=int(os.getenv("TIMEOUT_MS", env_config["timeout_ms"])),
        excel_suite_path=excel_suite_path,
        excel_suite_name=os.getenv("EXCEL_SUITE_NAME", "Smoke"),
    )

