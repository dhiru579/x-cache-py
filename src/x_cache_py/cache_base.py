"""
Cache - Base
"""

import time
from collections import OrderedDict
from functools import _make_key


class Cache:
    """Base Cache Class"""

    def __init__(self, capacity=100):
        self._capacity = capacity
        self._cache_data = OrderedDict()

    def _fetch_cache(self, key):
        """fetches the cache data based on key"""
        return self._cache_data.get(key)

    def _generate_key(self, args, kwargs):
        """generates key based on args and kwargs (uses functools._make_key)"""
        return _make_key(args, kwargs, typed=False)

    def _is_cache_hit(self, key):
        """checks if key is availble in cache"""
        return key in self._cache_data

    def _set_cache(self, key, value, _time_taken=0):
        """sets the cache with key and value"""
        self._cache_data[key] = value

    def _cache_count(self):
        """fetches the number of caches"""
        return len(self._cache_data)

    def __call__(self, function):
        def runner(*args, **kwargs):
            time_taken = 0
            cache_key = self._generate_key(args, kwargs)

            if self._is_cache_hit(cache_key):
                resp = self._fetch_cache(cache_key)
            else:
                start_time = time.time()

                resp = function(*args, **kwargs)

                time_taken = time.time() - start_time
                self._set_cache(cache_key, resp, time_taken)

            return resp

        return runner
