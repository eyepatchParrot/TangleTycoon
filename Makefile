# Main Makefile for TangleTycoon

# Include the configuration
include Makefile.config

# Include module Makefiles
include embed-splice/codegen/Makefile
include embed-splice/tangle/tangle.mk
include cmdline-option-parser/libclang/libclang.mk

TARGETS := $(TANGLE_TARGET) $(CODEGEN_TARGET) $(CMDLINE_LIBCLANG_OUT)/main

# Default target
run: $(TARGETS)
	$(TANGLE_TARGET)
	$(CODEGEN_TARGET)
	$(CMDLINE_LIBCLANG_OUT)/main

all: $(TARGETS)

# Clean the build artifacts
clean:
	rm -rf $(BUILD_DIR)

.PHONY: all run clean $(TARGETS)
