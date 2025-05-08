#!/usr/bin/env python3
# Runs Genie learn (ospf, bgp, interface, routing) pre/post change and outputs exact operational diff
import subprocess, sys
def learn_snapshot(testbed: str, out_dir: str):
    subprocess.run(['genie', 'learn', 'ospf', 'bgp', 'interface', '--testbed-file', testbed, '--output', out_dir], check=True)
