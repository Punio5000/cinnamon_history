project(
	'cinnamon_history',
	version : '1.0.3',
	license : 'GPL-3.0-only',
	meson_version : '>= 0.57.0'
)

prefix = get_option('prefix')
datadir = get_option('datadir')
bindir = get_option('bindir')
libdir = get_option('libdir')
localedir = join_paths(prefix, datadir, 'locale')

data = join_paths(prefix, datadir, 'cinnamon_history')

configure_file(
	input: 'app.py',
	output: 'cinnamonhistory-gtk',
	configuration: {
		'DIR': data
	},
	install: true,
	install_dir: bindir,
	install_mode: 'rwxr-xr-x',
)

subdir('data')
subdir('po')
