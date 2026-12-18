"""
Cache - LTC
"""

import bisect

from .cache_base import Cache


class LtcCache(Cache):
    """LTC Cache - Least Time Consuming"""

    def __init__(self, capacity=100):
        super().__init__(capacity)
        self.__cache_keys = list()

    def _set_cache(self, key, value, _time_taken=0):
        if len(self._cache_data) < self._capacity:
            super()._set_cache(key, value)
            bisect.insort(self.__cache_keys, (_time_taken, key))
        elif _time_taken > self.__cache_keys[0][0]:
            super()._set_cache(key, value)
            bisect.insort(self.__cache_keys, (_time_taken, key))
            del self._cache_data[self.__cache_keys[0][1]]
            self.__cache_keys.pop(0)
