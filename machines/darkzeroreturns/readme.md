─$ nmap -sS -p- --min-rate 2000 -A 10.129.6.164 
Starting Nmap 7.991 ( https://nmap.org ) at 2026-12-06 00:28 -0500
Nmap scan report for 10.129.6.164
Host is up (0.40s latency).
Not shown: 65533 filtered tcp ports (no-response)
PORT   STATE SERVICE VERSION
22/tcp open  ssh     OpenSSH 9.6p1 Ubuntu 3ubuntu13.18 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey: 
|   256 0c:4b:d2:76:ab:10:06:92:05:dc:f7:55:94:7f:18:df (ECDSA)
|_  256 2d:6d:4a:4c:ee:2e:11:b6:c8:90:e6:83:e9:df:38:b0 (ED25519)
80/tcp open  http    nginx 1.24.0 (Ubuntu)
|_http-title: Did not follow redirect to http://dzcampaigns.htb/
|_http-server-header: nginx/1.24.0 (Ubuntu)
Warning: OSScan results may be unreliable because we could not find at least 1 open and 1 closed port
Device type: general purpose
Running (JUST GUESSING): Microsoft Windows 2022|11|2012|2016 (88%)
OS CPE: cpe:/o:microsoft:windows_server_2022 cpe:/o:microsoft:windows_11 cpe:/o:microsoft:windows_server_2012:r2 cpe:/o:microsoft:windows_server_2016
Aggressive OS guesses: Microsoft Windows Server 2022 (88%), Microsoft Windows 11 24H2 (85%), Microsoft Windows Server 2012 R2 (85%), Microsoft Windows Server 2016 (85%)
No exact OS matches for host (test conditions non-ideal).
Network Distance: 2 hops
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel

TRACEROUTE (using port 80/tcp)
HOP RTT       ADDRESS
1   412.71 ms 10.10.14.1
2   415.15 ms 10.129.6.164

OS and Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 100.71 seconds

ffuf -u http://dzcampaigns.htb/FUZZ \
     -w /usr/share/seclists/Discovery/Web-Content/directory-list-2.3-medium.txt \
     -mc 200,204,301,302,307,401,403,405 \
     -fc 404 \
     -t 50 \
     -e .php,.html,.txt,.bak,.old,.zip \
     -recursion \
     -recursion-depth 2 \
     -o dirs.json

ffuf -u http://dzcampaigns.htb/ -w /usr/share/wordlists/seclists/Discovery/DNS/subdomains-top1million-110000.txt -H "Host: FUZZ.dzcampaigns.htb" -fs 154 -fc 301,302 -ac

ffuf -w /usr/share/wordlists/dirb/common.txt -u http://dzcampaigns.htb/FUZZ -fc 404 -ac


                        [Status: 200, Size: 2767, Words: 417, Lines: 72, Duration: 337ms]
css                     [Status: 301, Size: 153, Words: 6, Lines: 11, Duration: 659ms]
dashboard               [Status: 302, Size: 28, Words: 4, Lines: 1, Duration: 647ms]
fonts                   [Status: 301, Size: 155, Words: 6, Lines: 11, Duration: 376ms]
img                     [Status: 301, Size: 153, Words: 6, Lines: 11, Duration: 531ms]
js                      [Status: 301, Size: 152, Words: 6, Lines: 11, Duration: 527ms]
login                   [Status: 200, Size: 1509, Words: 185, Lines: 55, Duration: 614ms]
Login                   [Status: 200, Size: 1509, Words: 185, Lines: 55, Duration: 654ms]
register                [Status: 200, Size: 1735, Words: 213, Lines: 58, Duration: 863ms]
:: Progress: [4614/4614] :: Job [1/1] :: 60 req/sec :: Duration: [0:01:22] :: Errors: 0 ::

