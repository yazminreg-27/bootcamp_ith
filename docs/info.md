<!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the combined size of all images must be less than 1 MB.
-->

## How it works

ALU de 4 bits en Verilog (`tt_um_alu_top`) con modo aritmético (`M=0`: suma, resta, multiplicación y división de 2 bits) y modo lógico (`M=1`: AND, OR, NAND, NOR), usando `ui_in` para entradas `A` y `B`, `uio_in` para selectores y `uo_out` para el resultado.

## How to test

Ejecuta la simulación con `cocotb` e `iverilog` aplicando reset (`rst_n`), enviando vectores a `ui_in` y `uio_in`, y verificando `uo_out` y las banderas en `uio_out`.

## External hardware

No requiere hardware externo.
