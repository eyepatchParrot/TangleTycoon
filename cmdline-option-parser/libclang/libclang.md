Here is the transformation of the C++26 reflection command-line parser into a literate programming codegen approach using Python and `libclang`.

### `opts.hh`
First, we separate the data structure into a standalone header so the external tool can inspect it.

```cpp out=opts.hh
#pragma once
#include <string>

struct MyOpts {
    std::string fname = "input.txt";  // "--fname <string>"
    int    count = 1;                 // "--count <int>"
    // float  pi    = 3.14159;      // "--pi <float>"
};
```

### `gen_parser.py`
This script replaces the `template for` reflection loop. It uses `libclang` to parse the C++ header, extract the members of `MyOpts`, and generate the specialized argument parsing logic.

Some ideas for improvements are to make it table based and find opportunities for libraries.

```python
import sys
import clang.cindex

# Configuration for the generated C++
STRUCT_NAME = "MyOpts"

def generate_parser(struct_node, input_header):
    fields = []
    # Iterate over children of the struct to find fields
    for child in struct_node.get_children():
        if child.kind == clang.cindex.CursorKind.FIELD_DECL:
            # Store (field_name, field_type_name)
            fields.append((child.spelling, child.type.spelling))

    # Generate the C++ source
    out = []
    out.append("#pragma once")
    out.append(f'#include "{INPUT_HEADER}"')
    out.append("#include <vector>\n#include <string_view>\n#include <algorithm>\n#include <sstream>\n#include <print>\n")
    
    out.append(f"inline {STRUCT_NAME} parse_options(std::vector<std::string_view> const& args) {{")
    out.append(f"    {STRUCT_NAME} opts;")
    
    # "Stamp out" the logic for each field, replacing the 'template for' loop
    for name, type_name in fields:
        block = f"""
    {{
        auto it = std::ranges::find_if(args, [](std::string_view arg) {{
            return arg.starts_with("--") && arg.substr(2) == "{name}";
        }});

        if (it != args.end() && it + 1 != args.end() && !(*(it + 1)).starts_with("--")) {{
            std::stringstream iss(std::string(*(it + 1)));
            if (!(iss >> opts.{name})) {{
                std::println(stderr, "Error: Value supplied for --{name} is not a valid {type_name}");
                std::exit(EXIT_FAILURE);
            }}
        }}
    }}"""
        out.append(block)

    out.append("    return opts;")
    out.append("}")
    return "\n".join(out)

def main():
    index = clang.cindex.Index.create()
    input_header = sys.argv[0]
    tu = index.parse(input_header, args=['-std=c++20'])
    
    # Find the specific struct in the translation unit
    found_struct = None
    for node in tu.cursor.walk_preorder():
        if node.kind == clang.cindex.CursorKind.STRUCT_DECL and node.spelling == STRUCT_NAME:
            found_struct = node
            break
    
    if found_struct:
        print(generate_parser(found_struct))
    else:
        sys.stderr.write(f"Could not find struct {STRUCT_NAME}\n")
        sys.exit(1)

if __name__ == "__main__":
    main()
```

### `main.cpp`
The main file now simply includes the generated header. The complex reflection logic is gone, replaced by the build-time artifact `generated.hh`.

```cpp
#include "cmdline-option-parser/libclang/generated.hh"
#include "cmdline-option-parser/libclang/opts.hh"
#include <print>
#include <vector>

// Usage:
// python gen_parser.py > generated.hh
// clang++ -std=c++23 main.cpp -o app

auto main(int argc, char *argv[]) -> int
{
    // Convert raw argv to vector<string_view>
    std::vector<std::string_view> args(argv, argv + argc);
    
    // Call the generated function
    MyOpts opts = parse_options(args);
    
    std::println("opts.fname is \"{}\"", opts.fname);
    std::println("opts.count is {}",     opts.count);
}
```
