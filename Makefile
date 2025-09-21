# Makefile for TangleTycoon C++ experiments

# Get the SDK path dynamically for macOS
SDKROOT := $(shell xcrun --show-sdk-path)

# Compiler and flags
CXX := pixi run clang-21
CXXFLAGS := -std=c++26 -stdlib=libc++
LDFLAGS := -isysroot $(SDKROOT) -lc++

# Build directory
BUILD_DIR := build
TARGET := $(BUILD_DIR)/embed-splice/codegen

# Default target
run: all
	./$(TARGET)

all: $(TARGET)

$(TARGET): embed-splice/codegen.cc
	mkdir -p $(@D)
	$(CXX) $(CXXFLAGS) $< -o $@ $(LDFLAGS)


# Clean the build artifacts
clean:
	rm -rf $(BUILD_DIR)

.PHONY: all run clean
