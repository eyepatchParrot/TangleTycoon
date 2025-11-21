import json
import sys
import textwrap
import io
import doctest


def _cpp_type_for(value):
    if isinstance(value, str):
        return "std::string"
    elif isinstance(value, int):
        return "int"
    elif isinstance(value, float):
        return "double"
    elif isinstance(value, bool):
        return "bool"
    elif value is None:
        return "std::nullopt_t"
    else:
        raise TypeError(f"Unsupported JSON type: {type(value)}")


def _generate_type(data):
    if isinstance(data, dict):
        members = []
        for key, value in data.items():
            type_name = _generate_type(value)
            members.append(f"{type_name} {key};")
        struct_body = "\n".join(members)
        return f"struct {{\n{struct_body}\n}}"
    elif isinstance(data, list):
        if not data:
            return "std::vector<int>"  # Default for empty array
        element_type = _generate_type(data[0])
        return f"std::vector<{element_type}>"
    else:
        return _cpp_type_for(data)


def _generate_initializer(data):
    if isinstance(data, dict):
        member_initializers = ','.join(_generate_initializer(value) for value in data.values())
        return f"{{ {member_initializers} }}"
    elif isinstance(data, list):
        element_initializers = ','.join(_generate_initializer(v) for v in data)
        return f"{{ {element_initializers} }}"
    elif isinstance(data, str):
        # Use json.dumps to ensure proper C++ string literal escaping,
        # e.g., handling quotes and backslashes.
        return json.dumps(data)
    elif isinstance(data, bool):
        return "true" if data else "false"
    elif data is None:
        return "nullptr"
    else:  # int, float
        return str(data)


def parse_json(json_file, name="parsed_json"):
    """
    Walk a json and each value that is a json primitive gets a type.
    json arrays are mapped to vectors and json dictionaries are mapped to anonymous structs

    >>> import io
    >>> json_input = io.StringIO('''\
    ... {
    ...     "magic": "XYZZY",
    ...     "inner": { "word": "PLUGH", "number": 1066 }
    ... }
    ... ''')
    >>> result = parse_json(json_input, "test_json")
    >>> print(result)
    #ifndef EMBED_SPLICE_TEST_JSON_HH
    #define EMBED_SPLICE_TEST_JSON_HH
    consteval auto test_json() { using T = struct {
    std::string magic;
    struct {
    std::string word;
    int number;
    } inner;
    }; return T{ "XYZZY", { "PLUGH", 1066 } }; }
    #endif
    """
    data = json.load(json_file)
    type_definition = _generate_type(data)
    initializer = _generate_initializer(data)
    header_guard = f"EMBED_SPLICE_{name.upper()}_HH"
    # The output of this is piped into clang-format, so we don't need to worry
    # about formatting here.
    return textwrap.dedent(f"""
    #ifndef {header_guard}
    #define {header_guard}
    #include <string>
    consteval auto {name}() {{ using T = {type_definition}; return T{initializer}; }}
    #endif
    """).strip()

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == '--test':
        doctest.testmod()
    else:
        name = sys.argv[1] if len(sys.argv) > 1 else "parsed_json"
        print(parse_json(sys.stdin, name))