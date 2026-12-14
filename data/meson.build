i18n = import('i18n')

i18n.merge_file(
	input: 'cinnamonhistory.desktop',
	output: 'cinnamonhistory.desktop',
	type: 'desktop',
	po_dir: join_paths(meson.project_source_root(), 'po'),
	install: true,
	install_dir: join_paths(datadir, 'applications'),
)

install_data(
	'window.ui',
	install_dir: data,
)
