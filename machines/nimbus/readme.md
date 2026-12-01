sudo nmap -sC -sC --reason -o4 ./nmap/nimbus 10.129.245.218


curl -I aws.nimbus.htb

curl -I nimbus.htb

┌──(ajp㉿kali)-[~/codeplay/htb/machines/nimbus]
└─$ curl -I aws.nimbus.htb

HTTP/1.1 403 FORBIDDEN
Server: nginx/1.24.0 (Ubuntu)
Date: Mon, 30 Nov 2026 18:24:13 GMT
Content-Type: text/xml; charset=utf-8
Content-Length: 305
Connection: keep-alive

                                                                                                                        
┌──(ajp㉿kali)-[~/codeplay/htb/machines/nimbus]
└─$ curl -I nimbus.htb 

HTTP/1.1 200 OK
Server: nginx/1.24.0 (Ubuntu)
Date: Mon, 30 Nov 2026 18:24:19 GMT
Content-Type: text/html; charset=utf-8
Content-Length: 1922
Connection: keep-alive

http://10.10.14.214:8002

─$ nc -lvnp 8002
listening on [any] 8002 ...
connect to [10.10.14.214] from (UNKNOWN) [10.129.245.218] 59904
GET /test.yaml HTTP/1.1
Host: 10.10.14.214:8002
User-Agent: python-requests/2.34.2
Accept-Encoding: gzip, deflate
Accept: */*
Connection: keep-alive
