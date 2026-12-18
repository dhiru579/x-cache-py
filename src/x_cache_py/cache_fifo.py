"""
Cache - FIFO
"""

from .cache_base import Cache


class FifoCache(Cache):
    """FIFO Cache - First In First Out"""

    def _set_cache(self, key, value, _time_taken=0):
        super()._set_cache(key, value)
        if self._cache_count() > self._capacity:
            self._cache_data.popitem(last=False)
