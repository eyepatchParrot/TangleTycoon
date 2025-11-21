# Codegen example
CODEGEN_PKG := embed-splice/codegen
CODEGEN_OUT := $(BUILD_DIR)/$(CODEGEN_PKG)
CODEGEN_TARGET := $(CODEGEN_OUT)/codegen
GENERATED_HEADER := $(CODEGEN_OUT)/generated.hh


$(CODEGEN_OUT):
	mkdir -p $@

$(CODEGEN_TARGET): $(CODEGEN_PKG)/codegen.cc $(GENERATED_HEADER) | $(CODEGEN_OUT)
	$(CXX) $(CXXFLAGS) -I$(CODEGEN_OUT) $< -o $@ $(LDFLAGS)

$(GENERATED_HEADER): $(CODEGEN_PKG)/codegen.py $(CODEGEN_PKG)/test.json | $(CODEGEN_OUT)
	python $< parsed_json < $(word 2, $^) > $@
	clang-format -i $@
