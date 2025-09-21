#include <print>
#include <string>

auto main() -> int {
    constexpr auto v = [] consteval{
        using T = struct {
            std::string magic;
            struct {
                std::string word;
                int         number;
            } inner;
        };
        return T{"XYZZY", {"PLUGH", 1066}};
    }();
    std::println("v.magic: {}\nv.inner.word: {}\nv.inner.number: {}",
            v.magic, v.inner.word, v.inner.number);
}
