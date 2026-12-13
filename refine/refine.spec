%global app_id page.tesk.Refine

Name:           refine
Version:        0.9.0
Release:        1%{?dist}
Summary:        Tweak various aspects of GNOME

BuildArch:      noarch

License:        GPL-3.0-or-later
URL:            https://tesk.page/refine/
Source0:        https://gitlab.gnome.org/TheEvilSkeleton/Refine/-/archive/%{version}/Refine-%{version}.tar.gz

# Mark the application as D-Bus activatable
# https://gitlab.gnome.org/TheEvilSkeleton/Refine/-/merge_requests/67
Patch0:         refine-dbus-activatable.patch

BuildRequires:  appstream
BuildRequires:  blueprint-compiler >= 0.14.0
BuildRequires:  desktop-file-utils
BuildRequires:  gettext
BuildRequires:  glib2-devel
BuildRequires:  gtk4-devel
BuildRequires:  libadwaita-devel
BuildRequires:  meson >= 1.5.0
BuildRequires:  python3-devel >= 3.12

Requires:       dconf
Requires:       glib2
Requires:       gtk4
Requires:       hicolor-icon-theme
Requires:       libadwaita
Requires:       libportal
Requires:       pango
Requires:       python3 >= 3.12
Requires:       python3-gobject


%description
Refine is a GNOME application for adjusting appearance, mouse and touchpad,
power, sound, shell, compositor, and wellbeing settings.


%prep
%autosetup -n Refine-%{version} -p1


%build
%meson -Dexec_name_as_base_id=true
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
%{_bindir}/%{app_id}
%{_datadir}/%{name}/
%{_datadir}/applications/%{app_id}.desktop
%{_datadir}/dbus-1/services/%{app_id}.service
%{_datadir}/glib-2.0/schemas/%{app_id}.gschema.xml
%{_datadir}/icons/hicolor/scalable/apps/%{app_id}.svg
%{_datadir}/icons/hicolor/symbolic/apps/%{app_id}-symbolic.svg
%{_metainfodir}/%{app_id}.metainfo.xml


%changelog
* Sun Dec 13 2026 Yuri Bugelli <yuri@yuribugelli.it> - 0.9.0-1
- Initial package (converted from Arch Linux PKGBUILD)
