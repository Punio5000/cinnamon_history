project(
	'cinnamon_history',
	version : '1.0.2',
	license : 'GPL-3.0-only',
	meson_version : '>= 0.57.0'
)

prefix = get_option('prefix')
datadir = get_option('datadir')
bindir = get_option('bindir')
libdir = get_option('libdir')
localedir = join_paths(prefix, datadir, 'locale')

install_data(
	'app.py',
	install_dir: bindir,
	install_mode: 'rwxr-xr-x',
	rename: ['cinnamonhistory-gtk'],
)

subdir('data')
subdir('po')
