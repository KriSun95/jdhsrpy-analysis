import sys
sys.path.insert(0, '/Users/kris/Documents/PhD/code/other/krispy-master/')
from krispy import nustardo

orig_file = 'nu80414202001B06_chu23_S_cl_grade0.evt'
orig_file = 'nu80414202001B06_chu23_S_cl.evt'
# sep_fold = ['2628/', '2831/', '3134/', '3437/']
# time_edges = ['2018/09/09, 10:26:50', '2018/09/09, 10:28:30', '2018/09/09, 10:31:30', '2018/09/09, 10:34:30', '2018/09/09, 10:37:30']
sep_fold = ['3134_allGrades/']
time_edges = ['2018/09/09, 10:31:30', '2018/09/09, 10:34:30']

# sep_fold = ['fullTime/']
# time_edges = ['2018/09/09, 10:28:30', '2018/09/09, 10:37:30']

for e, sf in enumerate(sep_fold):
	new_file = nustardo.timefilter_evt(orig_file, time_range=[time_edges[e], time_edges[e+1]], save_dir='./time'+sf)

print('Finished.')
