"""从环境变量读取站点与 API 配置。"""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class AppConfig:
    site_url: str = "https://www.openlun.com"
    api_base: str = ""
    api_key: str = ""

    @classmethod
    def from_env(cls) -> "AppConfig":
        return cls(
            site_url=os.getenv("OPENLUN_SITE_URL", "https://www.openlun.com").rstrip("/"),
            api_base=os.getenv("OPENLUN_API_BASE", "").rstrip("/"),
            api_key=os.getenv("OPENLUN_API_KEY", ""),
        )


def load_config() -> AppConfig:
    return AppConfig.from_env()
