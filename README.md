*This activity has been created as part of the 42 curriculum by senandri.*

# Born2beRoot

## Description

Born2beRoot is a system administration project from the 42 curriculum.

The goal of the project is to configure a secure Linux server inside a virtual machine and learn the fundamentals of system administration, virtualization, storage, user management, security, networking and automation.

For this project, I chose:

- Debian 13
- VirtualBox
- LUKS encryption
- LVM
- AppArmor
- UFW
- OpenSSH
- sudo
- cron
- Bash

The virtual machine does not use a graphical interface.

The server is configured with:

- Encrypted storage
- Logical volumes
- A strong password policy
- Restricted sudo configuration
- Sudo logging
- AppArmor
- UFW firewall
- SSH on port 4242
- Root SSH login disabled
- A monitoring script executed automatically

---

## Instructions

### Virtual machine

The project runs inside a VirtualBox virtual machine using Debian 13.

The virtual machine itself must not be stored inside the Git repository.

At startup, the encrypted storage has to be unlocked using the LUKS passphrase.

After the system has booted, a regular user account can be used to log in.

### SSH

The SSH service runs on port:

```text
4242
```

Root login through SSH is disabled.

Example:

```bash
ssh -p 4242 <user>@<host>
```

When using VirtualBox NAT with port forwarding from the host:

```bash
ssh -p 4242 <user>@127.0.0.1
```

### Firewall

UFW is enabled at startup.

The only port opened for the project is:

```text
4242
```

The firewall configuration can be checked with:

```bash
sudo ufw status numbered
```

### Monitoring

The monitoring script is located at:

```text
/usr/local/bin/monitoring.sh
```

It displays:

- Operating system architecture and kernel version
- Number of physical CPUs
- Number of virtual CPUs
- RAM usage
- Disk usage
- CPU usage
- Date and time of the last boot
- LVM status
- Number of active TCP connections
- Number of logged-in users
- IPv4 address
- MAC address
- Number of commands executed with sudo

The script is executed:

- At system startup
- Every 10 minutes

using cron.

The root crontab contains:

```text
@reboot /usr/local/bin/monitoring.sh
*/10 * * * * /usr/local/bin/monitoring.sh
```

---

## Project description

### Operating system choice

I chose Debian because it is stable, lightweight and widely used for servers.

Debian also has extensive documentation and a large package ecosystem. It is well suited for learning Linux system administration.

For this project, I installed a minimal Debian system without a graphical environment in order to avoid unnecessary services and resource usage.

### Partitioning and storage

The virtual disk uses LUKS encryption and LVM.

LUKS is used to protect the data stored on the virtual disk.

LVM, which stands for Logical Volume Manager, provides a flexible way to manage disk storage.

The general LVM structure is:

```text
Physical Volume
      |
Volume Group
      |
Logical Volumes
```

My configuration contains logical volumes for:

- `/`
- `/home`
- `/var`
- `/tmp`
- swap

The `/boot` partition remains separate so the system can start before the encrypted storage is unlocked.

Using different logical volumes separates important areas of the filesystem and provides better control over storage.

### User management

The system contains a regular user with my 42 login.

This user belongs to the following required groups:

- `sudo`
- `user42`

Administrative commands are executed using `sudo` instead of working permanently as root.

This makes privileged actions easier to control and audit.

### Password policy

A strong password policy is configured.

The policy includes:

- Password expiration every 30 days
- Minimum of 2 days between password changes
- Warning 7 days before expiration
- Minimum password length
- Uppercase character requirement
- Lowercase character requirement
- Numeric character requirement
- Restrictions on repeated characters
- Username restriction
- Password difference requirements

The policy is configured using files such as:

```text
/etc/login.defs
/etc/security/pwquality.conf
/etc/pam.d/common-password
```

### Sudo configuration

Sudo is configured with additional security rules.

The configuration includes:

- Maximum of 3 authentication attempts
- A custom error message
- Logging of sudo activity
- Input and output logging
- TTY requirement
- Restricted secure path

The project-specific sudo configuration is stored inside:

```text
/etc/sudoers.d/
```

The logs are stored inside:

```text
/var/log/sudo/
```

### AppArmor

AppArmor is enabled at startup.

It is a Mandatory Access Control system that restricts what applications are allowed to access according to security profiles.

Its status can be checked with:

```bash
sudo aa-status
```

### UFW

UFW stands for Uncomplicated Firewall.

It controls incoming and outgoing network traffic using firewall rules.

For this project, only port 4242 is allowed for SSH.

### SSH

OpenSSH is installed and enabled.

The SSH server listens on port 4242 instead of the default port 22.

Direct SSH access using the root account is disabled.

The configuration is located in:

```text
/etc/ssh/sshd_config
```

### Monitoring and automation

The monitoring script is written in Bash.

It collects information using standard Linux commands such as:

- `uname`
- `grep`
- `awk`
- `free`
- `df`
- `top`
- `who`
- `lsblk`
- `ss`
- `hostname`
- `ip`
- `journalctl`

The resulting information is broadcast to connected terminals using `wall`.

Cron is used to automate its execution.

---

## Debian vs Rocky Linux

### Debian

Advantages:

- Stable
- Large community
- Extensive documentation
- Simple package management
- Lightweight
- Good choice for learning Linux administration

Debian uses tools such as:

- APT
- dpkg
- AppArmor
- UFW

Disadvantages:

- Packages can sometimes be older than on faster-moving distributions
- Administration tools differ from the Red Hat ecosystem

### Rocky Linux

Rocky Linux is a distribution designed to be compatible with the Red Hat Enterprise Linux ecosystem.

Advantages:

- Strong enterprise focus
- Compatibility with Red Hat technologies
- Common administration practices in enterprise environments

It commonly uses:

- DNF
- RPM
- SELinux
- firewalld

Disadvantages:

- Can be more complex for beginners
- Different tooling and security configuration compared with Debian

For this project, I chose Debian because it was more appropriate for learning the fundamentals of Linux administration.

---

## AppArmor vs SELinux

AppArmor and SELinux are both Mandatory Access Control systems.

Their purpose is to restrict what processes are allowed to do even when normal Unix permissions would otherwise allow access.

### AppArmor

AppArmor mainly uses profiles associated with applications and paths.

Advantages:

- Relatively simple configuration
- Easier to understand for beginners
- Good integration with Debian

### SELinux

SELinux uses security labels and policies.

Advantages:

- Very granular access control
- Powerful security model
- Widely used in Red Hat-based systems

SELinux is generally more complex, while AppArmor is often easier to configure.

Since this project uses Debian, I use AppArmor.

---

## UFW vs firewalld

Both UFW and firewalld are tools used to manage firewall rules.

### UFW

UFW stands for Uncomplicated Firewall.

Advantages:

- Simple syntax
- Easy to configure
- Well suited for Debian-based systems

Example:

```bash
sudo ufw allow 4242
```

### firewalld

firewalld is commonly used on Red Hat-based distributions.

It supports concepts such as:

- Zones
- Services
- Dynamic rule changes

For this Debian installation, UFW was chosen because it provides a simple interface that satisfies the networking requirements of the project.

---

## VirtualBox vs UTM

### VirtualBox

VirtualBox is virtualization software used to create and run virtual machines.

It provides:

- Virtual CPUs
- Virtual RAM
- Virtual disks
- Virtual network interfaces
- NAT networking
- Port forwarding
- Virtual machine configuration

Advantages:

- Mature software
- Widely used
- Works well on x86 systems
- Suitable for the computers used at 42

### UTM

UTM is a virtualization and emulation application commonly used on macOS, especially on Apple Silicon systems.

Advantages:

- Good macOS integration
- Supports ARM virtualization
- Can also emulate other architectures

For this project, I chose VirtualBox because the project was developed on the x86_64 computers available at 42.

---

## Resources

Resources used during the project include:

- Debian documentation
- Debian manual pages
- VirtualBox documentation
- OpenSSH documentation
- UFW documentation
- AppArmor documentation
- GNU Bash documentation
- Linux manual pages

Useful commands and manual pages include:

```bash
man sudo
man ssh
man sshd_config
man ufw
man passwd
man chage
man cron
man crontab
man lsblk
man lvm
```

### AI usage

AI was used as a learning and support tool during this project.

It was used to:

- Explain Linux and system administration concepts
- Explain commands and command-line options
- Understand virtualization
- Understand LUKS and LVM
- Understand users and groups
- Understand password policies
- Understand sudo configuration
- Understand AppArmor
- Understand UFW and firewall concepts
- Understand SSH and port forwarding
- Help structure and write this README

The commands and configurations used in the project were tested directly inside the virtual machine and on the host system.
