import json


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
        return "std::nullptr_t"
    else:
        raise TypeError(f"Unsupported JSON type: {type(value)}")


def _generate_type(data, indent_level=1):
    indent = "    " * indent_level
    if isinstance(data, dict):
        members = []

        type_decls = {}
        max_len = 0
        for key, value in data.items():
            type_name = _generate_type(value, indent_level + 1)
            type_decls[key] = type_name
            if "\n" not in type_name:
                max_len = max(max_len, len(type_name))

        for key, type_name in type_decls.items():
            if "\n" in type_name:
                members.append(f"{indent}{type_name} {key};")
            else:
                padding = " " * (max_len - len(type_name))
                members.append(f"{indent}{type_name}{padding} {key};")

        struct_body = "\n".join(members)
        return f"struct {{\n{struct_body}\n{'    ' * (indent_level - 1)}}}"
    elif isinstance(data, list):
        if not data:
            return "std::vector<int>"  # Default for empty array
        element_type = _generate_type(data[0], indent_level)
        return f"std::vector<{element_type}>"
    else:
        return _cpp_type_for(data)


def _generate_initializer(data):
    if isinstance(data, dict):
        values = [_generate_initializer(value) for value in data.values()]
        return f"{{ {', '.join(values)} }}"
    elif isinstance(data, list):
        values = [_generate_initializer(v) for v in data]
        return f"{{ {', '.join(values)} }}"
    elif isinstance(data, str):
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

    type_def_str = f"using T = {type_definition};"
    return_str = f"return T{initializer};"

    return f"{type_def_str}\n{return_str}"


def main():
    with open("embed-splice/test.json", "r") as f:
        print(parse_json(f))


if __name__ == "__main__":
    main()
