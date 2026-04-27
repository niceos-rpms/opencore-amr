%global sovermajor 0

Name:           opencore-amr
Version:        0.1.6
Release:        1%{?dist}
Summary:        OpenCORE AMR-NB/WB speech codec library
Summary(ru):    Библиотека речевых кодеков OpenCORE AMR-NB/WB
License:        Apache-2.0
URL:            http://sourceforge.net/projects/opencore-amr/
Source0:        http://downloads.sourceforge.net/%{name}/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

# RU: Патч для исправления pkg-config файла.
# EN: Patch to fix the pkg-config file.
Patch0:         https://src.fedoraproject.org/rpms/opencore-amr/raw/rawhide/f/opencore-amr-0.1.3-fix_pc.patch

BuildRequires:  gcc-c++
BuildRequires:  make

%description
Library implementing the OpenCORE Framework Adaptive Multi Rate Narrowband and Wideband speech codecs.

%description -l ru
Библиотека, реализующая в рамках OpenCORE Framework речевые кодеки Adaptive Multi Rate (узкополосный и широкополосный).

%package devel
Summary:        Development files for %{name}
Summary(ru):    Файлы разработки для %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
The %{name}-devel package contains libraries and header files for developing applications that use %{name}.

%description -l ru -n %{name}-devel
Пакет %{name}-devel содержит библиотеки и заголовочные файлы для разработки приложений, использующих %{name}.

%prep
%autosetup -p1
mv opencore/README opencore/README.opencore

%build
%configure \
    --disable-static
%make_build

%install
%make_install


%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license LICENSE
%doc README opencore/ChangeLog opencore/NOTICE opencore/README.opencore
%{_libdir}/libopencore-amr??.so.%{sovermajor}{,.*}

%files devel
%{_includedir}/opencore-amr??
%{_libdir}/libopencore-amr??.so
%{_libdir}/pkgconfig/opencore-amr??.pc

%changelog
* Wed Jan 28 2026 NiceOS Team <niceos@ncsgp.ru> - 0.1.6-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
