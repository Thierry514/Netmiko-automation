from netmiko import ConnectHandler

vyos = {
    "device_type" : "vyos",
    "host" : "192.168.122.196",
    "port" : 22,
    "username" : "vyos",
    "password" : "cinderella"
}


commands = [
    "set interface ethernet eth1 description WAN-NAT",
    "set interface ethernet eth5 description LAN-WAN",
    "set system host-name VYOS-1"
]
with ConnectHandler(**vyos) as net_connect : 
    output = net_connect.send_config_set(commands)
    net_connect.commit()
    print(output)   