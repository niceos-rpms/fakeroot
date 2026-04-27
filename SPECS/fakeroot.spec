Name:           fakeroot
Version:        1.37.1.2
Release:        1%{?dist}
Summary:        Gives a fake root environment
Summary(ru):    Создаёт фейковое окружение с root-привилегиями
License:        GPL-3.0-or-later
URL:            https://tracker.debian.org/pkg/fakeroot
Source0:        https://ftp.debian.org/debian/pool/main/f/fakeroot/%{name}_%{version}.orig.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  libacl-devel
BuildRequires:  libcap-devel
%if 0%{?with_check}
BuildRequires:  toybox
%endif

Provides:       %{name}-ng = %{version}-%{release}
Obsoletes:      %{name}-ng

Requires:       %{name}-libs = %{version}-%{release}

%description
fakeroot runs commands in an environment that simulates having root privileges for
file operations. It intercepts common libc calls (such as chmod(2), stat(2), etc.)
and provides fake results as if the operations were performed by root.

%description -l ru
fakeroot запускает команды в окружении, где создаётся видимость наличия
root-привилегий при выполнении файловых операций. Программа подменяет стандартные
библиотечные вызовы (chmod(2), stat(2) и т. д.) на свои аналоги, которые симулируют
результат так, будто действия выполняет root.

%package        libs
Summary:        Libraries for fakeroot
Summary(ru):    Библиотеки для fakeroot

%description -n %{name}-libs
This package contains the libraries required by %{name} binaries.

%description -l ru -n %{name}-libs
Этот пакет содержит библиотеки, необходимые для работы бинарников %{name}.

%package        docs
Summary:        Manual pages and documentation for %{name}
Summary(ru):    Man-страницы и документация для %{name}

%description -n %{name}-docs
Manual pages and additional documentation for %{name}.

%description -l ru -n %{name}-docs
Справочные страницы и дополнительная документация для %{name}.

%prep
%autosetup -p1

%build
%configure \
    --disable-static \
    --with-ipc=tcp \
    --libdir=%{_libdir}/lib%{name}

%make_build

%install
%make_install %{?_smp_mflags}

%if 0%{?with_check}
%check
%make_build check
%endif

%post -n %{name}-libs -p /sbin/ldconfig
%postun -n %{name}-libs -p /sbin/ldconfig

%files
%{_bindir}/%{name}
%{_bindir}/faked

%files libs
%dir %{_libdir}/lib%{name}
%{_libdir}/lib%{name}/*.so

%files docs
%doc %{_mandir}/*

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 1.37.1.2-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
