# Least recently used cache

[The cache](LRU%20Cache.py) keeps the least recently accessed key first. With room for two keys, insert A and B, read A, then insert C. B leaves the cache because reading A made it more recent.

A missing key returns `-1`. A capacity of zero disables storage. Run `python "LRU Cache.py"` in this directory to verify reads, updates and eviction.
