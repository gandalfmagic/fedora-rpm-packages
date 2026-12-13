%global srcname bsdiff4

Name:           python-%{srcname}
Version:        1.4.4
Release:        1%{?dist}
Summary:        Binary diff and patch using the BSDIFF4 format

License:        BSD-2-Clause AND BSD-Protection
URL:            https://github.com/ilanschnell/%{srcname}
Source0:        %{url}/archive/%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  python3-devel
BuildRequires:  python3-setuptools >= 40.8


%description
bsdiff4 is a Python implementation of binary diff and patch using the
BSDIFF4 format.
It includes a native extension and command-line tools for creating and
applying patches.


%package -n python3-%{srcname}
Summary:        %{summary}


%description -n python3-%{srcname}
bsdiff4 is a Python implementation of binary diff and patch using the
BSDIFF4 format.
It includes a native extension and command-line tools for creating and
applying patches.


%prep
%autosetup -n %{srcname}-%{version} -p1
head -n 28 LICENSE > LICENSE-bsdiff4
tail -n +29 LICENSE > LICENSE-cx_bsdiff


%generate_buildrequires
%pyproject_buildrequires


%build
%pyproject_wheel


%install
%pyproject_install
%pyproject_save_files %{srcname}


%check
%pyproject_check_import
cd %{_builddir}
%{py3_test_envvars} %{python3} -m unittest bsdiff4.tests


%files -n python3-%{srcname} -f %{pyproject_files}
%license LICENSE-bsdiff4 LICENSE-cx_bsdiff
%doc README.rst CHANGELOG.txt
%{_bindir}/%{srcname}
%{_bindir}/bspatch4


%changelog
* Sun Dec 13 2026 Yuri Bugelli <yuri@yuribugelli.it> - 1.4.4-1
- Initial package (converted from Arch Linux PKGBUILD)
