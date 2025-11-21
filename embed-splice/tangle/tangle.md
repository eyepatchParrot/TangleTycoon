```json
{
    "magic": "XYZZY",
    "inner": { "word": "PLUGH", "number": 1066 }
}
```
```python
import json

def _type(d):
    if isinstance(d, dict):
        return f"struct{{{''.join(f'{_type(v)} {k};' for k, v in d.items())}}}"
    if isinstance(d, list):
        return f"std::vector<{_type(d[0]) if d else 'int'}>"
    return {
        str: "std::string", int: "int", float: "double",
        bool: "bool", type(None): "std::nullopt_t"
    }[type(d)]

def _init(d):
    if isinstance(d, (dict, list)):
        vals = d.values() if isinstance(d, dict) else d
        return f"{{{','.join(_init(v) for v in vals)}}}"
    return "nullptr" if d is None else json.dumps(d)

def parse_data(data, name):
    return (f"#pragma once\n#include <string>\n"
            f"consteval auto {name}() {{ using T = {_type(data)}; return T{_init(data)}; }}\n")

if __name__ == "__main__":
    print(parse_data(json.load(open("embed-splice/tangle/test.json")), "parsed_json"))
```
```cpp
#include "embed-splice/tangle/generated.hh"
#include <print>

auto main() -> int {
  constexpr auto v = parsed_json();
  static_assert(v.inner.number == 1066);
  std::println("v.magic: {}\nv.inner.word: {}\nv.inner.number: {}", v.magic,
               v.inner.word, v.inner.number);
}
```
