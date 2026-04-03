%define		pkgname	pcre
Summary:	PCRE wrapping library that offers type-safe preg_* replacements
Name:		php-composer-%{pkgname}
Version:	3.3.2
Release:	1
License:	MIT
Group:		Development/Libraries
Source0:	https://github.com/composer/pcre/archive/%{version}/%{pkgname}-%{version}.tar.gz
# Source0-md5:	413f0ddadd7d820d2e097e0d8bcf114d
URL:		https://github.com/composer/pcre
Requires:	php(core) >= 7.4
Requires:	php(pcre)
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
PCRE wrapping library that offers type-safe preg_* replacements.

Originally written as part of composer/composer, now extracted and
made available as a stand-alone library.

%prep
%setup -q -n %{pkgname}-%{version}

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{php_data_dir}/Composer/Pcre
cp -a src/* $RPM_BUILD_ROOT%{php_data_dir}/Composer/Pcre

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc *.md LICENSE
# NOTE: dir shared with composer
%dir %{php_data_dir}/Composer
%{php_data_dir}/Composer/Pcre
