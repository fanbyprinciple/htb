ajp㉿kali)-[~/codeplay/htb/machines/nimbus]
└─$ sudo nmap -sC -sC --reason -o4 ./nmap/nimbus 10.129.24
Starting Nmap 7.991 ( https://nmap.org ) at 2026-11-30 13:
Unable to split netmask from target expression: "./nmap/ni
Stats: 0:02:55 elapsed; 0 hosts completed (1 up), 1 underg
SYN Stealth Scan Timing: About 51.71% done; ETC: 13:26 (0:
Stats: 0:08:22 elapsed; 0 hosts completed (1 up), 1 underg
SYN Stealth Scan Timing: About 83.17% done; ETC: 13:29 (0:
Nmap scan report for 10.129.245.218
Host is up, received echo-reply ttl 63 (0.39s latency).
Not shown: 998 closed tcp ports (reset)
PORT   STATE SERVICE REASON
22/tcp open  ssh     syn-ack ttl 63
| ssh-hostkey: 
|   256 eb:ab:8f:be:99:02:0b:3e:c4:1c:83:b2:66:2f:17:13 (E
|_  256 c1:69:ab:84:f3:88:8b:b3:8a:ae:e2:28:35:54:35:0b (E
80/tcp open  http    syn-ack ttl 63
|_http-title: Did not follow redirect to http://nimbus.htb

Nmap done: 1 IP address (1 host up) scanned in 634.79 seco