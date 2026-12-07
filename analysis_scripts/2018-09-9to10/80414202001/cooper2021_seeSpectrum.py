import matplotlib.pyplot as plt
import sys
sys.path.insert(0, '/Users/kris/Documents/PhD/code/other/krispy-master/')
from krispy import nu_spec

dir_pha = ['./time2628/', './time2831/', './time3134/', './time3437/', './fullTime/']
f_pha = ['nu80414202001A06_chu23_S_cl_grade0_sr.pha', 'nu80414202001B06_chu23_S_cl_grade0_sr.pha']
fpm = ["A", "B"]

for d_pha in dir_pha:
    fig, ax = plt.subplots(1, len(f_pha), figsize=(9,7))
    for plot in range(len(f_pha)):

        channel, channel_error, counts, counts_error = nu_spec.nustar_FluxCtsSpec(d_pha+f_pha[plot])
        ax[plot].tick_params(axis='both', which='both', direction='in')

        ## plot spectrum created from Python
        ax[plot].errorbar(channel, counts, xerr=channel_error, yerr=counts_error, color='k', fmt='.', markersize=0.01)

        ax[plot].set_xlim([2,12])
        ax[plot].set_ylim([1e-1,3e3])
        ax[plot].set_title("FPM"+fpm[plot]+' NuSTAR Count Flux Spectrum')
        ax[plot].set_ylabel('Count s$^{-1}$ keV$^{-1}$')
        ax[plot].set_yscale('log')
        #ax[plot].set_xscale('log')
        ax[plot].set_xlabel('Energy [keV]')

    #plt.savefig(d_pha+"spectraBigRange.pdf", bbox_inches="tight")
    #plt.savefig(d_pha+"spectra.pdf", bbox_inches="tight")
    #plt.show()