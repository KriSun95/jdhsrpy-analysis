import ntpath
import os.path
import sys

import astropy.units as u
from astropy.visualization import time_support
import matplotlib.dates as mdates
from matplotlib import gridspec
import sunpy

sys.path.insert(
    0, "/Users/kris/Documents/umnPostdoc/projects/analysis/jessie-hsr/jdhsrpy/"
)
import matplotlib.pyplot as plt

from jdhsrpy import nustar_core, screening, utils, visualize, list_filters

DIRECTORY, FILENAME = ntpath.split(__file__)

CREATE_FILES_PREFLARE = False
CREATE_FILES_FLARE = False

obs_id = "20619002001"

file_dir = "/Users/kris/Documents/umnPostdoc/projects/analysis/nustarNov2021/data/nsNov2021on17-19-21/nustarFiles/nsNov19/20619002001/"

orig_files = [
    os.path.join(file_dir, f"event_cl/nu{obs_id}A06_cl_grade0.evt"),
    os.path.join(file_dir, f"event_cl/nu{obs_id}B06_cl_grade0.evt"),
]
lvt_files = [
    os.path.join(file_dir, f"hk/nu{obs_id}A_fpm.hk"),
    os.path.join(file_dir, f"hk/nu{obs_id}B_fpm.hk"),
]


for _f, lvtf in zip(orig_files, lvt_files):
    f = os.path.join(file_dir, f"{_f[:-4]}_sunpos{_f[-4:]}")
    if not os.path.isfile(f):
        nustar_core.sunpos_evt(_f)

    nustar_object = nustar_core.NustarEvt(evt_filename=f)
    times, counts = nustar_object.rate_time_profile_array(lvtf)

    time_1 = "2021-11-20T00:46:30"
    time0 = "2021-11-20T00:51:00"
    time1 = "2021-11-20T00:55:30"

    # image stuff
    bottom_left = [-1000, -700] << u.arcsec
    top_right = [300, 600] << u.arcsec
    m = nustar_object.nustar_map(bottom_left, top_right)

    # plot the initial count rates and image
    time_support(format="unix_tai")
    fig = plt.figure(figsize=(11, 6))
    gs = gridspec.GridSpec(1, 2)

    axes0 = fig.add_subplot(gs[0, 0])
    axes = visualize.time_profile_plot(times, counts, axes=axes0)
    axes0.set_title(f"FPM{nustar_object.fpm} time profile")
    plt.xticks(rotation=30, ha="right")
    axes0.set_ylabel(f"{counts.unit:latex}")
    axes0.set_xlabel("Time")
    fmt = mdates.DateFormatter("%H:%M")
    axes0.xaxis.set_major_formatter(fmt)
    plt.xticks(rotation=30)

    visualize.vertical_line_of_time(time_1, c="r", axes=axes0)
    visualize.vertical_line_of_time(time0, c="r", axes=axes0)
    visualize.vertical_line_of_time(time0, c="g", axes=axes0, ls=":")
    visualize.vertical_line_of_time(time1, c="g", axes=axes0, ls=":")

    axes1 = fig.add_subplot(gs[0, 1], projection=m)
    m.plot(axes=axes1)
    nustar_core.draw_grid(m, axes1)

    plt.tight_layout()
    plt.savefig(
        os.path.join(DIRECTORY, f"intermediate_work/fpm{nustar_object.fpm}-time-profile-and-map.png"),
        bbox_inches="tight",
    )
    plt.show()

    # time filter
    time_support(format="unix_tai")
    fig = plt.figure(figsize=(11, 6))
    gs = gridspec.GridSpec(1, 2)
    timest, ctt = nustar_object.rate_time_profile_array(
        lvtf,
        event_data=list_filters.by_time(nustar_object.cleaned_evt_data, time0, time1),
        time_bins=times,  # we can make sure the same time bins are used between profiles
    )

    axes0 = fig.add_subplot(gs[0, 0])
    axes0 = visualize.time_profile_plot(times, counts, label="Full time")
    axes0 = visualize.time_profile_plot(timest, ctt, label=f"{time0}-{time1}", axes=axes0)
    axes0.set_title(f"FPM{nustar_object.fpm} time selection profiles")
    plt.xticks(rotation=30, ha="right")
    axes0.set_ylabel(f"{counts.unit:latex}")
    axes0.set_xlabel("Time")
    fmt = mdates.DateFormatter("%H:%M")
    axes0.xaxis.set_major_formatter(fmt)
    plt.xticks(rotation=30)
    plt.legend()

    mt = nustar_object.nustar_map(
        bottom_left, 
        top_right,
        event_data=list_filters.by_time(nustar_object.cleaned_evt_data, time0, time1)
    )
    axes1 = fig.add_subplot(gs[0, 1], projection=mt)
    mt.plot(axes=axes1)
    nustar_core.draw_grid(mt, axes1)
    axes1.set_title(f"Time range: {time0}-{time1}")

    plt.tight_layout()
    plt.savefig(
        os.path.join(DIRECTORY, f"intermediate_work/fpm{nustar_object.fpm}-time-profile-and-map-time-filtered.png"),
        bbox_inches="tight",
    )
    plt.show()

    # where do things brighten?
    # look at detectors
    time_support(format="unix_tai")
    plt.figure()
    for det in range(4):
        timesd, ctd = nustar_object.count_time_profile_array(
            event_data=list_filters.by_detector(nustar_object.cleaned_evt_data, det)
        )
        axes = visualize.time_profile_plot(timesd, ctd, label=f"Det{det}")
    plt.title(f"FPM{nustar_object.fpm} time profile - by detector")
    plt.xticks(rotation=30, ha="right")
    plt.ylabel(f"{ctd.unit:latex}")
    plt.xlabel("Time")
    plt.legend()
    plt.savefig(
        os.path.join(DIRECTORY, f"intermediate_work/fpm{nustar_object.fpm}-time-profile-by-detectors.png"),
        bbox_inches="tight",
    )
    plt.show()

    # look at region during flare and preflare
    bottom_left = [-540, 130] << u.arcsec
    top_right = [-340, 330] << u.arcsec
    time_support(format="unix_tai")
    fig = plt.figure(figsize=(11, 6))
    gs = gridspec.GridSpec(2, 2)

    axes0 = fig.add_subplot(gs[0, 0])
    timesr, ctr = nustar_object.rate_time_profile_array(
        lvtf,
        event_data=list_filters.by_region(
            list_filters.by_time(nustar_object.cleaned_evt_data, time_1, time0), 
            bottom_left, top_right
            )
    )
    visualize.time_profile_plot(times, counts, label="Full observed area", axes=axes0)
    visualize.time_profile_plot(timesr, ctr, label=f"{bottom_left}-{top_right}", axes=axes0)
    axes0.set_title(f"FPM{nustar_object.fpm} region time profiles")
    plt.xticks(rotation=30, ha="right")
    axes0.set_ylabel(f"{counts.unit:latex}")
    axes0.set_xlabel("Time")
    fmt = mdates.DateFormatter("%H:%M")
    axes0.xaxis.set_major_formatter(fmt)
    plt.xticks(rotation=30)
    plt.legend()

    m = nustar_object.field_of_view_map()
    mr = nustar_object.field_of_view_map(
        event_data=list_filters.by_region(
            list_filters.by_time(nustar_object.cleaned_evt_data, time_1, time0), 
            bottom_left, top_right
            )
    )
    axes1 = fig.add_subplot(gs[0, 1], projection=m)
    m.plot(axes=axes1, cmap="Greys")
    mr.plot(axes=axes1)
    nustar_core.draw_grid(m, axes1)
    axes1.set_title(f"Region: {bottom_left}-{top_right},\nTime range: {time0}-{time1}")
    plt.savefig(
        os.path.join(DIRECTORY, f"intermediate_work/fpm{nustar_object.fpm}-time-profile-and-map-time-and-region-filtered.png"),
        bbox_inches="tight",
    )

    axes0 = fig.add_subplot(gs[1, 0])
    timesr, ctr = nustar_object.rate_time_profile_array(
        lvtf,
        event_data=list_filters.by_region(
            list_filters.by_time(nustar_object.cleaned_evt_data, time0, time1), 
            bottom_left, top_right
            )
    )
    visualize.time_profile_plot(times, counts, label="Full observed area", axes=axes0)
    visualize.time_profile_plot(timesr, ctr, label=f"{bottom_left}-{top_right}", axes=axes0)
    axes0.set_title(f"FPM{nustar_object.fpm} region time profiles")
    plt.xticks(rotation=30, ha="right")
    axes0.set_ylabel(f"{counts.unit:latex}")
    axes0.set_xlabel("Time")
    fmt = mdates.DateFormatter("%H:%M")
    axes0.xaxis.set_major_formatter(fmt)
    plt.xticks(rotation=30)
    plt.legend()

    m = nustar_object.field_of_view_map()
    mr = nustar_object.field_of_view_map(
        event_data=list_filters.by_region(
            list_filters.by_time(nustar_object.cleaned_evt_data, time0, time1), 
            bottom_left, top_right
            )
    )
    axes1 = fig.add_subplot(gs[1, 1], projection=m)
    m.plot(axes=axes1, cmap="Greys")
    mr.plot(axes=axes1)
    nustar_core.draw_grid(m, axes1)
    axes1.set_title(f"Region: {bottom_left}-{top_right},\nTime range: {time0}-{time1}")
    plt.savefig(
        os.path.join(DIRECTORY, f"intermediate_work/fpm{nustar_object.fpm}-time-profile-and-map-time-and-region-filtered.png"),
        bbox_inches="tight",
    )
    
    plt.show()

    if CREATE_FILES_PREFLARE:
        save_dir = f"/Users/kris/Documents/umnPostdoc/projects/analysis/nustarNov2021/data/nsNov2021on17-19-21/nustarFiles/nsNov19/20619002001/event_cl/{utils.only_numbers(time_1)}_to_{utils.only_numbers(time0)}"
        os.makedirs(save_dir, exist_ok=True)
        screening.make_gti_file(
            "/Users/kris/Documents/umnPostdoc/projects/analysis/nustarNov2021/data/nsNov2021on17-19-21/nustarFiles/nsNov19/20619002001/event_cl/nu20619002001A06_gti.fits",
            save_name=f"{save_dir}/{utils.only_numbers(time_1)[-4:]}_to_{utils.only_numbers(time0)[-4:]}_gti.fits",
            good_time_interval=[time_1, time0],
            overwrite=True,
        )
        screening.time_filtered_evt_file(
            evt_file=f,
            time_range=[time_1, time0],
            save_dir=f"{save_dir}/",
            overwrite=True,
        )
    if CREATE_FILES_FLARE:
        save_dir = f"/Users/kris/Documents/umnPostdoc/projects/analysis/nustarNov2021/data/nsNov2021on17-19-21/nustarFiles/nsNov19/20619002001/event_cl/{utils.only_numbers(time0)}_to_{utils.only_numbers(time1)}"
        os.makedirs(save_dir, exist_ok=True)
        screening.make_gti_file(
            "/Users/kris/Documents/umnPostdoc/projects/analysis/nustarNov2021/data/nsNov2021on17-19-21/nustarFiles/nsNov19/20619002001/event_cl/nu20619002001A06_gti.fits",
            save_name=f"{save_dir}/{utils.only_numbers(time0)[-4:]}_to_{utils.only_numbers(time1)[-4:]}_gti.fits",
            good_time_interval=[time0, time1],
            overwrite=True,
        )
        screening.time_filtered_evt_file(
            evt_file=f,
            time_range=[time0, time1],
            save_dir=f"{save_dir}/",
            overwrite=True,
        )

print("Finished.")
