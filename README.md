Automated IP assignment to Cisco Routers
This Python script automates the process of assigning IP addresses to interfaces on multiple Cisco routers and verifying their status. It leverages the netmiko library for SSH connectivity and multiprocessing for parallel execution, making it efficient for managing a large number of network devices.

⚙️ Features
Parallel Execution: The script uses threading to connect to and configure multiple routers concurrently, significantly reducing the total execution time.

Interface Status Check: It first checks for interfaces that are in a "down" state.

Random IP Assignment: The script randomly selects two "down" interfaces and assigns a pre-defined IP address and subnet mask to each, bringing them into an "up" state.

Configuration Commands: It sends a series of configuration commands to the routers to set the interface, assign the IP address, and enable the interface with the no shutdown command.

Output Logging: The script captures the output of the show ip int brief command for the interfaces that are now "up" and appends this information to a file named interfaces.txt.

Route Verification: It also displays the OSPF Inter-Area routes by parsing the output of the show ip route command.

🛠️ Prerequisites
Python: Version 3.x installed.

netmiko: The library for simplifying SSH connections to network devices.

textfsm: Required for parsing the structured output of show ip int brief when use_textfsm=True is used.

Network Connectivity: The machine running the script must have network connectivity to the target routers.

Router Credentials: The script uses hardcoded credentials (username: aron, password: aron1234, secret: cisco). For production use, it is highly recommended to use a more secure method for handling credentials, such as environment variables or a secrets management system.

Router Configuration: The routers must have SSH enabled and be configured with the appropriate user credentials.