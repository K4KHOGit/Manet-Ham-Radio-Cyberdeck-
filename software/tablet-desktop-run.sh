#!/bin/sh
# Tablet desktop: separate 1280x800 labwc session, viewed in a browser through noVNC.
d="$HOME/.config/tablet-desktop"
unset WAYLAND_DISPLAY DISPLAY
websockify --web /usr/share/novnc --cert "$d/cert.pem" --key "$d/key.pem" --ssl-only \
  --web-auth --auth-plugin websockify.auth_plugins.BasicHTTPAuth \
  --auth-source "dragon:$(cat "$d/password")" 0.0.0.0:6080 127.0.0.1:5901 &
export WLR_BACKENDS=headless WLR_LIBINPUT_NO_DEVICES=1
exec dbus-run-session labwc -C "$d/labwc"
