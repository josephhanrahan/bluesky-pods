from pathlib import PurePath
from tempfile import mkdtemp

import bluesky.plans as bp
import matplotlib.pyplot as plt
from bluesky import RunEngine
from bluesky.callbacks.best_effort import BestEffortCallback
from bluesky.plans import *
from tiled.client import from_uri
from bluesky_tiled_plugins import TiledWriter, CatalogOfBlueskyRuns


# ---- RunEngine setup ----
RE = RunEngine()
bec = BestEffortCallback()
RE.subscribe(bec)
plt.ion()

# ---- Tiled setup ----
tiled_writing_client = c = from_uri("http://proxy:9000/tiled/", api_key="secret")
tw = TiledWriter(tiled_writing_client)
RE.subscribe(tw)
c = CatalogOfBlueskyRuns(c.context, item=c.item, structure_clients=c.structure_clients)

# ---- Device setup ----

# ophyd_async
from ophyd_async import sim
from ophyd_async.core import StaticPathProvider, UUIDFilenameProvider, init_devices
pattern_generator = sim.PatternGenerator()
path_provider = StaticPathProvider(UUIDFilenameProvider(), PurePath(mkdtemp()))

with init_devices():
    stage = sim.SimStage(pattern_generator)
    pdet = sim.SimPointDetector(pattern_generator)
    bdet = sim.SimBlobDetector(path_provider, pattern_generator)
