# Binary packet decoding (DHCP options, TFTP requests). The role for this file is to act as
# an interpreter ingesting  raw binary data ind outputting clan structured BootEvent for 
# other subsystems to read

"""
Understanding DHCP Packets from this projects point of view
-----------------------------------------------------------
 When the RP4 connects ethernet -> PXE Boot, the RP4 broadcasts a raw DHCP packet (240 byte block).
 Three pieces of data live at fixes byte positions within the block:
  
  Byte 4 - 8 (4 bytes): Trasaction ID (xid) - randomized 4-byte number the Pi picks so it knows
                        which server replies belong to its boot attempt
  Byte 28 - 34 (6 bytes) : Client MAC Address (chaddr) - Pi's hardware (00:xx:00:xx:00:xx)
  Byte 236+ : DHCP Options : A list of [Options code, Length, Value...] tags. 
                            Option 53 tells you the message type (1 = DHCPDISCOVER, 3 = DHCPREQUEST)
"""

import struct
from pxe_controller.core.models import BootEvent

# Maps standard Option 53 codes to human readable event names
# Why: Translates raw protocol numbers into clear labels for UI and logs

#WHY DOES THIS DICTIONARY KEY:VALUE PAIR LOOK LIKE THAT??????
DHCP_MESSAGE_TYPES: dict[int, str] = {
    1: "DHCPDISCOVER",
    2: "DHCPOFFER",
    3: "DHCPREQUEST",
    4: "DHCPPACK",
}
# meaning of arrow pointing to class??? Expected output?
def parse_dhcp_packet(raw_bytes: bytes) -> BootEvent:
    """
    Extracts transaction ID, MAC address, and DHCP message type from raw UDP bytes and returns an immutable BootEvent
    """
    # Ensure the packets meets the minimum BOOTP/DHCP header size (236 bytes + 4-byte magic cookie) <----what is a magic cookie??
    if len(raw_bytes) < 240:
        raise ValueError(f"Packet too short ({len(raw_bytes)} bytes) to be valid DHCP")

    # Unpack the 4-byte Transaction ID starting at byte index 4
    # '>I' = Big-Endian (network byte order) Unsigned 4-byte integer
    (transaction_id,) = struct.unpack(">I", raw_bytes[4:8])   # how to read this and why does this struct need to have the unpack function identified?

    # Extract the 6-byte hardware MAC address at bytes 28...34 and format as 'xx:00:xx:00:xx:00'
    mac_bytes = raw_bytes[28:34]
    mac_address = ":".join(f"{:02x}" for b in mac_bytes)

    