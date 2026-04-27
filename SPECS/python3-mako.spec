Name:           python3-mako
Version:        1.3.10
Release:        1%{?dist}
Summary:        Python templating language for generating text and HTML
Summary(ru):    Шаблонный язык для Python для генерации текстов и HTML

License:        MIT
URL:            https://github.com/sqlalchemy/mako/
Source0:        mako-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-setuptools

Requires:       python3

%description
Mako is a templating language for Python that provides a fast and powerful way
to generate text output, including HTML. It supports template inheritance,
includes, and embedding Python code in templates.

%description -l ru
Mako — шаблонизатор для Python, обеспечивающий быстрый и удобный способ
генерации текстов, включая HTML. Поддерживает наследование шаблонов, включение
файлов и встраивание Python-кода в шаблоны.

%prep
%autosetup -n mako-rel_1_3_10

%build
%py3_build

%install
%py3_install
mv %{buildroot}%{_bindir}/mako-render %{buildroot}%{_bindir}/mako-render3

%files
%{python3_sitelib}
%{_bindir}/mako-render3

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 1.3.10-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
