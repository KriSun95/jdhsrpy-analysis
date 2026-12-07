# 2018 September 9

The analysis here pertains to the impulsive phase of the flare.

All code here exists in the ``jdhsrpy`` repository; however, some of this code relies on a very early version of that code. Therefore, some editing may need to take place.

The whole impulsive time is designated in some of the scripts as ``2831`` meaning the time ranged from 28 to 30 minutes past the hour. This is from the impuslive time range shown for this even in [Cooper et al. 2021](https://academic.oup.com/mnras/article/507/3/3936/6354806).

The impulsive phase was then broken down into 3 different times which extended a little beyond the original 28-31 minute window.

The impulsive flare was found to contain non-thermal emission.

Grade 0 counts were used in this analysis and so no pile-up corrections, etc., are needed.

What are the files:

- The Notebooks labelled with "impulsive-breakdown" refer to the breakdown of the impulsive phase, the ones without that in the title refer to fitting the original 2831 range.
- The ``nup`` files contain the lines used with the [NuSTAR Pipeline](https://krisun95.github.io/jdhsrpy/setting_up_nustar_data.html#processing-nustar-data) to produce the spectral files from the downloaded ones.
- The [time filter](https://krisun95.github.io/jdhsrpy/auto_examples/plot_full_pipeline.html#gti-file) and ["seeSpectrum"](https://krisun95.github.io/jdhsrpy/auto_examples/plot_nustar_spectral_fitting.html#inspecting-the-spectrum) Python scripts rely on the legacy code so these probably will not run as is but are incredibly simple to recreate via the extensive tools made available in ``jdhsrpy``.
- The region files were created using [SAOImageDS9](https://krisun95.github.io/jdhsrpy/setting_up_nustar_data.html#getting-a-region-file) but this can now be created in the available codebase directly as described in the previous link.
