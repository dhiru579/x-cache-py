"""
E=MC^2
"""

import bisect
import time
from collections import OrderedDict
from functools import _make_key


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


def x_mtc_cache(capacity=100):
    """MTC Cache - Most Time Consuming"""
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
                time_taken = int(time.time() - start_time)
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
