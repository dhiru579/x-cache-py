from x_cache_py import x_lru_cache, x_fifo_cache, x_ltc_cache
import time


def wait_for_10thsec(seconds: int) -> int:
    time.sleep(float(f"0.{seconds}"))
    return seconds


def test_x_lru_cache():

    cache = x_lru_cache(capacity=2)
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


def test_x_fifo_cache():

    cache = x_fifo_cache(capacity=2)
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


def test_x_ltc_cache():

    cache = x_ltc_cache(capacity=3)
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
