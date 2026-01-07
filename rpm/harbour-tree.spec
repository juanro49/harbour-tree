Name: tree

Summary: File listing as a tree
Version: 2.2.1
Release: 1
License: GPL-2.0+
Group: Productivity/File utilities
Url: https://github.com/Old-Man-Programmer/tree
Source0: %url/archive/ref/tags/%version.tar.gz

BuildRequires: gcc
BuildRequires: make

%description
Tree is a recursive directory listing command that produces a depth
indented listing of files, which is colorized ala dircolors if the
LS_COLORS environment variable is set and output is to tty.


%prep
%autosetup -p1 -n %{name}-%{version}/upstream

%build
touch .git
%make_build


%install
rm -rf %{buildroot}
make PREFIX=%{buildroot}/usr MANDIR=%{buildroot}/usr/share/man install

%files
%_bindir/%name
%_mandir/man1/%name.1.gz
