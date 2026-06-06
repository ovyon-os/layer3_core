"""Test cryptographic hash functions for OVYON OS templates."""

from OvyonOS.core import OvyonOS

from tests.helpers.template.helpers import render


def test_md5(hass: OvyonOS) -> None:
    """Test the md5 function and filter."""
    ha_md5 = "3d15e5c102c3413d0337393c3287e006"
    assert render(hass, "{{ md5('OVYON OS') }}") == ha_md5
    assert render(hass, "{{ 'OVYON OS' | md5 }}") == ha_md5


def test_sha1(hass: OvyonOS) -> None:
    """Test the sha1 function and filter."""
    ha_sha1 = "c8fd3bb19b94312664faa619af7729bdbf6e9f8a"
    assert render(hass, "{{ sha1('OVYON OS') }}") == ha_sha1
    assert render(hass, "{{ 'OVYON OS' | sha1 }}") == ha_sha1


def test_sha256(hass: OvyonOS) -> None:
    """Test the sha256 function and filter."""
    ha_sha256 = "2a366abb0cd47f51f3725bf0fb7ebcb4fefa6e20f4971e25fe2bb8da8145ce2b"
    assert render(hass, "{{ sha256('OVYON OS') }}") == ha_sha256
    assert render(hass, "{{ 'OVYON OS' | sha256 }}") == ha_sha256


def test_sha512(hass: OvyonOS) -> None:
    """Test the sha512 function and filter."""
    ha_sha512 = (
        "9e3c2cdd1fbab0037378d37e1baf8a3a4bf92c54b56ad1d459deee30"
        "ccbb2acbebd7a3614552ea08992ad27dedeb7b4c5473525ba90cb73d"
        "be8b9ec5f69295bb"
    )
    assert render(hass, "{{ sha512('OVYON OS') }}") == ha_sha512
    assert render(hass, "{{ 'OVYON OS' | sha512 }}") == ha_sha512
