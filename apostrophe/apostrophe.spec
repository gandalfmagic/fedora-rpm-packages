%global appid org.gnome.gitlab.somas.Apostrophe

Name:           apostrophe
Epoch:          1
Version:        3.5
Release:        6%{?dist}
Summary:        Distraction-free Markdown editor

BuildArch:      noarch

License:        GPL-3.0-or-later
URL:            https://apps.gnome.org/Apostrophe/
Source0:        https://gitlab.gnome.org/World/apostrophe/-/archive/v%{version}/%{name}-v%{version}.tar.gz#/%{name}-%{version}.tar.gz
Patch0:         apostrophe-weasyprint.patch
Patch1:         apostrophe-direct-pandoc.patch

BuildRequires:  appstream
BuildRequires:  desktop-file-utils
BuildRequires:  gettext
BuildRequires:  glib2-devel
BuildRequires:  gobject-introspection-devel
BuildRequires:  gtk4-devel
BuildRequires:  libadwaita-devel
BuildRequires:  meson
BuildRequires:  python3-devel

Requires:       dconf
Requires:       glib2
Requires:       graphene
Requires:       gtk4
Requires:       gtksourceview5
Requires:       hicolor-icon-theme
Requires:       libadwaita
Requires:       libspelling
Requires:       pango
Requires:       python3
Requires:       python3-chardet
Requires:       python3-gobject
Requires:       pandoc
Requires:       python3-regex
Requires:       webkitgtk6.0
Requires:       weasyprint
Recommends:     texlive-dvipng
Recommends:     texlive-xetex

%description
Apostrophe is a distraction-free Markdown editor for GNOME. It supports live
previews, multiple export formats, focus mode, and a clean interface for
writing structured documents.

%prep
%autosetup -p1 -n %{name}-v%{version}

%build
%meson
%meson_build

%install
%meson_install
%find_lang %{name}

%check
%meson_test
desktop-file-validate %{buildroot}%{_datadir}/applications/%{appid}.desktop
appstreamcli validate --no-net --explain %{buildroot}%{_metainfodir}/%{appid}.metainfo.xml
glib-compile-schemas --dry-run --strict %{buildroot}%{_datadir}/glib-2.0/schemas/

%files -f %{name}.lang
%license LICENSE
%doc AUTHORS NEWS README.md
%{_bindir}/%{name}
%{python3_sitelib}/%{name}/
%{_datadir}/%{name}/
%{_datadir}/applications/%{appid}.desktop
%{_datadir}/dbus-1/services/%{appid}.service
%{_datadir}/glib-2.0/schemas/%{appid}.gschema.xml
%{_datadir}/icons/hicolor/scalable/apps/%{appid}.svg
%{_datadir}/icons/hicolor/symbolic/apps/%{appid}-symbolic.svg
%{_metainfodir}/%{appid}.metainfo.xml

%changelog
* Thu Dec 10 2026 Yuri Bugelli <yuri@yuribugelli.it> - 1:3.5-6
- Install recommended TeX dependencies by default

* Thu Dec 10 2026 Yuri Bugelli <yuri@yuribugelli.it> - 1:3.5-5
- Decode byte input before Pandoc exports and require the WeasyPrint CLI
- Add weak TeX dependencies for inline math and XeLaTeX export

* Thu Dec 10 2026 Yuri Bugelli <yuri@yuribugelli.it> - 1:3.5-4
- Add an epoch to supersede Fedora's Apostrophe removal metadata

* Thu Dec 10 2026 Yuri Bugelli <yuri@yuribugelli.it> - 3.5-3
- Translate the legacy MathJax option to Fedora Pandoc CLI syntax

* Thu Dec 10 2026 Yuri Bugelli <yuri@yuribugelli.it> - 3.5-2
- Invoke Pandoc directly to avoid optional TeX dependency recommendations

* Wed Dec 09 2026 Yuri Bugelli <yuri@yuribugelli.it> - 3.5-1
- Initial RPM package
