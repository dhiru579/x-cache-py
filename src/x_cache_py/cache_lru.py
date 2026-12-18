"""
Cache - LRU
"""

from .cache_base import Cache


class LruCache(Cache):
    """LRU Cache - same as functools.lru_cache"""

    def _set_cache(self, key, value, _time_taken=0):
        super()._set_cache(key, value)
        if self._cache_count() > self._capacity:
            self._cache_data.popitem(last=False)
        self._cache_data.move_to_end(key)

    def _fetch_cache(self, key):
        val = super()._fetch_cache(key)
        self._cache_data.move_to_end(key)
        return val
