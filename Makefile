# Main Makefile for TangleTycoon

# Include the configuration
include Makefile.config

# Include module Makefiles
include embed-splice/codegen/Makefile
include embed-splice/tangle/tangle.mk

# Default target
run: $(TANGLE_TARGET) $(CODEGEN_TARGET)
	$(TANGLE_TARGET)
	$(CODEGEN_TARGET)

all: $(TANGLE_TARGET) $(CODEGEN_TARGET)

# Clean the build artifacts
clean:
	rm -rf $(BUILD_DIR)

.PHONY: all run clean $(TANGLE_TARGET) $(CODEGEN_TARGET)
