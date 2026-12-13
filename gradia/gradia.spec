%global         app_id be.alexandervanhee.gradia
%global         commit 3ac3d8170233c835ea6b69f608a3d773c90950bb
%global         shortcommit %(c=%{commit}; echo ${c:0:7})

Name:           gradia
Version:        1.14.0~0^20260930.%{shortcommit}
Release:        1%{?dist}
Summary:        Screenshot annotation and editing tool

License:        GPL-3.0-or-later
URL:            https://apps.gnome.org/Gradia/
Source0:        https://github.com/AlexanderVanhee/Gradia/archive/%{commit}/Gradia-%{commit}.tar.gz

# Fix rotation direction
# https://github.com/AlexanderVanhee/Gradia/pull/369
Patch0:         gradia-image-rotation.patch
# Install the architecture-specific library in the lib directory
# https://github.com/AlexanderVanhee/Gradia/pull/376
Patch1:         gradia-use-libdir.patch
# Substitute the configured prefix for Tesseract paths
# https://github.com/AlexanderVanhee/Gradia/pull/377
Patch2:         gradia-tesseract-path.patch
# Fix opening files through D-Bus activation
# https://github.com/AlexanderVanhee/Gradia/pull/385
Patch3:         gradia-fix-open.patch
# Add D-Bus activation and desktop actions
# https://github.com/AlexanderVanhee/Gradia/pull/408
Patch4:         gradia-desktop-actions.patch

BuildRequires:  appstream
BuildRequires:  blueprint-compiler
BuildRequires:  desktop-file-utils
BuildRequires:  gcc
BuildRequires:  gettext
BuildRequires:  meson
BuildRequires:  python3-devel

BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gtk4) >= 4.12.0
BuildRequires:  pkgconfig(gtksourceview-5)
BuildRequires:  pkgconfig(libadwaita-1) >= 1.5.0
BuildRequires:  pkgconfig(pygobject-3.0) >= 3.48.0

Requires:       dconf
Requires:       gdk-pixbuf2
Requires:       glib2
Requires:       graphene
Requires:       gtk4 >= 4.12.0
Requires:       gtksourceview5
Requires:       hicolor-icon-theme
Requires:       libadwaita >= 1.5.0
Requires:       libportal
Requires:       libsoup3
Requires:       pango
Requires:       python3
Requires:       python3-cairo
Requires:       python3-gobject
Requires:       python3-pillow
Requires:       python3-pytesseract

Recommends:     tesseract
Recommends:     tesseract-langpack-eng


%description
Gradia is a screenshot annotation and editing tool for GNOME. It provides
annotation tools, image and gradient backgrounds, image adjustments, OCR,
and upload integrations.


%prep
%autosetup -n Gradia-%{commit} -p1


%build
%meson
%meson_build


%install
%meson_install
%py_byte_compile %{python3} %{buildroot}%{_datadir}/%{name}/%{name}/
rm -r %{buildroot}%{_datadir}/fonts
%find_lang %{name}


%check
%meson_test
desktop-file-validate %{buildroot}%{_datadir}/applications/%{app_id}.desktop
appstreamcli validate --no-net --explain %{buildroot}%{_metainfodir}/%{app_id}.metainfo.xml


%files -f %{name}.lang
%license COPYING
%doc README.md
%{_bindir}/%{name}
%{_libdir}/%{name}/libgradient_gen.so
%{_datadir}/%{name}/
%{_datadir}/applications/%{app_id}.desktop
%{_datadir}/dbus-1/services/%{app_id}.service
%{_datadir}/glib-2.0/schemas/%{app_id}.gschema.xml
%{_datadir}/icons/hicolor/scalable/apps/%{app_id}.svg
%{_datadir}/icons/hicolor/symbolic/apps/%{app_id}-symbolic.svg
%{_metainfodir}/%{app_id}.metainfo.xml


%changelog
* Sun Dec 13 2026 Yuri Bugelli <yuri@yuribugelli.it> - 1.14.0~0^20260930.3ac3d81-1
- Initial package (converted from Arch linux PKGBUILD)
