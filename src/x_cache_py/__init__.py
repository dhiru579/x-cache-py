"""
E=MC^2
"""

import bisect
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

    def __call__(self, function, timed=False):
        def runner(*args, **kwargs):
            time_taken = 0
            cache_key = self._generate_key(args, kwargs)

            if self._is_cache_hit(cache_key):
                resp = self._fetch_cache(cache_key)
            else:
                time_taken = 0
                start_time = time.time()

                resp = function(*args, **kwargs)
                if timed:
                    time_taken = time.time() - start_time

                self._set_cache(cache_key, resp, time_taken)

            return resp

        return runner


def x_lru_cache(capacity=100):
    """LRU Cache - same as functools.lru_cache"""
    cache_data = OrderedDict()

    def x_dec(func):
        def runner(*args, **kwargs):
            cache_key = _make_key(args, kwargs, typed=False)
            if cache_key in cache_data:
                response = cache_data[cache_key]
            else:
                response = func(*args, **kwargs)
                cache_data[cache_key] = response
                if len(cache_data) > capacity:
                    cache_data.popitem(last=False)
            cache_data.move_to_end(cache_key)
            return response

        return runner

    return x_dec


def x_fifo_cache(capacity=100):
    """FIFO Cache"""
    cache_data = OrderedDict()

    def x_dec(func):
        def runner(*args, **kwargs):
            cache_key = _make_key(args, kwargs, typed=False)
            if cache_key in cache_data:
                response = cache_data[cache_key]
            else:
                response = func(*args, **kwargs)
                cache_data[cache_key] = response
                if len(cache_data) > capacity:
                    cache_data.popitem(last=False)
            return response

        return runner

    return x_dec


def x_ltc_cache(capacity=100):
    """LTC Cache - Least Time Consuming"""
    cache_data = dict()
    keys = list()

    def x_dec(func):
        def runner(*args, **kwargs):
            cache_key = _make_key(args, kwargs, typed=False)
            if cache_key in cache_data:
                response = cache_data[cache_key]
            else:
                start_time = time.time()
                response = func(*args)
                time_taken = time.time() - start_time
                if len(cache_data) < capacity:
                    cache_data[cache_key] = response
                    bisect.insort(keys, (time_taken, cache_key))
                elif time_taken > keys[0][0]:
                    cache_data[cache_key] = response
                    bisect.insort(keys, (time_taken, cache_key))
                    del cache_data[keys[0][1]]
                    keys.pop(0)
            return response

        return runner

    return x_dec
