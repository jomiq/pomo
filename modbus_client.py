from dataclasses import dataclass
from pymodbus import ModbusException
from pymodbus.client import ModbusTcpClient

IP = "192.168.1.113"
ID = 200
client = ModbusTcpClient(IP)

def read_u32(adds: list[int]) -> list:
    client.connect()
    rr = [
        client.read_holding_registers(a, count=2, device_id=ID)
        for a
        in adds
    ]
    res = [ client.convert_from_registers(r.registers, client.DATATYPE.INT32, "big")
            for r
            in rr 
            ] 
    client.close()
    return res

@dataclass
class Reg:
    name: str
    add: int