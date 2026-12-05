FROM ubuntu:26.04@sha256:a8417def3fc37c2d8cf513fe69ef871d415a45a27847779fae461c5047710edd AS common
ENV LANG=C.UTF-8 HOME=/home/ubuntu
# Signed Ubuntu metadata remains mandatory. Direct dependencies are pinned;
# the complete resolved package manifest and copyright files stay in each image.
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    python3=3.14.3-0ubuntu2 tini=0.19.0-6 \
    && rm -rf /var/lib/apt/lists/*

FROM common AS desktop
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    tigervnc-standalone-server=1.15.0+dfsg-2build1 \
    tigervnc-tools=1.15.0+dfsg-2build1 \
    xfce4-session=4.20.4-1 xfwm4=4.20.0-1build1 xfce4-panel=4.20.7-1 \
    xfdesktop4=4.20.1-1ubuntu2 xfce4-settings=4.20.1-1ubuntu2 thunar=4.20.7-1 \
    dbus-x11=1.16.2-2ubuntu4 xterm=407-1ubuntu1 mousepad=0.7.0-1 \
    x11-utils=7.7+7build1 xauth=1:1.1.2-1.1build1 \
    fonts-dejavu-core=2.37-8build1 mesa-utils=9.0.0-2build1 \
    && mkdir -p /usr/local/share/navigation \
    && dpkg-query -W -f='${Package}\t${Version}\t${Architecture}\n' > /usr/local/share/navigation/packages.tsv \
    && rm -rf /var/lib/apt/lists/*
COPY start-desktop.sh desktop-health.sh /usr/local/bin/
RUN chmod 755 /usr/local/bin/start-desktop.sh /usr/local/bin/desktop-health.sh
USER 1000:1000
ENV DISPLAY=:1 XAUTHORITY=/tmp/navigation.Xauthority XDG_RUNTIME_DIR=/tmp/runtime-navigation
WORKDIR /home/ubuntu
ENTRYPOINT ["/usr/bin/tini", "-g", "--", "/usr/local/bin/start-desktop.sh"]

FROM common AS web
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    novnc=1:1.6.0-2 websockify=0.13.0+dfsg1-2ubuntu1 \
    && mkdir -p /usr/local/share/navigation \
    && dpkg-query -W -f='${Package}\t${Version}\t${Architecture}\n' > /usr/local/share/navigation/packages.tsv \
    && rm -rf /var/lib/apt/lists/*
COPY web-health.py /usr/local/bin/web-health.py
USER 1000:1000
ENTRYPOINT ["/usr/bin/tini", "-g", "--", "/usr/bin/websockify"]
CMD ["--ssl-only", "--cert=/run/secrets/web-cert", "--key=/run/secrets/web-key", "--web=/usr/share/novnc", "--unix-listen=/run/access/web.sock", "--unix-listen-mode=0600", "desktop-probe:5901"]
