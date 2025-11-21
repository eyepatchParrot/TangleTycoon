CMDLINE_LIBCLANG_PKG := cmdline-option-parser/libclang
CMDLINE_LIBCLANG_OUT := $(BUILD_DIR)/$(CMDLINE_LIBCLANG_PKG)

$(CMDLINE_LIBCLANG_OUT):
	mkdir -p $@

$(CMDLINE_LIBCLANG_OUT)/main: $(CMDLINE_LIBCLANG_OUT)/main.cc $(CMDLINE_LIBCLANG_OUT)/generated.hh $(CMDLINE_LIBCLANG_OUT)/opts.hh
	$(CXX) $(CXXFLAGS) -I$(BUILD_DIR) $< -o $@ $(LDFLAGS)

$(CMDLINE_LIBCLANG_OUT)/generated.hh: $(CMDLINE_LIBCLANG_OUT)/opts.hh $(CMDLINE_LIBCLANG_OUT)/gen_parser.py | $(CMDLINE_LIBCLANG_OUT)
	cd $(BUILD_DIR) && python $(CMDLINE_LIBCLANG_PKG)/gen_parser.py < $(CMDLINE_LIBCLANG_PKG)/opts.hh > $(CMDLINE_LIBCLANG_PKG)/generated.hh
	clang-format -i $@

$(CMDLINE_LIBCLANG_OUT)/gen_parser.py $(CMDLINE_LIBCLANG_OUT)/main.cc $(CMDLINE_LIBCLANG_OUT)/opts.hh &: $(CMDLINE_LIBCLANG_PKG)/libclang.md | $(CMDLINE_LIBCLANG_OUT)
	tangletycoon cpp=$(CMDLINE_LIBCLANG_OUT)/main.cc opts.hh=$(CMDLINE_LIBCLANG_OUT)/opts.hh python=$(CMDLINE_LIBCLANG_OUT)/gen_parser.py < $<
