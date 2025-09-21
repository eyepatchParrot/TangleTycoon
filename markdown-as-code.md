Why markdown as code?

# Motivation
C++ ties files to presentation of code. We see this friction with unity builds, but you also see it when it makes sense to organize code into
one file, but it either has slow compile times or gets reduced readability from files that are too small.
We see that some libraries organize as a file per function, which might be good for builds, but bad for readability.
It is uncommon to have tests that dual-purpose as user-facing documentation.
Some files in different languages are tightly bound together, so it makes sense to present them in one file even
though they are handled in different langauges.

So, you want to de-couple how files are presented to the build system from how files are presented to the human.

# Demonstrated use
We will use examples of doing reflection with libclang to demonstrate this.

- embed splice: godbolt.org/z/3jzehW1bv
- cmdline option parser: godbolt.org/z/P6jeKK3of 13:39
- Mission: Drawable: godbolt.org/z/MEpvEMbqP 19:05
- ad-hoc `poly<T>`: godbolt.org/z/aP4dKfqio 27:24
- interface godbolt.org/z/7jv9aj8Mh 32:11
- C++ from Python: 1:08:40

Note that in embed splice, I found that it wasn't handling int vs double correctly.
Technically, arrays should map to tuple, not to vector

## Larger examples:
- autodifferentiation
- Alan Gray C# wrappers for C++ objects

As a bonus, we will also demonstrate using this technique for the presentation itself.

# Challenges
Some ways this might work poorly:
- IDE integration with LSPs
- Syntax highlighting
- Check in codegen? (Option A, don't commit, like TMP; Option B, commit with reproducibility tests)
- Build system integration
- Bootstrapping (easy path workflow vs C++ only)

With tree-sitter, we can enable LSPs on each code block independently.
