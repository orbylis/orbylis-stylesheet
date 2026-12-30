project(
    'io.elementary.stylesheet',
    version: '27.0'
)

i18n = import('i18n')
sass = find_program('sassc')

install_exec = meson.current_source_dir() / 'meson' / 'install-to-dir.py'

outfiles = [
    'gtk.css',
    'gtk-dark.css',
]

subdir('data')
subdir('po')
subdir('src')

# The Sass sources, for orbylis-qt-theme to take its colors from (orbylis-stylesheet-devel)
install_subdir('src/gtk-4.0',
    install_dir: get_option('datadir') / 'orbylis-stylesheet' / 'scss',
    strip_directory: true,
    exclude_directories: ['assets'],
    exclude_files: ['meson.build', 'glass.scss.in', 'tokyo.scss.in']
)

test('tokyo-contrast', find_program('tests/tokyo-contrast.py'), args: [meson.current_build_dir()])
