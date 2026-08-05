#!/bin/bash
cd $1
nasm -Wall -wno-reloc-rel-dword -f elf64 main.asm -o main.o || exit 1
gcc main.o -o main

shift 1
./main $@
