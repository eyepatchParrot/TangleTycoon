import json
import sys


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
        # TODO rename variable
        values = ','.join(_generate_initializer(value) for value in data.values())
        # TODO simplify?
        return f"{{ {values} }}"
    elif isinstance(data, list):
        # TODO rename variable
        values = ','.join(_generate_initializer(v) for v in data)
        # TODO simplify?
        return f"{{ {values} }}"
    elif isinstance(data, str):
        # TODO explain why this is doing json.dumps
        return json.dumps(data)
    elif isinstance(data, bool):
        return "true" if data else "false"
    elif data is None:
        return "nullptr"
    else:  # int, float
        return str(data)


def parse_json(json_file):
    """
    Walk a json and each value that is a json primitive gets a type.
    json arrays are mapped to vectors and json dictionaries are mapped to anonymous structs

    TODO write this as a docstring test
    <example_input>
    {
        "magic": "XYZZY",
        "inner": { "word": "PLUGH", "number": 1066 }
    }
    </example_input>
    <example_output>
    using T = struct {
        std::string magic;
        struct {
            std::string word;
            int         number;
        } inner;
    };
    return T{"XYZZY", {"PLUGH", 1066}};
    </example_output>
    """
    data = json.load(json_file)
    type_definition = _generate_type(data)
    initializer = _generate_initializer(data)
    # TODO determinstically generate a header
    return f"""
    #ifndef TODO_UNIQUE_DETERMINISTIC_HEADER
    #define TODO_UNIQUE_DETERMINISTIC_HEADER
    consteval auto parsed_json() {{ using T = {type_definition}; return T{initializer}; }}
    #endif
    """

if __name__ == "__main__":
    print(parse_json(sys.stdin))
