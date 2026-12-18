from x_cache_py import LruCache, LtcCache, FifoCache
import time


def wait_for_10thsec(seconds: int) -> int:
    time.sleep(float(f"0.{seconds}"))
    return seconds


def test_lru_cache():

    cache = LruCache(capacity=2)
    wait_for_sec_cached = cache(wait_for_10thsec)
    time_slots = [2, 3, 2, 4]
    for i in time_slots:
        assert i == wait_for_sec_cached(i)

    # cached values
    for i in [2, 4]:
        start_time = time.time()
        wait_for_sec_cached(i)
        assert time.time() - start_time < 1

    # non-cached values
    for i in [3]:
        start_time = time.time()
        wait_for_sec_cached(i)
        assert time.time() - start_time > 0

    # update cache
    time_slots = [2, 5]
    for i in time_slots:
        assert i == wait_for_sec_cached(i)

    # cached values
    for i in [2, 5]:
        start_time = time.time()
        wait_for_sec_cached(i)
        assert time.time() - start_time < 1

    # non-cached values
    for i in [3, 4]:
        start_time = time.time()
        wait_for_sec_cached(i)
        assert time.time() - start_time > 0


def test_fifo_cache():

    cache = FifoCache(capacity=2)
    wait_for_sec_cached = cache(wait_for_10thsec)

    time_slots = [2, 3, 2, 4]
    for i in time_slots:
        assert i == wait_for_sec_cached(i)

    # cached values
    for i in [3, 4]:
        start_time = time.time()
        wait_for_sec_cached(i)
        assert time.time() - start_time < 1

    # non-cached values
    for i in [2]:
        start_time = time.time()
        wait_for_sec_cached(i)
        assert time.time() - start_time > 0

    # update cache
    time_slots = [5]
    for i in time_slots:
        assert i == wait_for_sec_cached(i)

    # cached values
    for i in [2, 5]:
        start_time = time.time()
        wait_for_sec_cached(i)
        assert time.time() - start_time < 1

    # non-cached values
    for i in [4, 3]:
        start_time = time.time()
        wait_for_sec_cached(i)
        assert time.time() - start_time > 0


def test_ltc_cache():

    cache = LtcCache(capacity=3)
    wait_for_sec_cached = cache(wait_for_10thsec)

    time_slots = [2, 4, 5, 8]
    for i in time_slots:
        assert i == wait_for_sec_cached(i)

    # cached values
    for i in [2, 5, 8]:
        start_time = time.time()
        wait_for_sec_cached(i)
        assert time.time() - start_time < 1

    # non-cached values
    for i in [4]:
        start_time = time.time()
        wait_for_sec_cached(i)
        assert time.time() - start_time > 0

    # update cache
    time_slots = [2, 10]
    for i in time_slots:
        assert i == wait_for_sec_cached(i)

    # cached values
    for i in [2, 5, 8]:
        start_time = time.time()
        wait_for_sec_cached(i)
        assert time.time() - start_time < 1
