%global debug_package %{nil}
%global instdir %{_prefix}/lib/%{name}
%global appid com.syntevo.SmartSynchronize
%global upstream_version 4_6_3

Name:           smartsynchronize
Version:        4.6.3
Release:        1%{?dist}
Summary:        Visual file and directory comparison and synchronization tool
License:        LicenseRef-proprietary
URL:            https://www.syntevo.com/smartsynchronize/
Source0:        https://downloads.syntevo.com/downloads/smartsynchronize/smartsynchronize-linux-%{upstream_version}.tar.gz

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
* Sun Nov 08 2026 Yuri <yuri@localhost> - 4.6.3-1
- Initial RPM package