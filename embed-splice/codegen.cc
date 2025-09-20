#include <format>

auto main() -> int {
    constexpr auto v = [](){
        return struct {
             string magic;
             struct {
                 string word;
                 int    number;
             };
        }{"XYZZY", {"PLUGH", 1066};
    }();
    std::println("v.magic: {}\nv.inner.word: {}\nv.inner.number: {}",
            v.magic, v.inner.word, v.inner.number);
}
