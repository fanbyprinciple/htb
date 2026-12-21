┌──(global)─(ajp㉿kali)-[~/codeplay/htb/tryhackme/pwn102]
└─$ python3 solution.py                                                                                 [10.10.14.214]
[*] '/home/ajp/codeplay/htb/tryhackme/pwn102/pwn102.pwn102'
    Arch:       amd64-64-little
    RELRO:      Full RELRO
    Stack:      No canary found
    NX:         NX enabled
    PIE:        PIE enabled
    Stripped:   No
[+] Starting local process '/usr/bin/qemu-x86_64': pid 1965159
[*] Switching to interactive mode

I need badf00d to fee1dead
Am I right? $ ls
I'm feeling dead, coz you said I need bad food :(
[*] Got EOF while reading in interactive
$ ls
[*] Process '/usr/bin/qemu-x86_64' stopped with exit code 57 (pid 1965159)
[*] Got EOF while sending in interactive


This is interactive pwn102

