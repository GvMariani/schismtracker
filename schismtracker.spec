Summary:	Music editor, Impulse Tracker clone
Name:	schismtracker
Version:	20261217
Release:	1
License:	GPL-2.0-or-later
Group:	Sound
Url:	https://schismtracker.org
Source0:	https://github.com/schismtracker/schismtracker/releases/download/%{version}/%{name}-%{version}.source.tar.gz
BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	desktop-file-utils
BuildRequires:	libtool-base
BuildRequires:	make
BuildRequires:	perl-open
BuildRequires:	slibtool
BuildRequires:	pkgconfig(alsa)
BuildRequires:	pkgconfig(bzip2)
BuildRequires:	pkgconfig(jack)
BuildRequires:	pkgconfig(flac)
BuildRequires:	pkgconfig(libavcodec)
BuildRequires:	pkgconfig(libavformat)
BuildRequires:	pkgconfig(libavutil)
BuildRequires:	pkgconfig(liblzma)
BuildRequires:	pkgconfig(libutf8proc)
BuildRequires:	pkgconfig(libzstd)
BuildRequires:	pkgconfig(sdl)
BuildRequires:	pkgconfig(sdl2)
BuildRequires:	pkgconfig(sdl3)
BuildRequires:	pkgconfig(x11)
BuildRequires:	pkgconfig(xext)
BuildRequires:	pkgconfig(xfixes)
BuildRequires:	pkgconfig(xv)
BuildRequires:	pkgconfig(zlib)

%description
Schism Tracker is a free re-implementation of Impulse Tracker, a program used
to create high quality music without the requirements of specialized,
expensive equipment, and with a unique "finger feel" that is difficult to
replicate in-part. The player is based on a highly modified version of the
Modplug engine, with a number of bug-fixes and changes to improve IT playback.

%files
%license COPYING
%doc AUTHORS README.md docs/configuration.md
%{_bindir}/%{name}
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/*x*/apps/%{name}.png
%{_datadir}/icons/hicolor/scalable/apps/%{name}.svg
%{_datadir}/pixmaps/%{name}.png
%{_mandir}/man1/%{name}.1*

#-----------------------------------------------------------------------------

%prep
%autosetup -p1 -n %{name}-%{version}

# Fix FSF address
sed -i 's/59 Temple Place, Suite 330, Boston, MA  02111-1307  USA/31 Milk Street, # 960789, Boston, MA 02196, USA/g' COPYING


%build
autoreconf -vfi
%configure --with-sdl3 \
					--with-sdl12 \
					--with-sdl2 \
					--with-x

%make_build


%install
%make_install

# Rename provided icon...
mv %{buildroot}%{_datadir}/pixmaps/schism-icon-128.png %{buildroot}%{_datadir}/pixmaps/%{name}.png
# ... and install more sizes
for size in 16 22 24 32 36 48 64 72 96 128 192; do
    install -D -m 0644 icons/schism-icon-$size.png %{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/apps/%{name}.png
done
install -D -m 0644 icons/schism-icon.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/%{name}.svg

# Fix provided .desktop file
mv %{buildroot}%{_datadir}/applications/schism.desktop %{buildroot}%{_datadir}/applications/%{name}.desktop
desktop-file-edit --set-icon="%{name}" \
								--remove-key=Version \
								%{buildroot}%{_datadir}/applications/%{name}.desktop

