# GEMINI Project Context: TangleTycoon

## Project Overview

This project, "TangleTycoon," compares a codegen approach against all the standard use cases for C++ reflection.

The project utilizes `pixi` for environment and dependency management, as indicated by the `pixi.toml` file. The development environment is likely managed through `conda-forge` channels.

It has the following examples, and each example has its own readme.
- `embed-splice`

## embed-splice
This example includes two parallel paths: `embed-splice/reflection` and `embed-splice/codegen`.

`embed-splice/reflection` contains a C++ source file (`reflection.cc`) that parses a JSON file (`test.json`) at compile time to generate corresponding C++ types and objects.

`embed-splice/codegen` is in progress with an incremental migration.
It contains a C++ source file (`codegen.cc`) which directly embeds the expected codegen output, as well as an identical entry point to (`reflection.cc`).
The desired codegen is encapsulated into `parsed_json` which returns an anonymous, initialized structure.
The next step is to make `parsed_json` be the returned output from a generated header file, eg. `embed-splice/codegen/expected-out-test.hh` by running `embed-splice/codegen/codegen.py`.

## Building and Running

The specific commands for building and running this project are not explicitly defined in the project files. However, given the use of `pixi`, the project is likely built and run using `pixi` commands.


```bash
# Default is to build and run
pixi run make
```

## Development Conventions

*   **C++ Standards:** The code makes use of modern C++ features, including what appears to be the C++23 `<embed>` feature and compile-time reflection capabilities.
*   **Dependencies:** The project's C++ dependencies are managed via `pixi`, which creates conda environments.
