bits 64
default rel

%include "../common.asm"

section .text
global main

main:
	call Setup

	push r12
	push r13
	push r14

	mov r12, [Input_Data] ; cursor = Input_Data
	mov r13, 50           ; dial = 50

	.loop:
		.eat_whitespace_loop:
			movzx rdi, byte [r12]
			dec rdi
			cmp rdi, 0x20
			jae .eat_whitespace_loop_end
			inc r12
			jmp .eat_whitespace_loop
		.eat_whitespace_loop_end:

		inc rdi
		test rdi, rdi
		jz .loop_end

		xor r14, r14
		cmp rdi, 'L'
		mov r8, 1
		cmove r14, r8

		inc r12

		mov rdi, r12
		call EatS64
		add r12, rax
		
		xor r8, r8
		mov r9, 100
		test r13, r13
		cmovz r9, r8
		sub r9, r13
		test r14, r14
		cmovnz r13, r9

		lea rax, [r13 + rdx]
		xor rdx, rdx

		mov r8, 100
		idiv r8

		xor r8, r8
		mov r9, 1
		test rdx, rdx
		cmove r8, r9

		add [Part1_Result], r8
		add [Part2_Result], rax
		mov r13, rdx

		xor rcx, rcx
		mov r9, 100
		test r13, r13
		cmovz r9, rcx
		sub r9, r13
		test r14, r14
		cmovnz r13, r9

		jmp .loop
	.loop_end:

	call PrintResults

	pop r15
	pop r14
	pop r13
	pop r12

	; exit 0
	mov rax, 0x3C
	mov rdi, 0
	syscall
