%global srcname fortune-python

Name:           python-%{srcname}
Version:        1.1.2
Release:        1%{?dist}
Summary:        Self-contained Python clone of fortune

BuildArch:      noarch

License:        Apache-2.0 AND BSD-4-Clause
URL:            https://codeberg.org/jamesansley/fortune
Source0:        %{url}/archive/v%{version}.tar.gz#/%{srcname}-%{version}.tar.gz

BuildRequires:  python3-devel
BuildRequires:  python3-setuptools >= 65


%description
fortune-python is a self-contained Python implementation of fortune.
It provides a Python API and the fortune command-line application.


%package -n python3-%{srcname}
Summary:        %{summary}
Conflicts:      fortune-mod


%description -n python3-%{srcname}
fortune-python is a self-contained Python implementation of fortune.
It provides a Python API and the fortune command-line application.


%prep
%autosetup -n fortune
cp src/fortune/datfiles/LICENSE LICENSE.datfiles


%generate_buildrequires
%pyproject_buildrequires


%build
%pyproject_wheel


%install
%pyproject_install
%pyproject_save_files fortune


%check
%pyproject_check_import
PYTHONPATH=%{buildroot}%{python3_sitelib} \
  %{buildroot}%{_bindir}/fortune > fortune-output
test -s fortune-output


%files -n python3-%{srcname} -f %{pyproject_files}
%license LICENSE LICENSE.datfiles
%doc README.md
%{_bindir}/fortune


%changelog
* Sun Dec 13 2026 Yuri Bugelli <yuri@yuribugelli.it> - 1.1.2-1
- Initial package (converted from Arch Linux PKGBUILD)
