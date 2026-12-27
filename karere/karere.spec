%global debug_package %{nil}
%global cef_version 156.0.31
%global cef_dir cef_binary_156.0.31+ge603d97+chromium-156.0.8078.100_linux64_minimal

Name:           karere
Version:        4.7.1
Release:        1%{?dist}
Summary:        Native WhatsApp desktop client
License:        GPL-3.0-or-later
URL:            https://github.com/tobagin/karere
Source0:        https://github.com/tobagin/karere/archive/refs/tags/v%{version}.tar.gz#/karere-%{version}.tar.gz
Source1:        https://github.com/tobagin/karere/releases/download/cef-156.0.31-proprietary-codecs/cef_binary_156.0.31%%2Bge603d97%%2Bchromium-156.0.8078.100_linux64_minimal.zip#/cef_binary_156.0.31+ge603d97+chromium-156.0.8078.100_linux64_minimal.zip

ExclusiveArch:  x86_64

BuildRequires:  blueprint-compiler
BuildRequires:  cargo
BuildRequires:  cmake
BuildRequires:  atk-devel
BuildRequires:  at-spi2-atk
BuildRequires:  at-spi2-core-devel
BuildRequires:  desktop-file-utils
BuildRequires:  gcc-c++
BuildRequires:  gettext
BuildRequires:  gtk4-devel
BuildRequires:  libadwaita-devel
BuildRequires:  libepoxy-devel
BuildRequires:  libXcomposite-devel
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  nss-devel
BuildRequires:  patchelf
BuildRequires:  unzip

Requires:       gtk4
Requires:       libadwaita

%description
Karere is a GTK4 desktop client for WhatsApp Web, using the Chromium Embedded
Framework to render web content.

%prep
%setup -q -n karere-%{version}

unzip -q %{SOURCE1} -d %{_builddir}/cef

cp -a \
  %{_builddir}/cef/%{cef_dir}/include \
  %{_builddir}/cef/%{cef_dir}/libcef_dll \
  %{_builddir}/cef/%{cef_dir}/cmake \
  %{_builddir}/cef/%{cef_dir}/CMakeLists.txt \
  %{_builddir}/cef/
cp -a %{_builddir}/cef/%{cef_dir}/Release/. %{_builddir}/cef/
cp -a %{_builddir}/cef/%{cef_dir}/Resources/. %{_builddir}/cef/
chmod +x %{_builddir}/cef/chrome-sandbox
cat > %{_builddir}/cef/archive.json <<'EOF'
{"type":"minimal","name":"cef_binary_156.0.31+ge603d97+chromium-156.0.8078.100_linux64_minimal.tar.bz2","sha1":"0000000000000000000000000000000000000000"}
EOF

# Vendor the locked crates so the actual build can run offline.
mkdir -p .cargo
cargo vendor --locked vendor > .cargo/config.toml

%build
export CEF_PATH="%{_builddir}/cef"
export CARGO_NET_OFFLINE=true
%meson -Dprofile=default
%meson_build

%install
%meson_install

install -dm755 %{buildroot}%{_libdir}/karere/cef
cp -a "%{_builddir}/cef/%{cef_dir}/Release/." \
  %{buildroot}%{_libdir}/karere/cef/
cp -a "%{_builddir}/cef/%{cef_dir}/Resources/." \
  %{buildroot}%{_libdir}/karere/cef/

# CEF's build helper leaves its downloaded SDK and archive under this versioned path.
rm -rf %{buildroot}%{_libdir}/karere/cef/%{cef_version}

# The build embeds CEF_PATH as an RPATH; replace it with package-managed lookup.
patchelf --remove-rpath %{buildroot}%{_bindir}/karere

install -dm755 %{buildroot}%{_libexecdir}/karere
mv %{buildroot}%{_bindir}/karere %{buildroot}%{_libexecdir}/karere/karere-bin
cat > %{buildroot}%{_bindir}/karere <<'EOF'
#!/bin/sh
export LD_LIBRARY_PATH="%{_libdir}/karere/cef${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
cd %{_datadir}/karere
exec %{_libexecdir}/karere/karere-bin "$@"
EOF
chmod 755 %{buildroot}%{_bindir}/karere

install -dm755 %{buildroot}%{_datadir}/karere
mv %{buildroot}%{_datadir}/locale %{buildroot}%{_datadir}/karere/locale

install -Dm644 LICENSE \
  %{buildroot}%{_datadir}/licenses/%{name}/LICENSE
install -Dm644 "%{_builddir}/cef/%{cef_dir}/LICENSE.txt" \
  %{buildroot}%{_datadir}/licenses/%{name}/CEF-LICENSE.txt

%files
%license %{_datadir}/licenses/%{name}/LICENSE
%license %{_datadir}/licenses/%{name}/CEF-LICENSE.txt
%{_bindir}/karere
%{_libexecdir}/karere/karere-bin
%{_libdir}/karere/cef/
%{_datadir}/applications/io.github.tobagin.karere.desktop
%{_datadir}/glib-2.0/schemas/io.github.tobagin.karere.gschema.xml
%{_datadir}/icons/hicolor/*/apps/io.github.tobagin.karere*
%{_datadir}/karere/locale/
%{_datadir}/metainfo/io.github.tobagin.karere.metainfo.xml

%changelog
* Sun Dec 27 2026 Yuri Bugelli <yuri@yuribugelli.it> - 4.7.1-1
- Update to 4.7.1

* Sun Nov 08 2026 Yuri Bugelli <yuri@yuribugelli.i> - 4.3.5-2
- Exclude CEF build cache and SDK sources from the runtime package

* Sun Nov 08 2026 Yuri Bugelli <yuri@yuribugelli.i> - 4.3.5-1
- Initial RPM package