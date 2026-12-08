"""
Cereating region files.
"""

import ntpath
import os

import astropy.units as u
import matplotlib.pyplot as plt
import numpy as np

from jdhsrpy.io import write_region_file
from jdhsrpy.list_filters import by_time
from jdhsrpy.nustar_core import NustarEvt, draw_grid, utc_from_nustar_time
from jdhsrpy.shapes import circle_shape
from jdhsrpy.utils import helioprojective_to_radec
from jdhsrpy.visualize import shape_plot

DIRECTORY, FILENAME = ntpath.split(__file__)

CREATE_FILES_PREFLARE = False
CREATE_FILES_FLARE = False

obs_id = "20619002001"

file_dir = f"/Users/kris/Documents/umnPostdoc/projects/analysis/nustarNov2021/data/nsNov2021on17-19-21/nustarFiles/nsNov19/{obs_id}/event_cl/"

orig_files = [
    os.path.join(file_dir, f"nu{obs_id}A06_cl_grade0_sunpos.evt"),
    os.path.join(file_dir, f"nu{obs_id}B06_cl_grade0_sunpos.evt"),
]

time_1 = "2021-11-20T00:46:30"
time0 = "2021-11-20T00:51:00"
time1 = "2021-11-20T00:55:30"
preflare = [time_1, time0]
flare = [time0, time1]

cx = -440 << u.arcsec
cy = 230 << u.arcsec
r = 100 << u.arcsec

for f in zip(orig_files):
    for time, ts in zip([preflare, flare], ["preflare", "flare"]):
        nustar_object = NustarEvt(evt_filename=f[0])

        # image stuff
        bottom_left = [-1000, -700] << u.arcsec
        top_right = [300, 600] << u.arcsec
        m = nustar_object.nustar_map(bottom_left, 
                                     top_right, 
                                     event_data=by_time(nustar_object.cleaned_evt_data, time[0], time[1]))

        circle_region_new = circle_shape((cx, cy), r)

        fig = plt.figure()
        ax = fig.add_subplot(projection=m)
        m.plot(axes=ax)
        shape_plot(circle_region_new, m.coordinate_frame, color="tab:purple", ls="--", lw=2)
        draw_grid(m, ax)
        plt.title(f"FPM{nustar_object.fpm}\nTime: {time}")
        plt.show()

        mid_time = np.mean(utc_from_nustar_time(nustar_object.cleaned_evt_data["TIME"]))
        ra, dec = helioprojective_to_radec(cx, cy, mid_time)
        filename_reg = f"/Users/kris/Documents/umnPostdoc/projects/analysis/jessie-hsr/jdhsrpy-analysis/jdhsrpy-analysis/analysis_scripts/2021-11-17to21/20619002001/{ts}/fpm{nustar_object.fpm}_reg.reg"
        write_region_file(ra, dec, r, filename_reg)
