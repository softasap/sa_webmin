sa-webmin
=========

[![Build Status](https://github.com/softasap/sa_webmin/workflows/CI/badge.svg?event=push)](https://github.com/softasap/sa_webmin/actions?query=workflow%3ACI)

Role installs and configures [Webmin](https://webmin.com/) — the web-based
Unix administration panel (Perl / miniserv web server) — from the official
Webmin stable repository, and patches the miniserv listener settings.

At the boilerplate migration (2026-12-31) the official repo serves
**Webmin 2.691** (current stable 2.x line). Legacy installs of this role
pulled 1.x from the obsolete `download.webmin.com/download/repository sarge
contrib` line signed with the old jcameron key; that repository setup was
retired upstream in favor of the `webmin-setup-repo.sh` flow, which this
role now mirrors in native tasks.

Supported platforms
-------------------

| Family | Platforms                     | Install path                                        |
|--------|-------------------------------|-----------------------------------------------------|
| Debian | Ubuntu 22.04/24.04, Debian 12/13 | apt repo `download.webmin.com/download/newkey/repository` (signed-by GPG keyring) |
| EL     | RHEL/Alma/Rocky 8/9           | yum repo `download.webmin.com/download/newkey/yum` (`gpgcheck=1`) |

**Alpine/musl is not supported.** Evidence-based drop (2026-12-31): there is
no `webmin` package in Alpine main/community repositories (checked against
the v3.19 APKINDEX), and the source-tarball path needs glibc-oriented Perl
modules (`Authen::PAM`, `IO::Pty`, …) that are not packaged for musl. The
role fails fast with an explicit message on unsupported families, mirroring
upstream's own guidance to use the deb/rpm packages where available.

Artifact integrity: repository installs are covered by the Webmin Developers
GPG key (`gpgcheck=1` / apt `signed-by`). If you download the artifacts
directly, verify the published SHA256 checksums (see `checksum.json` on the
[download page](https://webmin.com/download/)), e.g. for 2.691:
`webmin_2.691_all.deb` = `859dfd364f3d6e586a3052c404649a49d10cb5853849515d7607f1ca53908cd0`.

Example of usage:

Simple

```YAML

     - {
         role: "sa_webmin"
       }


```

Advanced

```YAML


     - {
         role: "sa_webmin",
         webmin_listen: 10000,
         webmin_port: 10000,
         webmin_use_ssl: 0,
         # override some custom params in /etc/webmin/miniserv.conf
         # that differs from params above
         webmin_miniserv_properties_extra:
              - {
                  regexp: "^ssl=.*$",
                  line: "ssl={{ webmin_use_ssl }}"
                }

```


Role variables
--------------

| Variable | Default | Meaning |
|----------|---------|---------|
| `webmin_listen` | `10000` | `listen=` in `/etc/webmin/miniserv.conf` |
| `webmin_port` | `10000` | `port=` in `/etc/webmin/miniserv.conf` |
| `webmin_use_ssl` | `0` | `ssl=` in `/etc/webmin/miniserv.conf`. **Production note:** `0` keeps the legacy-honest plain-HTTP default of this role; for internet-facing deployments enable SSL (`webmin_use_ssl: 1`) or front Webmin with a TLS-terminating reverse proxy. |
| `webmin_miniserv_properties` | listen/port/ssl map | lineinfile `{regexp, line[, insertafter]}` entries applied to `/etc/webmin/miniserv.conf` |
| `webmin_miniserv_properties_extra` | `[]` | additional `{regexp, line[, insertafter]}` entries for any other miniserv property |

Config changes notify the `restart webmin` handler, so miniserv restarts
only when something actually changed.

Usage with ansible galaxy workflow
----------------------------------

If you installed the `sa_webmin` role using the command


`
   ansible-galaxy install softasap.sa_webmin
`

the role will be available in the folder `library/softasap.sa_webmin`
Please adjust the path accordingly.

```YAML

     - {
         role: "softasap.sa_webmin"
       }

```


Testing (molecule)
------------------

The role ships molecule scenarios (Poetry-managed env — see `pyproject.toml`):

* `make molecule-libvirt` — full cycle on libvirt platforms
  (ubuntu2404, debian13, rocky9). The verifier executes the panel end-to-end
  (GOLD round-trip): asserts the installed 2.x version (`/usr/share/webmin/version`
  == package version), systemd unit running+enabled, serves the Webmin login
  page over HTTP on the configured port (`Login to Webmin` + password-field
  markers), restarts the service and re-observes the login page.
  A full authenticated Webmin session is intentionally beyond lab scope —
  the login-page marker + version + restart round-trip is the acceptance.
* `make molecule-docker` — CI suite on geerlingguy systemd images
  (ubuntu2404, ubuntu2604): package + version + login-page marker
  (no systemd-dependent asserts).

After a successful run Webmin is reachable at `http://<vm-ip>:10000/`
(role default `ssl=0`).

Copyright and license
---------------------

Code is dual licensed under the [BSD 3 clause] (https://opensource.org/licenses/BSD-3-Clause) and the [MIT License] (http://opensource.org/licenses/MIT). Choose the one that suits you best.

Reach us:

Subscribe for roles updates at [FB] (https://www.facebook.com/SoftAsap/)

Join gitter discussion channel at [Gitter](https://gitter.im/softasap)

Discover other roles at  http://www.softasap.com/roles/registry_generated.html

visit our blog at http://www.softasap.com/blog/archive.html
