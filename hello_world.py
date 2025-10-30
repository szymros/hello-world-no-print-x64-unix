import ctypes
import mmap

# allocate some executable memory
exectuable = mmap.mmap(
    -1, mmap.PAGESIZE, prot=mmap.PROT_READ | mmap.PROT_WRITE | mmap.PROT_EXEC
)

# create a pointer to the memory so we can call it
fpointer = ctypes.c_void_p.from_buffer(exectuable)

# we want to make a write syscall and args for it are
# int file_descriptor
# char* buffer 
# size_t buffer_len
write = ctypes.CFUNCTYPE(ctypes.c_void_p, ctypes.c_int, ctypes.c_char_p, ctypes.c_size_t)(
    ctypes.addressof(fpointer)
)

# to make a sys call you need to pass the number of the call to rax
# passing other arguments is already handled thanks to defining the function args
# normaly you would need to push file descriptor to rdi, buffer pointer to rsi and buffer len to rdx 
# but the calling convention handled that for us
exectuable.write(
    b"\x48\xc7\xc0\x01\x00\x00\x00" # mov rax, 0x01
    b"\x0f\x05" # syscall
    b"\xc3" # ret
)

def printf(s:str):
    # 1 is stdout file descriptor 
    write(1,s.encode(),len(s))

printf("Hello World!\n")
