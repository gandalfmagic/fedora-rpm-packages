%global appid io.gitlab.news_flash.NewsFlash
%global debug_package %{nil}

Name:           newsflash
Version:        6.1.0
Release:        3%{?dist}
Summary:        Feed reader for existing web-based RSS reader accounts

License:        GPL-3.0-or-later
URL:            https://apps.gnome.org/NewsFlash/
Source0:        https://gitlab.com/news-flash/news_flash_gtk/-/archive/v.%{version}/news_flash_gtk-v.%{version}.tar.gz#/newsflash-%{version}.tar.gz
Patch0:         newsflash-gtk4-video-sink.patch

ExclusiveArch:  x86_64

BuildRequires:  appstream
BuildRequires:  blueprint-compiler
BuildRequires:  cairo-devel
BuildRequires:  cargo
BuildRequires:  clang
BuildRequires:  clapper-devel
BuildRequires:  desktop-file-utils
BuildRequires:  fontconfig-devel
BuildRequires:  gcc
BuildRequires:  gettext
BuildRequires:  git
BuildRequires:  glib2-devel
BuildRequires:  graphene-devel
BuildRequires:  gstreamer1-devel
BuildRequires:  gtk4-devel
BuildRequires:  gtksourceview5-devel
BuildRequires:  libadwaita-devel
BuildRequires:  libseccomp-devel
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  openssl-devel
BuildRequires:  pango-devel
BuildRequires:  rust
BuildRequires:  sqlite-devel
BuildRequires:  webkitgtk6.0-devel

Requires:       cairo
Requires:       clapper
Requires:       clapper-enhancers
Requires:       fontconfig
Requires:       glib2
Requires:       glibc
Requires:       graphene
Requires:       gstreamer1
Requires:       gstreamer1-plugin-libav
Requires:       gstreamer1-plugin-gtk4
Requires:       gstreamer1-plugins-bad-free
Requires:       gstreamer1-plugins-base
Requires:       gstreamer1-plugins-good
Requires:       gtk4
Requires:       gtksourceview5
Requires:       hicolor-icon-theme
Requires:       libadwaita
Requires:       libgcc
Requires:       libseccomp
Requires:       pango
Requires:       sqlite-libs

%description
NewsFlash is a feed reader designed to complement an existing web-based RSS
reader account. It synchronizes feeds and read state while providing desktop
notifications, search, tags, and offline article access.

%prep
%autosetup -p1 -n news_flash_gtk-v.%{version}

mkdir -p %{_vpath_builddir}/cargo-home
CARGO_HOME="$PWD/%{_vpath_builddir}/cargo-home" \
  cargo fetch --locked --target "$(rustc --print host-tuple)"

%build
export PASSWORD_CRYPT_KEY="ypsSXCLhJngks9qGUAqShd8JjRaZ824wT3e"
export CARGO_NET_OFFLINE=true
export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
export CARGO_PROFILE_RELEASE_LTO=true
export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=1
export CARGO_PROFILE_RELEASE_DEBUG=2
export CARGO_PROFILE_RELEASE_STRIP=false

%meson
%meson_build

%install
%meson_install
%find_lang %{name}

ln -s %{appid} %{buildroot}%{_bindir}/%{name}

%check
%meson_test
desktop-file-validate %{buildroot}%{_datadir}/applications/%{appid}.desktop
appstreamcli validate --no-net --explain %{buildroot}%{_metainfodir}/%{appid}.appdata.xml

%files -f %{name}.lang
%license LICENSE
%doc README.md
%{_bindir}/%{appid}
%{_bindir}/%{name}
%{_datadir}/applications/%{appid}.desktop
%{_datadir}/dbus-1/services/%{appid}.service
%{_datadir}/icons/hicolor/scalable/apps/%{appid}.svg
%{_datadir}/icons/hicolor/symbolic/apps/%{appid}-symbolic.svg
%{_metainfodir}/%{appid}.appdata.xml

%changelog
* Thu Dec 10 2026 Yuri Bugelli <yuri@yuribugelli.it> - 6.1.0-3
- Use the GTK4 paintable sink to avoid Clapper GL conversion crashes

* Wed Dec 09 2026 Yuri Bugelli <yuri@yuribugelli.it> - 6.1.0-2
- Add Clapper URL enhancers and GStreamer playback plugins

* Wed Dec 09 2026 Yuri Bugelli <yuri@yuribugelli.it> - 6.1.0-1
- Initial RPM package
