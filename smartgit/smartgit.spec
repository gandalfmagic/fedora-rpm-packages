%global debug_package %{nil}
%global instdir %{_prefix}/lib/%{name}
%global appid com.syntevo.SmartGit
%global upstream_version 26_2_032

Name:           smartgit
Version:        26.2.032
Release:        1%{?dist}
Summary:        Graphical Git client
License:        LicenseRef-proprietary
URL:            https://www.smartgit.dev/
Source0:        https://download.smartgit.dev/smartgit/smartgit-%{upstream_version}-no-git-linux-amd64.tar.gz

ExclusiveArch:  x86_64
Requires:       gtk3
Requires:       git

%description
SmartGit is a graphical Git client for working with Git repositories.

%prep
%setup -q -n smartgit

%build
# The upstream release is a prebuilt application bundle.

%install
install -dm755 %{buildroot}%{instdir}
cp -a . %{buildroot}%{instdir}/

install -dm755 %{buildroot}%{instdir}/default
cat > %{buildroot}%{instdir}/default/preferences.yml <<'EOF'
git:
  executable: /usr/bin/git
  executable.absolute: /usr/bin/git
EOF

install -dm755 %{buildroot}%{_bindir}
ln -s ../lib/smartgit/bin/smartgit.sh %{buildroot}%{_bindir}/smartgit

install -dm755 %{buildroot}%{_datadir}/applications
cat > %{buildroot}%{_datadir}/applications/%{appid}.desktop <<'EOF'
[Desktop Entry]
Name=SmartGit
Comment=Graphical Git client
Exec=smartgit %U
Icon=smartgit
Terminal=false
Type=Application
Categories=Development;RevisionControl;
EOF

icon=$(find . -type f \( -iname '*smartgit*.png' -o -iname '*smartgit*.svg' \) -print -quit)
if [ -n "$icon" ]; then
  extension=${icon##*.}
  if [ "$extension" = svg ]; then
    icon_dir=%{buildroot}%{_datadir}/icons/hicolor/scalable/apps
  else
    icon_dir=%{buildroot}%{_datadir}/icons/hicolor/128x128/apps
  fi
  install -Dm644 "$icon" "$icon_dir/smartgit.$extension"
fi

%files
%{_bindir}/smartgit
%{instdir}/
%{_datadir}/applications/%{appid}.desktop
%{_datadir}/icons/hicolor/*/apps/smartgit.*

%changelog
* Sun Dec 27 2026 Yuri Bugelli <yuri@yuribugelli.it> - 26.2.032-1
- Update to 26.2.032

* Tue Dec 08 2026 Yuri Bugelli <yuri@yuribugelli.it> - 26.2.029-1
- Update to 26.2.029

* Sun Nov 08 2026 Yuri Bugelli <yuri@yuribugelli.i> - 26.1.057-2
- Use system Git to avoid dependencies on obsolete OpenSSL 1.1 libraries

* Sun Nov 08 2026 Yuri Bugelli <yuri@yuribugelli.i> - 26.1.057-1
- Initial RPM package