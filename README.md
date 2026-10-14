*This activity has been created as part of the 42 curriculum by senandri.*

# Net_Practice

## Description

Net_Practice is a networking exercise from the 42 curriculum designed to introduce the fundamentals of TCP/IP networking.

The objective is to configure simulated computer networks by assigning IP addresses, subnet masks, and routing information to establish communication between different devices.

The project consists of 10 levels of increasing difficulty, covering local networks, subnetting, switches, routers, default gateways, and routing tables.

## Instructions

### Running Net_Practice

1. Download the Net_Practice files from the 42 project page.
2. Extract the archive into a directory.
3. Open a terminal in that directory.
4. Run the following command:

```bash
./run.sh
```

If the script does not work, start a local web server manually:

```bash
python3 -m http.server 49242
```

Then open `http://localhost:49242` in your browser.

### Completing the Exercises

1. Enter your 42 login in the training interface.
2. Configure the network interfaces and routing tables.
3. Click **Check again** to verify your configuration.
4. Once all objectives are successful, click **Get my config** to export the configuration.
5. Repeat for all 10 levels.

### Submission

The Git repository must contain:

- 10 exported configuration files, one for each level.
- This `README.md` file.

All configuration files must be placed at the root of the repository.

During the peer evaluation, three random levels from levels 6 to 10 must be completed within a limited time. External tools are not permitted, except for a simple calculator.

## Resources

### Networking Concepts

The following concepts were studied during this project:

- **TCP/IP addressing:** IPv4 addresses and network communication.
- **Subnet masks and CIDR notation:** Network identification, subnet calculations, and usable address ranges.
- **Network and broadcast addresses:** Identifying reserved addresses within a subnet.
- **Switches:** Connecting devices within a local network.
- **Routers:** Forwarding packets between different networks.
- **Default gateways:** Forwarding traffic to destinations outside the local network.
- **Routing tables:** Determining how packets reach their destinations.
- **OSI model:** Understanding the different layers of network communication.

### References

- [RFC 791 — Internet Protocol](https://www.rfc-editor.org/rfc/rfc791)
- [RFC 1918 — Address Allocation for Private Internets](https://www.rfc-editor.org/rfc/rfc1918)
- [Cloudflare — What is a subnet?](https://www.cloudflare.com/learning/network-layer/what-is-a-subnet/)
- Net_Practice official subject and training interface.

### AI Usage

ChatGPT was used as a learning assistant throughout the project.

It helped explain networking fundamentals, including IPv4 addressing, subnet masks, CIDR notation, switches, routers, and routing tables.

AI was also used to discuss network configurations, analyze simulation errors, and understand routing issues encountered during the exercises.

## Peer-to-Peer Learning

Peer-to-peer learning is a fundamental part of the 42 educational approach. Throughout Net_Practice, discussing networking concepts with other students, sharing different approaches, and explaining solutions helped reinforce my understanding of TCP/IP addressing, subnetting, and routing. This collaborative learning process encourages critical thinking, problem-solving, and the ability to communicate technical concepts clearly. Rather than simply finding the correct configuration, the goal is to understand the reasoning behind each solution and develop the autonomy needed to solve similar problems independently.
