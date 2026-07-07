from __future__ import annotations

from typing import Any

import requests

from framework.logger import get_logger


class ApiClient:
    def __init__(self, base_url: str, timeout: int = 30) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.logger = get_logger(self.__class__.__name__)

    def get(self, endpoint: str, **kwargs: Any) -> requests.Response:
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        self.logger.info("GET %s", url)
        response = self.session.get(url, timeout=self.timeout, **kwargs)
        self.logger.info("Response %s from %s", response.status_code, url)
        return response

    def post(self, endpoint: str, json: dict[str, Any] | None = None, **kwargs: Any) -> requests.Response:
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        self.logger.info("POST %s", url)
        response = self.session.post(url, json=json, timeout=self.timeout, **kwargs)
        self.logger.info("Response %s from %s", response.status_code, url)
        return response

