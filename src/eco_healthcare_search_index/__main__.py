"""Run a synthetic encounter ledger example."""

import gc
import os
from tempfile import mkstemp

from . import EcoHealthcareSearchIndexStore


def main() -> None:
    descriptor, database = mkstemp(suffix=".sqlite")
    os.close(descriptor)
    try:
        store = EcoHealthcareSearchIndexStore(database)
        record = store.append({"kind": "encounter", "status": "active"})
        print(record)
        print(f"verified={store.verify()}")
    finally:
        gc.collect()
        if os.path.exists(database):
            os.unlink(database)


if __name__ == "__main__":
    main()
