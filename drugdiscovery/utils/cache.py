"""Disk-based caching for expensive computations."""

from __future__ import annotations

import hashlib
import pickle
import logging
from pathlib import Path
from typing import Any, Optional

logger = logging.getLogger(__name__)


class DiskCache:
    """Simple disk-based cache using pickle."""

    def __init__(self, cache_dir: str = "data/cache"):
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)

    def _get_path(self, key: str) -> Path:
        """Get file path for a cache key."""
        h = hashlib.md5(key.encode()).hexdigest()
        return self.cache_dir / f"{h}.pkl"

    def get(self, key: str, default: Optional[Any] = None) -> Optional[Any]:
        """Get value from cache."""
        path = self._get_path(key)
        if path.exists():
            try:
                with open(path, "rb") as f:
                    return pickle.load(f)
            except Exception as e:
                logger.warning(f"Cache read error for {key}: {e}")
                return default
        return default

    def set(self, key: str, value: Any) -> None:
        """Set value in cache."""
        path = self._get_path(key)
        try:
            with open(path, "wb") as f:
                pickle.dump(value, f)
        except Exception as e:
            logger.warning(f"Cache write error for {key}: {e}")

    def clear(self) -> None:
        """Clear all cache entries."""
        for p in self.cache_dir.glob("*.pkl"):
            try:
                p.unlink()
            except Exception as e:
                logger.warning(f"Cache clear error for {p}: {e}")

    def exists(self, key: str) -> bool:
        """Check if key exists in cache."""
        return self._get_path(key).exists()
