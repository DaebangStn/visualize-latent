import time
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

import datashader as ds
import datashader.transfer_functions as tf

import holoviews as hv
from holoviews.operation.datashader import datashade
hv.extension("bokeh")
from bokeh.io import show


num = 10000
np.random.seed(1)

dists = {cat: pd.DataFrame(dict([('x', np.random.normal(x, s, num)),
                                 ('y', np.random.normal(y, s, num)),
                                 ('val', val),
                                 ('cat', cat)]))
         for x, y, s, val, cat in
         [(2, 2, 0.03, 10, "d1"),
          (2, -2, 0.10, 20, "d2"),
          (-2, -2, 0.50, 30, "d3"),
          (-2, 2, 1.00, 40, "d4"),
          (0, 0, 3.00, 50, "d5")]}

df = pd.concat(dists, ignore_index=True)
df["cat"] = df["cat"].astype("category")

start = time.time()

renderer = hv.renderer('bokeh')
plot = renderer.get_plot(hv.Points(df)).state
show(plot)

# img = tf.shade(ds.Canvas().points(df,'x','y'))
# plt.imshow(img.to_pil())
# plt.show()

print("Elapsed time: ", time.time() - start)
