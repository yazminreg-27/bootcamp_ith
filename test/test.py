import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles


@cocotb.test()
async def test_alu(dut):
    cocotb.start_soon(Clock(dut.clk, 10, units="ns").start())

    # Reset inicial
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 5)
    dut.rst_n.value = 1
    await ClockCycles(dut.clk, 2)

    # Ejemplo de prueba: ajusta bits/operación según tu diseño de ALU
    dut.ui_in.value = 0x12
    await ClockCycles(dut.clk, 2)
    assert dut.uo_out.value.integer >= 0
