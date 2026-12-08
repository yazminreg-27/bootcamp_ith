SIM ?= icarus
TOPLEVEL_LANG ?= verilog
COCOTB_RESULTS_FILE ?= results.xml

VERILOG_SOURCES += $(PWD)/../src/proyecto.v $(PWD)/tb.v
TOPLEVEL = tb
MODULE = test

ifeq ($(SIM),icarus)
	PLUSARGS += -fst
endif

include $(shell cocotb-config --makefiles)/Makefile.sim
