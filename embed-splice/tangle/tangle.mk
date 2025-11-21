TANGLE_PKG := embed-splice/tangle
TANGLE_OUT := $(BUILD_DIR)/$(TANGLE_PKG)

$(TANGLE_OUT):
	mkdir -p $@

$(TANGLE_OUT)/tangle: $(TANGLE_OUT)/tangle.cc $(TANGLE_OUT)/generated.hh
	$(CXX) $(CXXFLAGS) -I$(BUILD_DIR) $< -o $@ $(LDFLAGS)

$(TANGLE_OUT)/generated.hh: $(TANGLE_OUT)/test.json $(TANGLE_OUT)/codegen.py | $(TANGLE_OUT)
	cd $(BUILD_DIR) && python $(TANGLE_PKG)/codegen.py < $(TANGLE_PKG)/test.json > $(TANGLE_PKG)/generated.hh
	clang-format -i $@

$(TANGLE_OUT)/codegen.py $(TANGLE_OUT)/tangle.cc $(TANGLE_OUT)/test.json &: $(TANGLE_PKG)/tangle.md | $(TANGLE_OUT)
	tangletycoon cpp=$(TANGLE_OUT)/tangle.cc json=$(TANGLE_OUT)/test.json python=$(TANGLE_OUT)/codegen.py < $<
