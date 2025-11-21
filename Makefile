# Makefile for TangleTycoon C++ experiments

# Get the SDK path dynamically for macOS
SDKROOT := $(shell xcrun --show-sdk-path)

# Compiler and flags
CXX := pixi run clang-21
CXXFLAGS := -std=c++26 -stdlib=libc++
LDFLAGS := -isysroot $(SDKROOT) -lc++

# Build directory
BUILD_DIR := build

# Codegen example
CODEGEN_SRC_DIR := embed-splice/codegen
CODEGEN_BUILD_DIR := $(BUILD_DIR)/embed-splice/codegen
CODEGEN_TARGET := $(CODEGEN_BUILD_DIR)/codegen
GENERATED_HEADER := $(CODEGEN_BUILD_DIR)/generated.hh

# Default target
run: $(CODEGEN_TARGET)
	./$(CODEGEN_TARGET)

all: $(CODEGEN_TARGET)

$(CODEGEN_TARGET): $(CODEGEN_SRC_DIR)/codegen.cc $(GENERATED_HEADER)
	mkdir -p $(@D)
	$(CXX) $(CXXFLAGS) -I$(CODEGEN_BUILD_DIR) $< -o $@ $(LDFLAGS)

$(GENERATED_HEADER): $(CODEGEN_SRC_DIR)/codegen.py $(CODEGEN_SRC_DIR)/test.json
	mkdir -p $(@D)
	python $(CODEGEN_SRC_DIR)/codegen.py parsed_json < $(CODEGEN_SRC_DIR)/test.json | clang-format > $@

# Clean the build artifacts
clean:
	rm -rf $(BUILD_DIR)

.PHONY: all run clean