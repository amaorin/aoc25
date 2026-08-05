section .text

; (advancement: u64, value: s64) EatS64(char* input)
EatS64:
	xor rax, rax ; advancement
	xor rdx, rdx ; value
	xor rcx, rcx ; is_negative


	movzx rsi, byte [rdi]
	cmp rsi, '-'
	mov r8, 1
	cmove rax, r8
	cmove rcx, r8
	
	mov r8, 10
	.loop:
		movzx rsi, byte [rdi + rax]

		sub rsi, 0x30
		cmp rsi, 10
		jae .loop_end

		imul rdx, r8
		add rdx, rsi

		inc rax
		jmp .loop
	.loop_end:

	mov r8, rdx
	neg r8
	test rcx, rcx
	cmovnz rdx, r8

	ret

; void PrintS64(s64 n)
PrintS64:
	mov rsi, rsp
	sub rsp, 20

	mov rax, rdi
	xor rdx, rdx
	sub rdx, rax
	cmovns rax, rdx

	mov rcx, 10
	.loop:
		xor rdx, rdx
		idiv rcx

		add rdx, 0x30

		dec rsi
		mov [rsi], dl

		test rax, rax
		jnz .loop

	test rdi, rdi
	jns .unsigned

	dec rsi
	mov [rsi], '-'

	.unsigned:

	mov rax, 0x01
	mov rdi, 1
	lea rdx, [rsp + 20]
	sub rdx, rsi
	syscall

	add rsp, 20
	ret

; (contents: char*, len: u64) ReadFile(char* filename)
ReadFile:
	push r12
	push r13
	push r14
	; r12 - char* result
	; r13 - int fd
	; r14 - unsigned int file_size

	; open filename
	mov rax, 0x02 ; open
	mov rsi, 0    ; flags = O_RDONLY
	mov rdx, 0    ; mode  = 0
	syscall

	mov r13, rax

	test rax, rax
	jl .failed

	; get file size
		sub rsp, 0x100 ; 256 bytes seems like a better idea than 144
		
		; fstat
		mov rax, 0x05
		mov rdi, r13 ; fd
		mov rsi, rsp ; &stat
		syscall

		mov r14d, [rsp + 0x30] ; file_size = stat->st_size

		add rsp, 0x100

		test rax, rax
		jnz .failed

	; mmap
	mov rax, 0x09
	xor rdi, rdi       ; addr  = 0
	lea rsi, [r14 + 1] ; len   = file_size + 1
	mov rdx, 0x03      ; prot  = PROT_READ | PROT_WRITE = 0x01 | 0x02
	mov r10, 0x22      ; flags = MAP_ANONYMOUS | MAP_PRIVATE = 0x20 | 0x02
	mov r8, -1         ; fd    = -1
	xor r9, r9         ; off   = 0
	syscall

	test rax, rax
	jz .failed

	mov r12, rax
	mov [r12 + r14], 0 ; null terminator

	; read
	mov rax, 0x00
	mov rdi, r13
	mov rsi, r12
	mov rdx, r14
	syscall
	
	cmp rax, r14
	jl .failed

	.end:
	; close fd
	mov rax, 0x03
	mov rdi, r13
	syscall

	mov rax, r12
	mov rdx, r14
	pop r14
	pop r13
	pop r12
	ret

	.failed:
	xor r12, r12
	xor r14, r14
	jmp .end

; must be called immediately after entering main
Setup:
	cmp rdi, 2
	je .correct_num_args
	; write
	mov rax, 0x01
	mov rdi, 1 ; stdout
	lea rsi, [InvalidNumArgs_Msg]
	mov rdx, InvalidNumArgs_Len
	syscall

	; exit 1
	mov rax, 0x3C
	mov rdi, 1
	syscall
	.correct_num_args:

	lea rdi, [rsi + 8]
	mov rdi, [rdi]
	call ReadFile

	mov [Input_Data], rax
	mov [Input_Len], rdx

	ret

PrintResults:
	mov rax, 0x01
	mov rdi, 1
	lea rsi, [Part1_Msg]
	mov rdx, Part1_Len
	syscall

	mov rdi, [Part1_Result]
	call PrintS64

	mov rax, 0x01
	mov rdi, 1
	lea rsi, [Part2_Msg]
	mov rdx, Part2_Len
	syscall

	mov rdi, [Part2_Result]
	call PrintS64

	mov rax, 0x01
	mov rdi, 1
	lea rsi, [Part2_Msg]
	mov rdx, 1
	syscall
	ret

section .data
	InvalidNumArgs_Msg db "Invalid number of arguments", 0x0A
	InvalidNumArgs_Len equ $ - InvalidNumArgs_Msg
	Part1_Msg db "Part 1: "
	Part1_Len equ $ - Part1_Msg
	Part2_Msg db 0x0A, "Part 2: "
	Part2_Len equ $ - Part2_Msg

section .bss
	Input_Data resb 8
	Input_Len resb 8
	Part1_Result resb 8
	Part2_Result resb 8
