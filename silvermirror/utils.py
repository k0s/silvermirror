#!/usr/bin/env python

import netifaces
import os

def home():
    # XXX needed? better way of doing?
    return os.environ['HOME']

def ip_addresses():
    """dictionary of ip4 addresses for the machine"""
    return dict([(i, netifaces.ifaddresses(i)[2][0]['addr'])
                 for i in netifaces.interfaces()
                 if netifaces.ifaddresses(i).get(2)
                 ])

if __name__ == '__main__':
    for name, value in sorted(ip_addresses().items()):
        print '%s : %s' % (name, value)
