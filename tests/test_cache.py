import pytest
from drugdiscovery.utils.cache import DiskCache


def test_disk_cache_set_get():
    cache = DiskCache("data/test_cache")
    cache.clear()  # Start fresh

    cache.set("key1", {"data": "value1"})
    result = cache.get("key1")

    assert result == {"data": "value1"}


def test_disk_cache_miss():
    cache = DiskCache("data/test_cache")
    cache.clear()

    result = cache.get("nonexistent", default="default_value")
    assert result == "default_value"


def test_disk_cache_clear():
    cache = DiskCache("data/test_cache")
    cache.clear()

    cache.set("key1", "value1")
    cache.set("key2", "value2")
    cache.clear()

    assert cache.get("key1") is None
    assert cache.get("key2") is None
