import pytest
from dataclasses import FrozenInstanceError
from pxe_controller.core.models import BootEvent, Workstation

def test_boot_event_is_immutable() -> None:
    """
    Verifies BootEvent cannot be modified after its creation
    big-picture: Guarantees data integrity as events travel between ground network threads and tkinter ui
    FrozenInstanceError: tells pytest this test passes only if attempting to overwrite `event.event_type` trigger a FrozenInstanceError crash

    """

    event = BootEvent(
        mac_address = "dc:a6:32:01:02:03",
        event_type = "DHCPDISCOVER",
        transaction_id = 0x12345678,
    )

    with pytest.raises(FrozenInstanceError):
        event.event_type = "TAMPERED" 

def test_workstation_stage_progression() -> None:
    """
    Simulates a raspberry pi moving from initial discovery to receiving an IP
    big-picture: confirms state tracking logic works before we connect to real DHCP packets or the UI table
    """

    pi = Workstation(mac_address = "dc:a6:32:01:02:03")
    # Assertion: condition checker, if condition is true, code runs as normal. Else AssertionError
    assert pi.boot_stage == "INITIALIZING"
    assert pi.assigned_ip == "0.0.0.0"

    # Simulate transitioning to OFFERED with a newly assigned IP
    pi.update_stage("IP_OFFERED", ip_address="192.168.50.10")
    assert pi.boot_stage == "IP_OFFERED"
    assert pi.assigned_ip == "192.168.50.10"

    # Simulate a subsequent TFTP step where no new IP is passed (ensures old IP stays intact)
    pi.update_stage("BOOTFILE_REQUESTED")
    assert pi.boot_stage == "BOOTFILE_REQUESTED"
    assert pi.assigned_ip == "192.168.50.10"



