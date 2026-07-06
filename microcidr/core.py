import ipaddress

def show(cidr):

    print()
    print("MicroCIDR")
    print("=" * 40)

    net = ipaddress.ip_network(cidr, strict=False)

    print("Input        :", cidr)
    print("Network      :", net.network_address)
    print("Prefix       :", "/" + str(net.prefixlen))
    print("Netmask      :", net.netmask)
    print("Wildcard     :", net.hostmask)
    print("Broadcast    :", net.broadcast_address)
    print("Total IPs    :", net.num_addresses)

    hosts = list(net.hosts())

    if hosts:
        print("Usable Hosts :", len(hosts))
        print("First Usable :", hosts[0])
        print("Last Usable  :", hosts[-1])
    else:
        print("Usable Hosts : 0")
