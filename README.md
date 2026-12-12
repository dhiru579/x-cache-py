# x-cache-py

Caching Decoratos for Python

Currently Supported Caches - LRU, FIFO, LTC

_for more details, check [API Reference](#api-reference)_

## Installation

```bash
# Clone the repository
git clone https://github.com/dhiru579/x-cache-py.git
cd x-cache-py/

# Build the package
uv build

# Install the package
uv pip install dist/\*.whl
```

## Developer Installation

```bash
# Install dev dependencies
uv sync --group dev

# Run tests
uv run pytest

# Generate an HTML coverage report
uv run pytest --cov=<package_name> --cov-report=html
```

## Usage

Once installed, you can import the library into your Python project:

```python
import x_cache_py

@x_cache_py.x_lru_cache(capacity=100)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

fibonacci(500) # now fibonacci uses LRU cache
```

## API Reference

The library provides the following Caching Decorators:

| Cache Decorators   | Eviction Policy                             |
| ------------------ | ------------------------------------------- |
| x_lru_cache        | Least Recently Used cache is evicted        |
| x_fifo_cache       | First arrived cache is evicted              |
| x_ltc_cache        | Least Time Consuming cache cache is evicted |

### Arguments

All decorators accept the following common argument:

| Argument | Type | Default | Description             |
| -------- | ---- | ------- | ----------------------- |
| capacity | int  | 100     | no of keys to be cached |

### Notes

- to generate key for cache, `functools._make_key` is used (which is also used by `functools.lru_cache`)  