#include "generated.hh"
#include <print>

auto main() -> int {
  constexpr auto v = parsed_json();
  static_assert(v.inner.number == 1066);
  std::println("v.magic: {}\nv.inner.word: {}\nv.inner.number: {}", v.magic,
               v.inner.word, v.inner.number);
}