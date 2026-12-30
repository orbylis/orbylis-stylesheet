
%global debug_package %{nil}
Name:           orbylis-stylesheet
Version:        27.0
Release:        %autorelease -b 10
Summary:        GTK stylesheet of Orbylis Desktop
License:        GPL-3.0-or-later
URL:            https://github.com/orbylis/orbylis-stylesheet
# This spec lives in the source repository; the archive is "git archive" of the released commit
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  meson
BuildRequires:  python3
BuildRequires:  gcc
BuildRequires:  vala
BuildRequires:  gettext
BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib
BuildRequires:  sassc
BuildRequires:  git

%description
The GTK 3 and GTK 4 theme of Orbylis Desktop, in every accent color, with the
Tokyo and Stained Glass variants.

It originated at elementary OS (https://github.com/elementary/stylesheet) and
is now maintained by Orbylis Desktop.

%package devel
Summary:        Sass sources of the Orbylis stylesheet
Requires:       %{name} = %{version}-%{release}

%description devel
The stylesheet's Sass sources, for programs that draw with the desktop's colors
and are built from them (orbylis-qt-theme).

%prep
%autosetup

%build
%meson 
%meson_build

%install
%meson_install

%check
%meson_test

%files
%license COPYING
%{_metainfodir}/io.elementary.stylesheet.metainfo.xml
%{_datadir}/themes/io.elementary.stylesheet.banana-glass/
%{_datadir}/themes/io.elementary.stylesheet.banana-tokyo/
%{_datadir}/themes/io.elementary.stylesheet.banana/
%{_datadir}/themes/io.elementary.stylesheet.blueberry-glass/
%{_datadir}/themes/io.elementary.stylesheet.blueberry-tokyo/
%{_datadir}/themes/io.elementary.stylesheet.blueberry/
%{_datadir}/themes/io.elementary.stylesheet.bubblegum-glass/
%{_datadir}/themes/io.elementary.stylesheet.bubblegum-tokyo/
%{_datadir}/themes/io.elementary.stylesheet.bubblegum/
%{_datadir}/themes/io.elementary.stylesheet.cocoa-glass/
%{_datadir}/themes/io.elementary.stylesheet.cocoa-tokyo/
%{_datadir}/themes/io.elementary.stylesheet.cocoa/
%{_datadir}/themes/io.elementary.stylesheet.grape-glass/
%{_datadir}/themes/io.elementary.stylesheet.grape-tokyo/
%{_datadir}/themes/io.elementary.stylesheet.grape/
%{_datadir}/themes/io.elementary.stylesheet.latte-glass/
%{_datadir}/themes/io.elementary.stylesheet.latte-tokyo/
%{_datadir}/themes/io.elementary.stylesheet.latte/
%{_datadir}/themes/io.elementary.stylesheet.lime-glass/
%{_datadir}/themes/io.elementary.stylesheet.lime-tokyo/
%{_datadir}/themes/io.elementary.stylesheet.lime/
%{_datadir}/themes/io.elementary.stylesheet.mint-glass/
%{_datadir}/themes/io.elementary.stylesheet.mint-tokyo/
%{_datadir}/themes/io.elementary.stylesheet.mint/
%{_datadir}/themes/io.elementary.stylesheet.orange-glass/
%{_datadir}/themes/io.elementary.stylesheet.orange-tokyo/
%{_datadir}/themes/io.elementary.stylesheet.orange/
%{_datadir}/themes/io.elementary.stylesheet.slate-glass/
%{_datadir}/themes/io.elementary.stylesheet.slate-tokyo/
%{_datadir}/themes/io.elementary.stylesheet.slate/
%{_datadir}/themes/io.elementary.stylesheet.strawberry-glass/
%{_datadir}/themes/io.elementary.stylesheet.strawberry-tokyo/
%{_datadir}/themes/io.elementary.stylesheet.strawberry/

%files devel
%{_datadir}/orbylis-stylesheet/

%changelog
%autochangelog
