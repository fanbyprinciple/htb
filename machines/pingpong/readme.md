└─$ nmap -sS -p- --min-rate 2000 10.129.245.56
Starting Nmap 7.99 ( https://nmap.org ) at 2026-11-26 13:00 -0500
Nmap scan report for 10.129.245.56
Host is up (0.33s latency).
Not shown: 65515 filtered tcp ports (no-response)
PORT      STATE SERVICE
53/tcp    open  domain
88/tcp    open  kerberos-sec
135/tcp   open  msrpc
139/tcp   open  netbios-ssn
389/tcp   open  ldap
445/tcp   open  microsoft-ds
464/tcp   open  kpasswd5
636/tcp   open  ldapssl
2179/tcp  open  vmrdp
3268/tcp  open  globalcatLDAP
3269/tcp  open  globalcatLDAPssl
5985/tcp  open  wsman
9389/tcp  open  adws
49664/tcp open  unknown
49670/tcp open  unknown
53590/tcp open  unknown
58581/tcp open  unknown
62992/tcp open  unknown
63135/tcp open  unknown
63138/tcp open  unknown

Seems like a windows PC with domain

sudo nmap -p 53,88,135,139,389,445,464,593,636,2179,3268,3269,5985,9389,49664,49670,56499,56628,56643 -sCV 10.129.128.220

Starting Nmap 7.99 ( https://nmap.org ) at 2026-11-26 13:18 -0500
Nmap scan report for 10.129.245.56
Host is up (0.33s latency).
Not shown: 65514 filtered tcp ports (no-response)
PORT      STATE SERVICE       VERSION
53/tcp    open  domain        Simple DNS Plus
88/tcp    open  kerberos-sec  Microsoft Windows Kerberos (server time: 2026-11-27 02:20:41Z)
135/tcp   open  msrpc         Microsoft Windows RPC
139/tcp   open  netbios-ssn   Microsoft Windows netbios-ssn
389/tcp   open  ldap          Microsoft Windows Active Directory LDAP (Domain: ping.htb, Site: Default-First-Site-Name)
| ssl-cert: Subject: 
| Subject Alternative Name: DNS:dc1.ping.htb, DNS:ping.htb, DNS:PING
| Not valid before: 2026-04-20T18:54:50
|_Not valid after:  2106-04-20T18:54:50
|_ssl-date: TLS randomness does not represent time
445/tcp   open  microsoft-ds?
464/tcp   open  kpasswd5?
593/tcp   open  ncacn_http    Microsoft Windows RPC over HTTP 1.0
636/tcp   open  ssl/ldap      Microsoft Windows Active Directory LDAP (Domain: ping.htb, Site: Default-First-Site-Name)
|_ssl-date: TLS randomness does not represent time
| ssl-cert: Subject: 
| Subject Alternative Name: DNS:dc1.ping.htb, DNS:ping.htb, DNS:PING
| Not valid before: 2026-04-20T18:54:50
|_Not valid after:  2106-04-20T18:54:50
2179/tcp  open  vmrdp?
3268/tcp  open  ldap          Microsoft Windows Active Directory LDAP (Domain: ping.htb, Site: Default-First-Site-Name)
|_ssl-date: TLS randomness does not represent time
| ssl-cert: Subject: 
| Subject Alternative Name: DNS:dc1.ping.htb, DNS:ping.htb, DNS:PING
| Not valid before: 2026-04-20T18:54:50
|_Not valid after:  2106-04-20T18:54:50
3269/tcp  open  ssl/ldap      Microsoft Windows Active Directory LDAP (Domain: ping.htb, Site: Default-First-Site-Name)
| ssl-cert: Subject: 
| Subject Alternative Name: DNS:dc1.ping.htb, DNS:ping.htb, DNS:PING
| Not valid before: 2026-04-20T18:54:50
|_Not valid after:  2106-04-20T18:54:50
|_ssl-date: TLS randomness does not represent time
5985/tcp  open  http          Microsoft HTTPAPI httpd 2.0 (SSDP/UPnP)
|_http-server-header: Microsoft-HTTPAPI/2.0
|_http-title: Not Found
9389/tcp  open  mc-nmf        .NET Message Framing
49664/tcp open  msrpc         Microsoft Windows RPC
49670/tcp open  msrpc         Microsoft Windows RPC
53590/tcp open  ncacn_http    Microsoft Windows RPC over HTTP 1.0
58581/tcp open  msrpc         Microsoft Windows RPC
62992/tcp open  msrpc         Microsoft Windows RPC
63135/tcp open  msrpc         Microsoft Windows RPC
63138/tcp open  msrpc         Microsoft Windows RPC
Warning: OSScan results may be unreliable because we could not find at least 1 open and 1 closed port
Device type: general purpose
Running (JUST GUESSING): Microsoft Windows 2022 (88%)
OS CPE: cpe:/o:microsoft:windows_server_2022
Aggressive OS guesses: Microsoft Windows Server 2022 (88%)
No exact OS matches for host (test conditions non-ideal).
Network Distance: 2 hops
Service Info: Host: DC1; OS: Windows; CPE: cpe:/o:microsoft:windows

Host script results:
| smb2-security-mode: 
|   3.1.1: 
|_    Message signing enabled and required
| smb2-time: 
|   date: 2026-11-27T02:21:52
|_  start_date: N/A
|_clock-skew: 7h59m59s

TRACEROUTE (using port 445/tcp)
HOP RTT       ADDRESS
1   373.87 ms 10.10.14.1
2   373.98 ms 10.129.245.56

OS and Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 220.05 seconds

https://www.youtube.com/watch?v=w2A52-dhO9E

netexec smb 10.129.128.220 --generate-hosts-file hosts

netexec smb 10.129.4.239 --generate-krb5-file krb5.conf


 netexec smb dc1.ping.htb -u c.roberts -p AssumedBreach123
SMB         10.129.4.239    445    dc1              [*]  x64 (name:dc1) (domain:ping.htb) (signing:True) (SMBv1:None) (NTLM:False)                                                                                                              
SMB         10.129.4.239    445    dc1              [-] ping.htb\c.roberts:AssumedBreach123 STATUS_NOT_SUPPORTED

netexec ldap dc1.ping.htb -u c.roberts -p AssumedBreach123 -k

┌──(ajp㉿kali)-[~/codeplay/htb/machines/pingpong]
└─$ sudo timedatectl set-ntp false
                                                                                                                        
┌──(ajp㉿kali)-[~/codeplay/htb/machines/pingpong]
└─$ sudo ntpdate dc1.ping.htb
2026-11-27 21:26:32.268485 (-0500) +28799.911137 +/- 0.163387 dc1.ping.htb 10.129.4.239 s1 no-leap
CLOCK: time stepped by 28799.911137
                                                                                                                        
┌──(ajp㉿kali)-[~/codeplay/htb/machines/pingpong]
└─$ netexec ldap dc1.ping.htb -u c.roberts -p AssumedBreach123 -k
LDAP        dc1.ping.htb    389    DC1              [*] None (name:DC1) (domain:ping.htb) (signing:None) (channel binding:Never) (NTLM:False)                                                                                                   
LDAP        dc1.ping.htb    389    DC1              [+] ping.htb\c.roberts:AssumedBreach123 pu

┌──(ajp㉿kali)-[~/Downloads]
└─$ netexec smb dc1.ping.htb -u c.roberts -p AssumedBreach123
SMB         10.129.245.56   445    dc1              [*]  x64 (name:dc1) (domain:ping.htb) (signing:True) (SMBv1:None) (NTLM:False)
SMB         10.129.245.56   445    dc1              [-] ping.htb\c.roberts:AssumedBreach123 STATUS_NOT_SUPPORTED 
                                                                                                                        
┌──(ajp㉿kali)-[~/Downloads]
└─$ netexec smb dc1.ping.htb -u c.roberts -p AssumedBreach123 -k
SMB         dc1.ping.htb    445    dc1              [*]  x64 (name:dc1) (domain:ping.htb) (signing:True) (SMBv1:None) (NTLM:False)                                                                                                              
SMB         dc1.ping.htb    445    dc1              [+] ping.htb\c.roberts:AssumedBreach123 
                                                                        v

└─$ KRB5CCNAME=c.roberts.ccache evil-winrm-py -i dc1.ping.htb -k
          _ _            _                             
  _____ _(_| |_____ __ _(_)_ _  _ _ _ __ ___ _ __ _  _ 
 / -_\ V | | |___\ V  V | | ' \| '_| '  |___| '_ | || |
 \___|\_/|_|_|    \_/\_/|_|_||_|_| |_|_|_|  | .__/\_, |
                                            |_|   |__/  v1.7.0

[*] Connecting to 'dc1.ping.htb:5985' as 'c.roberts@PING.HTB'
[-] Processing security token
[-] SpnegoError (4294967295): Major (851968): Unspecified GSS failure.  Minor code may provide more information, Minor (2529638919): Server not found in Kerberos database, Context: Processing security token  

 netexec smb DC1.ping.htb -u c.roberts -p AssumedBreach123 -k --shares

 