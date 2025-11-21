# Codegen example
CODEGEN_SRC_DIR := embed-splice/codegen
CODEGEN_BUILD_DIR := $(BUILD_DIR)/embed-splice/codegen
CODEGEN_TARGET := $(CODEGEN_BUILD_DIR)/codegen
GENERATED_HEADER := $(CODEGEN_BUILD_DIR)/generated.hh

$(CODEGEN_TARGET): $(CODEGEN_SRC_DIR)/codegen.cc $(GENERATED_HEADER)
	mkdir -p $(@D)
	$(CXX) $(CXXFLAGS) -I$(CODEGEN_BUILD_DIR) $< -o $@ $(LDFLAGS)

$(GENERATED_HEADER): $(CODEGEN_SRC_DIR)/codegen.py $(CODEGEN_SRC_DIR)/test.json
	mkdir -p $(@D)
	python $(CODEGEN_SRC_DIR)/codegen.py parsed_json < $(CODEGEN_SRC_DIR)/test.json | clang-format > $@
