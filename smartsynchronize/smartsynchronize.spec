%global debug_package %{nil}
%global instdir %{_prefix}/lib/%{name}
%global appid com.syntevo.SmartSynchronize
%global upstream_version 4_7_0

Name:           smartsynchronize
Version:        4.7.0
Release:        1%{?dist}
Summary:        Visual file and directory comparison and synchronization tool
License:        LicenseRef-proprietary
URL:            https://www.syntevo.com/smartsynchronize/
Source0:        https://download.syntevo.com/smartsynchronize/smartsynchronize-%{upstream_version}-linux-amd64.tar.gz
ExclusiveArch:  x86_64
Requires:       gtk3

%description
SmartSynchronize is a visual tool for comparing and synchronizing files and
directories.

%prep
%setup -q -n smartsynchronize

%build
# The upstream release is a prebuilt application bundle.

%install
install -dm755 %{buildroot}%{instdir}
cp -a . %{buildroot}%{instdir}/

install -dm755 %{buildroot}%{_bindir}
ln -s ../lib/smartsynchronize/bin/smartsynchronize.sh \
  %{buildroot}%{_bindir}/smartsynchronize

install -dm755 %{buildroot}%{_datadir}/applications
cat > %{buildroot}%{_datadir}/applications/%{appid}.desktop <<'EOF'
[Desktop Entry]
Name=SmartSynchronize
Comment=Compare and synchronize files and directories
Exec=smartsynchronize %F
Icon=smartsynchronize
Terminal=false
Type=Application
Categories=Utility;FileTools;
EOF

icon=$(find . -type f \( -iname '*smartsynchronize*.png' -o -iname '*smartsynchronize*.svg' \) -print -quit)
if [ -n "$icon" ]; then
  extension=${icon##*.}
  if [ "$extension" = svg ]; then
    icon_dir=%{buildroot}%{_datadir}/icons/hicolor/scalable/apps
  else
    icon_dir=%{buildroot}%{_datadir}/icons/hicolor/128x128/apps
  fi
  install -Dm644 "$icon" "$icon_dir/smartsynchronize.$extension"
fi

%files
%{_bindir}/smartsynchronize
%{instdir}/
%{_datadir}/applications/%{appid}.desktop
%{_datadir}/icons/hicolor/*/apps/smartsynchronize.*

%changelog
* Tue Dec 08 2026 Yuri Bugelli <yuri@yuribugelli.it> - 4.7.0-1
- Update to 4.7.0

* Sun Nov 08 2026 Yuri Bugelli <yuri@yuribugelli.i> - 4.6.3-1
- Initial RPM package