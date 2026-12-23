.section .text.unlikely,"ax"
.globl _start
_start: li sp,0x100000
 call main
1: j 1b
