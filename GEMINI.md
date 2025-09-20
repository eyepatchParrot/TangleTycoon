# GEMINI Project Context: TangleTycoon

## Project Overview

This project, "TangleTycoon," appears to be a C++-based exploration of advanced, modern C++ features, specifically focusing on compile-time reflection and JSON parsing. The core of the project is located in the `embed-splice` directory, which contains a C++ source file (`reflection.cc`) that parses a JSON file (`test.json`) at compile time to generate corresponding C++ types and objects.

The project utilizes `pixi` for environment and dependency management, as indicated by the `pixi.toml` file. This suggests that the development environment is likely managed through `conda` channels.

The presence of a `.kakrc.local` file suggests that the developer may be using the Kakoune text editor.

## Building and Running

The specific commands for building and running this project are not explicitly defined in the project files. However, given the use of `pixi`, the project is likely built and run using `pixi` commands.

**TODO:** Add the specific `pixi` commands for building and running the project here. For example:

```bash
# Example build command
pixi build

# Example run command
pixi run
```

## Development Conventions

*   **C++ Standards:** The code makes use of modern C++ features, including what appears to be the C++23 `<embed>` feature and compile-time reflection capabilities.
*   **Editor:** The presence of a `.kakrc.local` file suggests a preference for the Kakoune editor.
*   **Dependencies:** The project's dependencies are managed via `pixi` and `conda`, as specified in the `pixi.toml` file.
