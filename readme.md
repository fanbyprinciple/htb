

 |  |              |      |    |             |               
 __ |   _` |   _|  | /     _|    \    -_)     _ \   _ \ \ \ /
_| _| \__,_| \__| _\_\   \__| _| _| \___|   _.__/ \___/  _\_\




Things to do to a box
learn by doing

1. do the nmap scan
`nmap -F 10.129.75.201`

`nmap -A -T4 -p- -v 10.129.58.231`

2. put the hostname on /etc/hosts

`sudo nano /etc/hosts` even subdomains.

3. enumerate subdomains

`ffuf -u http://silentium.htb/ -w /usr/share/wordlists/seclists/Discovery/DNS/subdomains-top1million-110000.txt -H "Host: FUZZ.silentium.htb" -fs 154 -fc 301,302 -ac`

`ffuf -w /usr/share/wordlists/dirb/common.txt -u http://silentium.htb/FUZZ -fc 404 -ac`

in case it returns wildcard response then fuzz based on the size

first determine the size

`curl -s -o /dev/null -w '%{http_code} %{size_download}\n' http://silentium.htb/thisdefinitelydoesnotexist123`

find the size and filter

`ffuf -w /usr/share/wordlists/dirb/common.txt -u http://silentium.htb/FUZZ -fs 154`

we can also autocalibrate

`ffuf -w /usr/share/wordlists/dirb/common.txt -u http://silentium.htb/FUZZ -ac`

4. Always keep a file for all username/ emails and password. During brute force attempts try everything with everything

5. If there is a git repo, there are commit based flags.

6. Always look for version number of the software, if they are exploitable.

7. if we see a wildcard in the tls its a give away then there could be sub domain.

8. if port 111, 2049 then nfs mount might be there.

9. in webmail try same password with all users.

10. look at the cronjob.

11. Webpages can reveal user name

for email we can try user@domain_name to try and brute force.

## Learning log — newest entry on top (auto-posted to X by the post-commit hook, once per entry)

## Day 19 — qemu for cross-arch pwn
Today I learnt to use qemu to run x86-64 binaries on my aarch64 Kali, and used it to solve a TryHackMe pwn box (pwn101) — a gets() buffer overflow that lands a shell via system("/bin/sh"). #TryHackMe #pwn #qemu

## Day 20 — Trying to learn pwn
pwn challenges are pretty tough, although I started with pwn101, it still took some time for me to understand the stack structure #TryHackMe #pwn #overflow

## Day 21 - pwn102 THM 
This box was an incremental update over pwn101 with making user feed particular values in stack rather than entering anything. Also a gentle reminder, pwntools providese p32() function to save yourself from little endian hell!

## Day 22 — Intro to Binary Exploitation
Started CryptoCat's Intro to Binary Exploitation (Pwn) playlist — video 0: Intro/Basics/Setup for buffer overflows. Setting up gdb + pwndbg on my aarch64 Kali to follow along. https://youtu.be/wa3sMSdLyHw #pwn #pwndbg

## Day 23 — Cpnfused between cryptocat and livefoverflow
one seems technically sound while the other starts from first principles. Incredibly lucky to have these people to rely on instead of books like HTAOE

## Day 24 - Did pwnd labs
I need to get into cloud adn pwndlabs has been a blessing, really easy to understand tutorials!

