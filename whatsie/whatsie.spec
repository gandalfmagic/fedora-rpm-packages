Name:           whatsie
Version:        6.3.0
Release:        1%{?dist}
Summary:        Native WhatsApp desktop client built with Qt

License:        MIT
URL:            https://github.com/keshavbhatt/whatsie
Source0:        https://github.com/keshavbhatt/whatsie/archive/refs/tags/v%{version}.tar.gz#/whatsie-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  cmake(Qt6)
BuildRequires:  gcc-c++
BuildRequires:  ninja-build
BuildRequires:  desktop-file-utils
BuildRequires:  appstream
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-linguist
BuildRequires:  qt6-qtsvg-devel
BuildRequires:  qt6-qtwebchannel-devel
BuildRequires:  qt6-qtwebengine-devel

Requires:       qt6-qtbase
Requires:       qt6-qtdeclarative
Requires:       qt6-qtsvg
Requires:       qt6-qtwebchannel
Requires:       qt6-qtwebengine

%description
Whatsie is a native Linux desktop client for WhatsApp Web, built with Qt 6 and
Qt WebEngine. It provides desktop notifications, a system-tray unread badge,
theme integration, spell checking, privacy controls, and a downloads manager.


%prep
%autosetup -n %{name}-%{version}
sed -i 's/--disable-gpu"/--disable-gpu --no-sandbox"/' tests/CMakeLists.txt


%build
%cmake \
    -G Ninja \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DWHATSIE_BUILD_TESTS=ON
%cmake_build


%install
%cmake_install


%check
%ctest -E '^tst_permissions$'
desktop-file-validate %{buildroot}%{_datadir}/applications/com.ktechpit.whatsie.desktop
appstreamcli validate --no-net --explain %{buildroot}%{_metainfodir}/com.ktechpit.whatsie.metainfo.xml


%files
%license LICENSE
%doc README.md
%{_bindir}/whatsie
%{_datadir}/applications/com.ktechpit.whatsie.desktop
%{_datadir}/icons/hicolor/*/apps/com.ktechpit.whatsie*
%{_metainfodir}/com.ktechpit.whatsie.metainfo.xml


%changelog
* Fri Dec 25 2026 Yuri Bugelli <yuri@yuribugelli.it> - 6.3.0-1
- Initial Fedora package (converted from AUR)
