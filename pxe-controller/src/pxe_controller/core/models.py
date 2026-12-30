# Data structures (Workstation, BootEvent)
# region import reasons
#   'dataclass' generates template methods for classes that hold data
#   'field' allows for attaching dynamic values 
#   'datetime' and 'timezone' timestamps.
# endregion
from dataclasses import dataclass, field
from datetime import datetime, timezone

def _utc_now() -> datetime:
    """
    generates current date and time in UTC
    big-picture: gives each incoming network packet and workstation state change and accurate timestamp so UI and logs can track
                 boot speed and timeouts.
    """
    return datetime.now(timezone.utc)

@dataclass(frozen=True)
class BootEvent:
    """
    bundles raw parsed network packet info into single structure object
    big-picture: acts as standard message network envelope passed from network listeners(adapters/) -> queue(thread-safe) -> tkinter
    @dataclass(frozen=True): makes object read-only and ("immutable") once created
    """

    mac_address: str
    event_type: str             # DHCP(n) functions
    transaction_id: int         # 4-byte DHCP xid used to match clients request/response cycle
    details: str = ""           # Default empty string("") makes this field optional

    # region
    #   passing function name without () tells @dataclass to call _utc_now() from every time a new BootEvent is instantiated
    #   if _utc_now(), python will only run clock once when the app loads and assign a stale timestamp to each packet
    # endregion
    timestamp: datetime = field(default_factory= _utc_now)

@dataclass
class Workstation:
    """
    stores the current, live status of a single booting machine
    big-picture: lives within core/engine.py track where each client is in the PXE boot pipeline so your tkinter table 
    can display live updates.
    """
    mac_address: str
    assigned_ip: str = "0.0.0.0"
    boot_stage: str = "INITIALIZING"
    last_seen: datetime = field(default_factory=_utc_now)

    def update_stage(self, new_stage: str, ip_address: str | None = None) -> None:
        """
        updates the workstation's boot stage and optionally its assigned IP address
        big-picture: called by core/engine.py when a new BootEvent is received to update the workstation's state    
        str | None: allows ip_address to be either a string or None
        -> None: indicates that this method does not return any value
        """
        self.boot_stage = new_stage
        self.last_seen = _utc_now()

        # prevents wiping of existing IP address if none is assigned
        if ip_address:
            self.assigned_ip = ip_address
