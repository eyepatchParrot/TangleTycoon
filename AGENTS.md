# AGENTS.md - TangleTycoon Development Guide

This document provides guidelines for agentic coding agents operating in this repository.

## Project Overview

TangleTycoon compares codegen approaches against standard C++ reflection use cases. The project uses `pixi` for dependency management and nested Makefiles for building. It targets macOS (osx-64) with clang-21 and C++26.

## Build Commands

```bash
# Enter the pixi environment first
pixi shell

# Clean build artifacts
make clean

# Run all examples (codegen + tangle + libclang)
make run

# Build without running
make all
```

**Single Test**: Python tests use doctest. Run with:
```bash
python codegen.py --test
```

**Formatting**: All generated C++ headers are formatted with clang-format after generation (see Makefile rules).

## Code Style Guidelines

### C++ Conventions

- **Standard**: C++26 with `-std=c++26 -stdlib=libc++`
- **Compiler**: clang-21 (set in `Makefile.config`)
- **Formatting**: Run `clang-format -i <file>` after editing C++ files
- **Error handling**: Use `throw` with string literals for compile-time errors in consteval functions
- **Reflection syntax**: Use `^^expr` for reflection, `[:expr:]` for splicing, and `define_aggregate`, `nonstatic_data_members_of` for meta operations

### Python Conventions

- **Style**: Follow PEP 8, use 4-space indentation
- **Testing**: Use doctest in docstrings for simple test cases
- **Error handling**: Raise `TypeError` with descriptive messages for unsupported types
- **Imports**: Standard library first, then third-party (none in this project)
- **Functions**: Use snake_case, add docstrings with examples for public APIs

### TangleTycoon Markdown

When writing `.md` files processed by tangletycoon:
- Use `block-name: <name>` to uniquely identify code blocks
- Use `block-dep: <name>` to specify ordering dependencies
- Use `out: <filename>` to direct output to specific files
- Default outputs: `cpp` → `.cc`, `python` → `.py`

## Directory Structure

```
├── embed-splice/
│   ├── reflection/      # C++ reflection implementation (compile-time JSON parsing)
│   ├── codegen/         # Python codegen generating C++ headers
│   └── tangle/          # TangleTycoon markdown-based generation
├── cmdline-option-parser/
│   ├── reflection/      # Reflection-based CLI parsing
│   └── libclang/        # libclang-based codegen
├── build/               # Generated build output (cleaned with `make clean`)
├── Makefile             # Main entry point
├── Makefile.config      # Compiler flags and paths
└── pixi.toml            # Dependencies and tasks
```

## Common Patterns

**Compile-time JSON parsing**: Use `consteval` functions with `meta::info` and reflection operators to parse JSON at compile time.

**Code generation**: Python scripts output C++ headers piped to `clang-format -i` before use.

**Build dependencies**: Makefile rules chain through `tangletycoon` to generate C++/Python from markdown, then compile.

## Important Files

- `pixi.toml`: Contains `clean` and `run` tasks; all dependencies listed here
- `Makefile.config`: Compiler (`clang-21`), flags (`-std=c++26 -stdlib=libc++`), SDK path
- `embed-splice/codegen/codegen.py`: Reference implementation of JSON-to-C++ code generation

## Notes

- This is an experimental codebase comparing reflection approaches; code may be exploratory
- The project uses C++23/26 features like `<embed>` and compile-time reflection
- All generated C++ is formatted automatically via Makefile hooks
