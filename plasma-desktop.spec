%define plasmaver %(echo %{version} |cut -d. -f1-3)
%define stable %([ "$(echo %{version} |cut -d. -f2)" -ge 80 -o "$(echo %{version} |cut -d. -f3)" -ge 80 ] && echo -n un; echo -n stable)
#define git 20240222
%define gitbranch Plasma/6.0
%define gitbranchd %(echo %{gitbranch} |sed -e "s,/,-,g")

Name: plasma-desktop
Version: 6.8.4
Release: %{?git:0.%{git}.}1
%if 0%{?git:1}
Source0: https://invent.kde.org/plasma/plasma-desktop/-/archive/%{gitbranch}/plasma-desktop-%{gitbranchd}.tar.bz2#/plasma-desktop-%{git}.tar.bz2
%else
Source0: http://download.kde.org/%{stable}/plasma/%{plasmaver}/plasma-desktop-%{version}.tar.xz
%endif
# 6.8 dropped the X11 keyboard, mouse and touchpad backends. This puts them
# back beside the Wayland ones. X11 kdeds load only on the xcb platform.
Patch0: plasma-desktop-6.8.0-keep-x11.patch
Patch1: plasma-desktop-default-to-kicker.patch
Patch2: taskmanager-config.patch
Patch4: plasma-desktop-5.5.3-use-openmandriva-settings.patch
# X11 paths 6.8 removed: AccessX controls, pager moves, activity drag,
# magnifier options, desktop panel activation. Wayland paths stay.
Patch5: plasma-desktop-6.8.1-x11-gaps.patch
# X11 touchpad KCM never forwarded needsSaveChanged, so Apply did nothing.
Patch6: plasma-desktop-6.8.1-x11-touchpad-apply.patch
# kscreenlocker renamed pamTimeout to inPasswordDelay. The lock screen still
# listened for the old signal, so a failed login never retried the password.
Patch7: plasma-desktop-6.8.2-lockscreen-pamtimeout.patch
# X11 cursor images are device pixels. Apply the saved theme to running
# clients and scale it with the global factor. Wayland is unchanged.
Patch8: plasma-desktop-6.8.3-x11-cursor-scale.patch
Summary: KDE Frameworks 6 Plasma-desktop framework
URL: https://kde.org/
License: GPL
Group: Graphical desktop/KDE
BuildRequires: cmake(KF6DocTools)
BuildRequires: cmake(ECM)
BuildRequires: cmake(LibKWorkspace) >= 6.8
BuildRequires: cmake(LibTaskManager) >= 6.8
BuildRequires: cmake(KWinDBusInterface) = %{version}
BuildRequires: cmake(ScreenSaverDBusInterface) = %{version}
BuildRequires: cmake(KRunnerAppDBusInterface) = %{version}
BuildRequires: cmake(KSMServerDBusInterface) = %{version}
BuildRequires: cmake(KSysGuard) >= 6.8
BuildRequires: cmake(PlasmaActivitiesStats) >= 6.8
BuildRequires: cmake(KF6QQC2DesktopStyle)
BuildRequires: cmake(KF6Baloo)
BuildRequires: cmake(KF6ItemModels)
BuildRequires: cmake(PlasmaActivities) >= 6.8
BuildRequires: cmake(Plasma) >= 6.8
BuildRequires: cmake(PlasmaQuick) >= 6.8
BuildRequires: cmake(KF6KCMUtils)
BuildRequires: cmake(KF6NewStuff)
BuildRequires: cmake(KF6NotifyConfig)
BuildRequires: cmake(KF6Attica)
BuildRequires: cmake(KF6Wallet)
BuildRequires: cmake(KF6Runner)
BuildRequires: cmake(KF6People)
BuildRequires: cmake(KF6Declarative)
BuildRequires: cmake(KF6KDED)
BuildRequires: cmake(KF6DBusAddons)
BuildRequires: cmake(KF6GlobalAccel)
BuildRequires: cmake(KF6Notifications)
BuildRequires: cmake(KF6Kirigami2)
BuildRequires: cmake(KF6Sonnet)
BuildRequires: cmake(KF6Auth)
BuildRequires: cmake(Plasma5Support) >= 6.8
BuildRequires: cmake(PolkitQt6-1)
BuildRequires: cmake(KF6Svg)
BuildRequires: cmake(KF6XmlGui)
BuildRequires: cmake(KF6IconThemes)
BuildRequires: cmake(KF6GuiAddons)
BuildRequires: cmake(KF6I18n)
BuildRequires: cmake(KF6Package)
BuildRequires: pkgconfig(libaccounts-glib)
BuildRequires: pkgconfig(signon-oauth2plugin)
BuildRequires: cmake(SDL2)
BuildRequires: cmake(LibNotificationManager)
BuildRequires: cmake(Phonon4Qt6)
BuildRequires: cmake(PulseAudio)
BuildRequires: cmake(packagekitqt6)
BuildRequires: cmake(GLIB2)
BuildRequires: cmake(KF6UserFeedback)
BuildRequires: cmake(AccountsQt6)
BuildRequires: cmake(KAccounts6)
BuildRequires: pkgconfig(libcanberra)
BuildRequires: pkgconfig(fontconfig)
BuildRequires: pkgconfig(freetype2)
BuildRequires: pkgconfig(gl)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(libcanberra)
BuildRequires: pkgconfig(libpulse)
BuildRequires: pkgconfig(libusb)
BuildRequires: pkgconfig(phonon4qt6)
BuildRequires: pkgconfig(libwacom)
BuildRequires: cmake(Qt6)
BuildRequires: cmake(Qt6Sql)
BuildRequires: cmake(Qt6Concurrent)
BuildRequires: cmake(Qt6Core)
BuildRequires: cmake(Qt6DBus)
BuildRequires: cmake(Qt6Network)
BuildRequires: cmake(Qt6Qml)
# Qt Qml no longer pulls this in. Without it, rpm emits no qml() dependencies.
BuildRequires: rpm-provreq-qml
BuildRequires: cmake(Qt6Quick)
BuildRequires: cmake(Qt6QuickWidgets)
BuildRequires: cmake(Qt6Svg)
BuildRequires: cmake(Qt6Test)
BuildRequires: cmake(Qt6Widgets)
BuildRequires: cmake(Qt6Core5Compat)
BuildRequires: cmake(Qt6WaylandClient)
BuildRequires: cmake(Qt6ShaderTools)
BuildRequires: cmake(VulkanHeaders)
BuildRequires: pkgconfig(x11)
BuildRequires: pkgconfig(xcb)
BuildRequires: pkgconfig(xcb-keysyms)
BuildRequires: pkgconfig(xcb-image)
BuildRequires: pkgconfig(xcb-shm)
BuildRequires: pkgconfig(xkbfile)
BuildRequires: pkgconfig(xcb-xinput)
BuildRequires: pkgconfig(xcb-xkb)
BuildRequires: pkgconfig(xcb-atom)
BuildRequires: pkgconfig(xcb-record)
BuildRequires: pkgconfig(x11-xcb)
BuildRequires: pkgconfig(xft)
BuildRequires: pkgconfig(xkbfile)
BuildRequires: pkgconfig(xkbregistry)
BuildRequires: pkgconfig(xi)
BuildRequires: pkgconfig(xorg-evdev)
BuildRequires: pkgconfig(xorg-synaptics)
BuildRequires: pkgconfig(xorg-server)
BuildRequires: pkgconfig(xorg-libinput)
BuildRequires: pkgconfig(xcursor)
BuildRequires: pkgconfig(xfixes)
BuildRequires: pkgconfig(xkeyboard-config)
BuildRequires: pkgconfig(ibus-1.0)
BuildRequires: pkgconfig(scim)
BuildRequires: pkgconfig(udev)
BuildRequires: cmake(KPipeWire) >= 6.8
BuildRequires: cmake(WaylandProtocols)
BuildRequires: cmake(KF6Crash)
BuildRequires: cmake(KF6KIO)
BuildRequires: %mklibname -d KF6IconWidgets
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(wayland-server)
BuildRequires: pkgconfig(wayland-cursor)
BuildRequires: pkgconfig(wayland-egl)
BuildRequires: pkgconfig(wayland-protocols)
BuildRequires: cmake(PlasmaWaylandProtocols)
BuildRequires: boost-devel
BuildRequires: intltool
BuildRequires: xdg-user-dirs
# For DBus interface files
BuildRequires: plasma6-kwin-wayland
Recommends: (plasma6-kde-gtk-config if %{_lib}gtk3_0)
Requires: openmandriva-kde-translation
Requires: libplasma plasma-framework-common
# (tpg) needed for kcm_nightcolor
Requires: gpsd
Supplements: task-plasma6-minimal
BuildSystem: cmake
BuildOption: -DBUILD_QCH:BOOL=ON
BuildOption: -DKDE_INSTALL_USE_QT_SYS_PATHS:BOOL=ON
# Renamed 2025-05-02 after 6.0
%rename plasma6-desktop

%description
KDE Frameworks 6 Plasma-desktop framework.

%package -n sddm-theme-breeze
Summary: KDE Breeze theme for the SDDM display manager
Group: Graphical desktop/KDE
Requires: sddm
Requires: qml-org.kde.breeze.components >= 6.1.0
Requires: qml-org.kde.plasma.private.sessions >= 6.1.0
Requires: qml-org.kde.plasma.workspace >= 6.1.0
Requires: qml(org.kde.plasma.plasma5support)
# Renamed 2025-05-02 after 6.0
%rename plasma6-sddm-theme-breeze

%description -n sddm-theme-breeze
KDE Breeze theme for the SDDM display manager.

%install -a
# (tpg) use layout.js and kde-mimeapps.list from distro-plasma-config
rm -f %{buildroot}%{_datadir}/plasma/shells/org.kde.plasma.desktop/contents/layout.js \
	%{buildroot}%{_datadir}/applications/kde-mimeapps.list

desktop-file-install \
		--set-key="NoDisplay" --set-value="true" \
		--dir %{buildroot}%{_datadir}/applications %{buildroot}%{_datadir}/applications/org.kde.plasma.emojier.desktop

echo '%dir %{_datadir}/plasma/emoji' >>%{name}.lang
for i in %{buildroot}%{_datadir}/plasma/emoji/*.dict; do
	echo "%%lang($(basename $i .dict)) %{_datadir}/plasma/emoji/$(basename $i)" >>%{name}.lang
done

# sddm breeze theme background
sed -i -e "s#^background=.*#background=%{_datadir}/mdk/backgrounds/OpenMandriva-splash.png#" %{buildroot}%{_datadir}/sddm/themes/breeze/theme.conf
sed -i -e "s#^type=.*#type=image#" %{buildroot}%{_datadir}/sddm/themes/breeze/theme.conf

%files -f %{name}.lang
%{_datadir}/knsrcfiles/ksplash.knsrc
%{_bindir}/solid-action-desktop-gen
%{_bindir}/kaccess
%{_bindir}/kcm-touchpad-list-devices
%{_bindir}/knetattach
%{_bindir}/kapplymousetheme
%{_bindir}/plasma-emojier
%{_qtdir}/plugins/kf6/kded/*.so
%{_qtdir}/qml/org/kde/plasma/activityswitcher
%{_qtdir}/qml/org/kde/private/desktopcontainment
%{_libdir}/libkglobalaccelmodel.so.*
%{_qtdir}/plugins/plasma/applets/org.kde.panel.so
%{_qtdir}/plugins/plasma/applets/org.kde.plasma.kicker.so
%{_qtdir}/plugins/plasma/applets/org.kde.plasma.kickoff.so
%{_qtdir}/plugins/plasma/applets/org.kde.plasma.trash.so
%{_qtdir}/plugins/plasma/applets/org.kde.plasma.windowlist.so
%{_datadir}/metainfo/*.xml
%{_datadir}/applications/org.kde.knetattach.desktop
%{_datadir}/applications/org.kde.plasma.emojier.desktop
%{_datadir}/config.kcfg/*
%{_datadir}/dbus-1/interfaces/*.xml
%{_iconsdir}/hicolor/*/*/*.*[g-z]
%{_datadir}/kcmkeys
%{_datadir}/kcmsolidactions
%{_datadir}/kcmmouse
%{_datadir}/kglobalaccel/org.kde.plasma.emojier.desktop
%{_datadir}/knotifications6/*.notifyrc
%{_datadir}/plasma/layout-templates
%dir %{_datadir}/plasma/packages
%{_datadir}/plasma/packages/org.kde.paneltoolbox
%{_datadir}/plasma/plasmoids/org.kde.desktopcontainment
%{_datadir}/plasma/plasmoids/org.kde.plasma.folder
%{_datadir}/plasma/plasmoids/org.kde.plasma.icontasks
%{_datadir}/plasma/shells
%{_datadir}/solid/devices
%{_datadir}/plasma/plasmoids/org.kde.plasma.minimizeall
%{_bindir}/tastenbrett
%{_sysconfdir}/xdg/autostart/kaccess.desktop
%{_datadir}/qlogging-categories6/kcmkeys.categories
%{_datadir}/qlogging-categories6/kcm_touchscreen.categories
%{_qtdir}/plugins/kf6/krunner
%{_libdir}/libexec/kimpanel-ibus-panel
%{_libdir}/libexec/kimpanel-ibus-panel-launcher
%{_libdir}/libexec/kimpanel-scim-panel
%lang(sr) %{_datadir}/locale/sr/LC_SCRIPTS/kfontinst
%lang(sr@ijekavian) %{_datadir}/locale/sr@ijekavian/LC_SCRIPTS/kfontinst
%lang(sr@ijekavianlatin) %{_datadir}/locale/sr@ijekavianlatin/LC_SCRIPTS/kfontinst
%lang(sr@latin) %{_datadir}/locale/sr@latin/LC_SCRIPTS/kfontinst
%{_bindir}/krunner-plugininstaller
%{_datadir}/knsrcfiles/krunner.knsrc
%{_qtdir}/qml/org/kde/plasma/emoji
%{_datadir}/qlogging-categories6/kcm_kded.categories
%{_datadir}/qlogging-categories6/kcm_keyboard.categories
%{_datadir}/qlogging-categories6/kcm_mouse.categories
%{_qtdir}/plugins/plasma/kcminit/kcm_mouse_init.so
%{_qtdir}/plugins/plasma/kcminit/kcm_touchpad_init.so
%{_qtdir}/plugins/plasma/kcms/systemsettings/kcm_access.so
%{_qtdir}/plugins/plasma/kcms/systemsettings/kcm_baloofile.so
%{_qtdir}/plugins/plasma/kcms/systemsettings/kcm_kded.so
%{_qtdir}/plugins/plasma/kcms/systemsettings/kcm_keyboard.so
%{_qtdir}/plugins/plasma/kcms/systemsettings/kcm_keys.so
%{_qtdir}/plugins/plasma/kcms/systemsettings/kcm_landingpage.so
%{_qtdir}/plugins/plasma/kcms/systemsettings/kcm_mouse.so
%{_qtdir}/plugins/plasma/kcms/systemsettings/kcm_smserver.so
%{_qtdir}/plugins/plasma/kcms/systemsettings/kcm_splashscreen.so
%{_qtdir}/plugins/plasma/kcms/systemsettings/kcm_tablet.so
%{_qtdir}/plugins/plasma/kcms/systemsettings/kcm_touchpad.so
%{_qtdir}/plugins/plasma/kcms/systemsettings/kcm_touchscreen.so
%{_qtdir}/plugins/plasma/kcms/systemsettings/kcm_workspace.so
%{_qtdir}/plugins/plasma/kcms/systemsettings_qwidgets/kcm_device_automounter.so
%{_qtdir}/plugins/plasma/kcms/systemsettings_qwidgets/kcm_qtquicksettings.so
%{_qtdir}/plugins/plasma/kcms/systemsettings_qwidgets/kcm_solid_actions.so
%{_qtdir}/plugins/plasma/kcms/systemsettings_qwidgets/kcm_spellchecking.so
%{_qtdir}/plugins/plasma/kcms/systemsettings/kcm_gamecontroller.so
%{_qtdir}/plugins/plasma/kcms/systemsettings_qwidgets/kcm_clock.so
%{_qtdir}/plugins/plasma/applets/org.kde.plasma.keyboardlayout.so
%{_qtdir}/plugins/plasma/applets/org.kde.plasma.kimpanel.so
%{_qtdir}/plugins/plasma/applets/org.kde.plasma.pager.so
%{_qtdir}/plugins/plasma/applets/org.kde.plasma.showActivityManager.so
%{_qtdir}/plugins/plasma/applets/org.kde.plasma.showdesktop.so
%{_qtdir}/plugins/plasma/applets/org.kde.plasma.taskmanager.so
%{_qtdir}/plugins/plasma/applets/org.kde.plasma.dwellclicker.so
%{_datadir}/applications/kcm_clock.desktop
%{_datadir}/applications/kcm_gamecontroller.desktop
%{_datadir}/applications/kcm_access.desktop
%{_datadir}/applications/kcm_activities.desktop
%{_datadir}/applications/kcm_baloofile.desktop
%{_datadir}/applications/kcm_desktoppaths.desktop
%{_datadir}/applications/kcm_kded.desktop
%{_datadir}/applications/kcm_keyboard.desktop
%{_datadir}/applications/kcm_keys.desktop
%{_datadir}/applications/kcm_mouse.desktop
%{_datadir}/applications/kcm_plasmasearch.desktop
%{_datadir}/applications/kcm_qtquicksettings.desktop
%{_datadir}/applications/kcm_smserver.desktop
%{_datadir}/applications/kcm_solid_actions.desktop
%{_datadir}/applications/kcm_splashscreen.desktop
%{_datadir}/applications/kcm_tablet.desktop
%{_datadir}/applications/kcm_touchpad.desktop
%{_datadir}/applications/kcm_touchscreen.desktop
%{_datadir}/applications/kcm_workspace.desktop
%{_datadir}/applications/kcm_spellchecking.desktop
%{_datadir}/kconf_update/50-krunner-activate-typing.sh
%{_datadir}/kconf_update/50-krunner-activate-typing.upd
%{_datadir}/qlogging-categories6/kcm_access.categories
%{_datadir}/qlogging-categories6/kcm_gamecontroller.categories
%{_datadir}/qlogging-categories6/screenreader.categories
%{_datadir}/qlogging-categories6/kcm_tablet.categories
%{_datadir}/qlogging-categories6/kcm_touchpad.categories
%{_qtdir}/plugins/plasma/kcms/desktop/kcm_krunnersettings.so
%{_datadir}/applications/kcm_krunnersettings.desktop
%{_qtdir}/plugins/plasma/kcms/systemsettings/kcm_plasmasearch.so
%{_qtdir}/plugins/plasma/kcms/systemsettings_qwidgets/kcm_recentFiles.so
%{_datadir}/applications/kcm_landingpage.desktop
%{_datadir}/applications/kcm_recentFiles.desktop
%{_datadir}/plasma/plasmoids/org.kde.plasma.activitypager
%{_qtdir}/plugins/plasma/kcms/systemsettings/kcm_activities.so
%{_qtdir}/plugins/plasma/kcms/systemsettings/kcm_desktoppaths.so
%{_datadir}/applications/kaccess.desktop
%{_datadir}/kcm_recentFiles
%{_qtdir}/plugins/attica_kde.so
%dir %{_datadir}/accounts/providers
%dir %{_datadir}/accounts/providers/kde
%{_prefix}/lib/systemd/user/plasma-kaccess.service
%{_qtdir}/qml/org/kde/plasma/private/kcm_keyboard
%{_datadir}/accounts/providers/kde/opendesktop.provider
%{_datadir}/accounts/services/kde/opendesktop-rating.service
%{_datadir}/kglobalaccel/org.kde.touchpadshortcuts.desktop
%{_datadir}/kglobalaccel/org.kde.screenreader.desktop

%files -n sddm-theme-breeze
%{_datadir}/sddm/themes/breeze
