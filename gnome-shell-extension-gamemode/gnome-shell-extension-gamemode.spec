%define extension   gamemodeshellextension
%define uuid        %{extension}@trsnaqe.com

Name:           gnome-shell-extension-gamemode
Version:        23
Release:        1%{?dist}
Summary:        GameMode integration for GNOME Shell
License:        LGPL-2.1-only
URL:            https://github.com/trsnaqe/gamemode-shell-extension
Source0:        https://www.gnu.org/licenses/old-licenses/lgpl-2.1.md

BuildRequires:  meson
BuildRequires:  gettext
BuildRequires:  glib2
BuildRequires:  git
BuildRequires:  jq
Requires:       gnome-shell >= 45
Requires:       gamemode
Recommends:     gnome-extensions-app
BuildArch:      noarch

%description
GNOME Shell extension to integrate with GameMode. Can display
an icon when GameMode is active and also emit notifications
when the global GameMode status changes.

%prep
git clone --depth 1 %{url}.git %{extension}-%{version}
%setup -q -T -D -n %{extension}-%{version}
jq '.version = %{version}' metadata.json > metadata.tmp && mv metadata.tmp metadata.json
cp %{SOURCE0} .

%conf
%meson

%build
%meson_build

%install
%meson_install
%find_lang %{uuid}

%files -f %{uuid}.lang
%doc README.md
%license lgpl-2.1.md
%{_datadir}/gnome-shell/extensions/%{uuid}/
%{_datadir}/glib-2.0/schemas/org.gnome.shell.extensions.%{extension}.gschema.xml

%changelog
* Tue Dec 08 2026 Yuri Bugelli <yuri@yuribugelli.it> - 23-1
- Initial package
