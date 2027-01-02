import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_webmin_installed(host):
    webmin = host.package('webmin')

    assert webmin.is_installed


def test_webmin_service(host):
    webmin = host.service('webmin')

    assert webmin.is_enabled


def test_webmin_layout(host):
    assert host.file('/etc/webmin/miniserv.conf').is_file
    # deb installs under /usr/share/webmin, EL (FHS) under /usr/libexec/webmin
    el_family = host.system_info.distribution.lower() in (
        'redhat', 'centos', 'rocky', 'almalinux', 'fedora', 'rhel')
    prefix = '/usr/libexec/webmin' if el_family else '/usr/share/webmin'
    assert host.file(prefix + '/version').is_file
