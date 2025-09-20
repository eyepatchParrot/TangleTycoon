CXXFLAGS := -std=c++2b

embed-splice/codegen: embed-splice/codegen.cc
	clang++ $< $(CXXFLAGS) -o $@
