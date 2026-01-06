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
    out.append(f'#include "{input_header}"')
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
    if len(sys.argv) != 2:
        sys.stderr.write(f"Usage: {sys.argv[0]} <header.hh>\n")
        sys.exit(1)

    input_header = sys.argv[1]
    index = clang.cindex.Index.create()
    tu = index.parse(input_header, args=['-std=c++20'])
    
    # Find the specific struct in the translation unit
    found_struct = None
    for node in tu.cursor.walk_preorder():
        if node.kind == clang.cindex.CursorKind.STRUCT_DECL and node.spelling == STRUCT_NAME:
            found_struct = node
            break
    
    if found_struct:
        print(generate_parser(found_struct, input_header))
    else:
        sys.stderr.write(f"Could not find struct {STRUCT_NAME}\n")
        sys.exit(1)

if __name__ == "__main__":
    main()
