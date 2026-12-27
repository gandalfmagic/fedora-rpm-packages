# Exclude the macOS-specific osascript requirement from being automatically added
%global __requires_exclude ^/usr/bin/osascript$

Name:           gitfourchette
Version:        1.12.1
Release:        1%{?dist}
Summary:        The comfortable Git UI

License:        GPL-3.0-only
URL:            https://gitfourchette.org
Source0:        https://github.com/jorio/gitfourchette/archive/v%{version}/%{name}-%{version}.tar.gz
Patch0:         reproducible-metadata.patch

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-build
BuildRequires:  python3-installer
BuildRequires:  python3-setuptools
BuildRequires:  python3-wheel
BuildRequires:  python3-pygit2
BuildRequires:  python3-pyqt6
BuildRequires:  python3-pygments
BuildRequires:  git-core
BuildRequires:  libicns-utils
BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib

Requires:       git-core
Requires:       python3
Requires:       python3-pygit2
Requires:       python3-pyqt6
Requires:       python3-pygments
Requires:       hicolor-icon-theme

Recommends:     python3-psutil
Recommends:     python3-mfusepy

%description
GitFourchette is a native, comfortable Git UI written in Python using Qt.

%prep
%autosetup -p1

# Initialize a temporary git repository so pygit2 can read commit metadata
git init -b main
git config user.name "RPM Builder"
git config user.email "rpm@builder.local"
git add -A
git commit -m "%{version} release snapshot"

%build
python3 update_resources.py --freeze pyqt6

# Extract high-resolution icon from macOS ICNS bundle
icns2png -x pkg/pyinstaller/gitfourchette.icns

%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files gitfourchette

# Install desktop integration files
install -Dpm0644 pkg/flatpak/*.desktop %{buildroot}%{_datadir}/applications/org.gitfourchette.gitfourchette.desktop
install -Dpm0644 pkg/flatpak/*.png %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/org.gitfourchette.gitfourchette.png
install -Dpm0644 gitfourchette_512x512x32.png %{buildroot}%{_datadir}/icons/hicolor/512x512/apps/org.gitfourchette.gitfourchette.png
install -Dpm0644 pkg/flatpak/*.metainfo.xml %{buildroot}%{_datadir}/metainfo/org.gitfourchette.gitfourchette.metainfo.xml

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/*.desktop
appstream-util validate-relax --nonet %{buildroot}%{_datadir}/metainfo/*.metainfo.xml

%files -f %{pyproject_files}
%{_bindir}/gitfourchette
%{_bindir}/gitfourchette-askpass
%{_bindir}/gitfourchette-mount
%{_datadir}/applications/*.desktop
%{_datadir}/icons/hicolor/256x256/apps/*.png
%{_datadir}/icons/hicolor/512x512/apps/*.png
%{_datadir}/metainfo/*.metainfo.xml

%changelog
* Sun Dec 27 2026 Yuri Bugelli <yuri@yuribugelli.it> - 1.12.1-1
- Initial RPM package (converted from Arch linux package)
