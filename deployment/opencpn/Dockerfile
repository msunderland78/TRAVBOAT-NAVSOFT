# This local base tag must match the verified image ID in README.md before build.
ARG DESKTOP_BASE_IMAGE=travboat/navigation-desktop:probe-00f21adf8c09dc7871102253633dd2ebb3dd1ce6
FROM ${DESKTOP_BASE_IMAGE}
USER root
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    ca-certificates=20261130ubuntu0.26.04.1 && rm -rf /var/lib/apt/lists/*
COPY deployment/opencpn/opencpn-archive.asc /usr/share/keyrings/opencpn-archive.asc
COPY deployment/opencpn/opencpn.sources /etc/apt/sources.list.d/opencpn.sources
COPY deployment/opencpn/apt-preferences /etc/apt/preferences.d/opencpn
COPY deployment/opencpn/package-selection.json deployment/opencpn/check-packages.py /tmp/package-check/
RUN apt-get update && mkdir /tmp/opencpn-packages && cd /tmp/opencpn-packages \
    && apt-get download 'opencpn=1:5.14.2+dfsg-1~bpo26.04~1~ppa1' 'opencpn-data=1:5.14.2+dfsg-1~bpo26.04~1~ppa1' \
    && python3 /tmp/package-check/check-packages.py /tmp/package-check/package-selection.json /tmp/opencpn-packages \
    && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends ./*.deb \
    && dpkg-query -W -f='${Package}\t${Version}\t${Architecture}\n' > /usr/local/share/navigation/packages.tsv \
    && cp /tmp/package-check/package-selection.json /usr/local/share/navigation/ \
    && rm -rf /var/lib/apt/lists/* /tmp/opencpn-packages /tmp/package-check
COPY deployment/desktop/start-desktop.sh /usr/local/bin/start-desktop.sh
COPY deployment/opencpn/start-opencpn.sh deployment/opencpn/stop-navigation-app deployment/opencpn/opencpn-health.sh /usr/local/bin/
COPY deployment/opencpn/initialize-profile.py /usr/local/bin/initialize-opencpn-profile.py
COPY deployment/opencpn/opencpn-autostart.desktop /etc/xdg/autostart/opencpn.desktop
RUN chmod 755 /usr/local/bin/start-desktop.sh /usr/local/bin/start-opencpn.sh \
    /usr/local/bin/stop-navigation-app /usr/local/bin/opencpn-health.sh
USER 1000:1000
# Send TERM to the supervisor first so it can request an application save/exit.
ENTRYPOINT ["/usr/bin/tini", "--", "/usr/local/bin/start-desktop.sh"]
