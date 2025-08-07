#Script to assign IP addresses to multiple routers and check if the interfaces are up or down and save it to a file:

import threading, os, time, sys, socket
import random

from multiprocessing import Queue
from operator import itemgetter
from getpass import getpass
from netmiko import ConnectHandler

start = time.time()
routers = ['192.168.10.12', '192.168.10.13']

def ssh_session(router, output):
    hostname = router
    router = {'device_type': 'cisco_ios', 'ip': router, 'username': 'aron', 'password': 'aron1234', 'secret': 'cisco'}
    ssh_session = ConnectHandler(**router)

    output = ssh_session.send_command('show ip int brief', use_textfsm=True)
    outputDown = ssh_session.send_command('show ip int brief | include down', use_textfsm=True)
    print("Interfaces which are down : \n ", outputDown)

    int_rand = set()
    while len(int_rand) < 2:
        int_rand.add(random.randint(0, len(outputDown) - 1))

    j = 0
    for i in int_rand:
        name = outputDown[i]['intf']
        print("i = ", i)
        print("name = ", name)
        IPLIST = ['ip address 192.168.100.1 255.255.255.0', 'ip address 192.168.200.1 255.255.255.0',
                  'ip address 192.168.300.1 255.255.255.0', 'ip address 192.168.400.1 255.255.255.0']
        print("Making interface " + name + " up:")
        commands = ['int ' + name, IPLIST[j], 'no shutdown']
        print(commands)
        j = j+1
        ssh_session.enable()
        ssh_session.send_config_set(commands)

    print("Up interfaces:\n")
    output3 = ssh_session.send_command('show ip int brief | include up')
    print(output3)
    with open("interfaces.txt", 'a') as f:
        f.writelines(output3)
        f.write("\n")

    output1 = ssh_session.send_command('show ip route')
    for item in output1.split("\n"):
        if "IA" in item:
            print(item.strip())


if __name__ == "__main__":

    output_q = Queue()

    # Start thread for each switch in Switches list
    for router in routers:
        my_thread = threading.Thread(target=ssh_session, args=(router, output_q))
        my_thread.start()

    my_thread.join()

end = time.time()
total = int(end - start)
print("\n Elapsed Time: " + str(total) + " Sec\n")

sys.exit(1)