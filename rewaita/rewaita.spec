%global app_id io.github.swordpuffin.rewaita

Name:           rewaita
Version:        1.1.8c
Release:        1%{?dist}
Summary:        Tool for recoloring GTK4 and Libadwaita applications

BuildArch:      noarch

License:        GPL-3.0-or-later
URL:            https://github.com/SwordPuffin/Rewaita
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires:  appstream
BuildRequires:  desktop-file-utils
BuildRequires:  gettext
BuildRequires:  glib2-devel
BuildRequires:  meson
BuildRequires:  python3-devel

Requires:       dconf
Requires:       gtk4
Requires:       gtksourceview5
Requires:       hicolor-icon-theme
Requires:       libadwaita
Requires:       libportal
Requires:       libportal-gtk4
Requires:       python3-fortune-python
Requires:       python3-gobject
Requires:       python3-numpy
Requires:       python3-pillow
Requires:       xdg-desktop-portal-gtk


%description
Rewaita recolors GTK3 and GTK4 applications with popular color schemes.
It supports custom themes, window controls, wallpapers, and effects such as
transparency, borders, and sharp corners.


%prep
%autosetup -n Rewaita-%{version}


%build
%meson
%meson_build


%install
%meson_install
%py_byte_compile %{python3} %{buildroot}%{_datadir}/%{name}/%{name}/
%find_lang %{name}


%check
%meson_test


%files -f %{name}.lang
%license COPYING
%doc README.md
%{_bindir}/%{name}
%{_datadir}/%{name}/
%{_datadir}/applications/%{app_id}.desktop
%{_datadir}/dbus-1/services/%{app_id}.service
%{_datadir}/glib-2.0/schemas/%{app_id}.gschema.xml
%{_datadir}/icons/hicolor/scalable/actions/brush-symbolic.svg
%{_datadir}/icons/hicolor/scalable/actions/hammer-symbolic.svg
%{_datadir}/icons/hicolor/scalable/actions/maximize-symbolic.svg
%{_datadir}/icons/hicolor/scalable/actions/minimize-symbolic.svg
%{_datadir}/icons/hicolor/scalable/actions/reload-symbolic.svg
%{_datadir}/icons/hicolor/scalable/apps/%{app_id}.svg
%{_datadir}/icons/hicolor/symbolic/apps/%{app_id}-symbolic.svg
%{_metainfodir}/%{app_id}.metainfo.xml


%changelog
* Sun Dec 13 2026 Yuri Bugelli <yuri@yuribugelli.it> - 1.1.8c-1
- Initial package (converted from Arch Linux PKGBUILD)
