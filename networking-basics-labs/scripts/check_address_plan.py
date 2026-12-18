#!/usr/bin/env python3
"""Validate the original lab address plan; does not test live connectivity."""
import csv
import ipaddress
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "configs" / "address-plan.csv"
rows = list(csv.DictReader(path.open(encoding="utf-8", newline="")))
assert rows, "Empty address plan"
seen = set()
networks = {}
routers = {}
for row in rows:
    ip = ipaddress.IPv4Address(row["ipv4"])
    net = ipaddress.IPv4Network(f'{ip}/{row["prefix"]}', strict=False)
    assert ip not in (net.network_address, net.broadcast_address), f"Not a host IP: {ip}"
    assert ip not in seen, f"Duplicate IP: {ip}"
    seen.add(ip)
    seg = row["segment"]
    assert networks.setdefault(seg, net) == net, f"Mixed subnets in {seg}"
    if row["device"].startswith("R1-"):
        assert seg not in routers, f"Multiple router interfaces for {seg}"
        routers[seg] = ip

nets = list(networks.values())
for i, a in enumerate(nets):
    for b in nets[i + 1:]:
        assert not a.overlaps(b), f"Overlapping networks: {a}, {b}"

for row in rows:
    if row["gateway"]:
        assert ipaddress.IPv4Address(row["gateway"]) == routers[row["segment"]], f"Invalid gateway: {row['device']}"
    if row["dns"]:
        assert ipaddress.IPv4Address(row["dns"]) in seen, f"DNS not in plan: {row['device']}"

for seg, net in sorted(networks.items()):
    print(f"{seg}: {net} | gateway {routers[seg]}")
print(f"PASS: {len(rows)} unique hosts/interfaces, non-overlapping LANs and valid gateways/DNS.")
